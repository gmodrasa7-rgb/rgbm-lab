from datetime import timedelta
from pathlib import Path

import pytest

from hyundai_edge.forced_flow import ForcedFlowInput, estimate_completion, estimate_rebalance, pressure_class
from hyundai_edge.integrity import integrity_check, promotion_eligible_prediction_ids
from hyundai_edge.ledger import PredictionSpec, add_prediction
from hyundai_edge.point_in_time import add_observation, parse_aware
from hyundai_edge.schema import init_db
from hyundai_edge.scoring import RealizedPoint, store_deterministic_outcome, store_deterministic_outcome_from_observations


def _prediction(db, pid: str):
    add_prediction(
        db,
        PredictionSpec(
            horizon_end="2090-01-01T03:00:00+00:00",
            dominant_path="up into 362-363",
            confidence=0.6,
            invalidation={"price_below": 359000},
            evidence_snapshot={"fixture": True},
            target_low=362000,
            target_high=363000,
            reference_price=360000,
            expected_direction="up",
        ),
        prediction_id=pid,
    )
    return parse_aware(db.execute("SELECT created_at FROM predictions WHERE prediction_id=?", (pid,)).fetchone()[0])


def test_integrity_gate_accepts_sealed_prediction_and_outcome(tmp_path: Path):
    db = init_db(tmp_path / "gate.db")
    created = _prediction(db, "P-GOOD")
    ids = []
    for minute, price in ((1, 360000), (30, 362500)):
        ts = (created + timedelta(minutes=minute)).isoformat()
        ids.append(add_observation(
            db, ts=ts, available_at=ts, metric="price", value=price, venue_scope="KRX"
        ))
    store_deterministic_outcome_from_observations(
        db, "P-GOOD", ids, evaluation_as_of="2090-01-01T04:00:00+00:00"
    )
    report = integrity_check(db)
    assert report.passed
    assert report.fatal_count == 0
    assert promotion_eligible_prediction_ids(db) == ("P-GOOD",)


def test_integrity_gate_rejects_raw_unsealed_outcome(tmp_path: Path):
    db = init_db(tmp_path / "gate.db")
    created = _prediction(db, "P-UNSAFE")
    store_deterministic_outcome(
        db,
        "P-UNSAFE",
        [
            RealizedPoint((created + timedelta(minutes=1)).isoformat(), 360000),
            RealizedPoint((created + timedelta(minutes=30)).isoformat(), 362500),
        ],
    )
    report = integrity_check(db)
    assert not report.passed
    assert any(v.code == "OUTCOME_EVIDENCE_UNSEALED" for v in report.violations)
    assert "P-UNSAFE" not in promotion_eligible_prediction_ids(db)


def test_forced_flow_deletion_estimates_constraint_range():
    estimate = estimate_rebalance(ForcedFlowInput(
        aum_krw=300_000_000_000,
        old_weight=0.10,
        new_weight=0.0,
        reference_price_krw=360_000,
        tracking_fraction_low=0.85,
        tracking_fraction_high=1.0,
        aum_uncertainty_pct=0.05,
        adv_shares=300_000,
    ))
    assert estimate.direction == "sell"
    assert 67_000 < estimate.shares_low < 68_000
    assert 77_000 < estimate.shares_mid < 78_000
    assert 87_000 < estimate.shares_high < 88_000
    assert estimate.adv_pressure_mid is not None
    assert pressure_class(estimate.adv_pressure_mid) == "large"


def test_forced_flow_addition_is_buy_and_flat_is_zero():
    buy = estimate_rebalance(ForcedFlowInput(
        aum_krw=100_000_000_000,
        old_weight=0.0,
        new_weight=0.05,
        reference_price_krw=100_000,
    ))
    assert buy.direction == "buy" and buy.shares_mid > 0

    flat = estimate_rebalance(ForcedFlowInput(
        aum_krw=100_000_000_000,
        old_weight=0.05,
        new_weight=0.05,
        reference_price_krw=100_000,
    ))
    assert flat.direction == "flat"
    assert flat.shares_low == flat.shares_mid == flat.shares_high == 0


def test_forced_flow_completion_is_a_bound_not_identity():
    estimate = estimate_rebalance(ForcedFlowInput(
        aum_krw=300_000_000_000,
        old_weight=0.10,
        new_weight=0.0,
        reference_price_krw=360_000,
    ))
    completion = estimate_completion(estimate, observed_same_direction_proxy_shares=40_000)
    assert 0 < completion.lower <= completion.midpoint <= completion.upper < 1
    assert "proxy" in completion.interpretation


def test_forced_flow_rejects_impossible_inputs():
    with pytest.raises(ValueError):
        estimate_rebalance(ForcedFlowInput(
            aum_krw=-1,
            old_weight=0.1,
            new_weight=0,
            reference_price_krw=360000,
        ))
    with pytest.raises(ValueError):
        estimate_rebalance(ForcedFlowInput(
            aum_krw=1,
            old_weight=1.2,
            new_weight=0,
            reference_price_krw=360000,
        ))
