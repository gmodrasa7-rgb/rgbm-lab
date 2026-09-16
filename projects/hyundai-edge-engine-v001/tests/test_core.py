from pathlib import Path
import sqlite3
from math import inf, nan
import pytest

from hyundai_edge.edge_cases import seed_edge_cases
from hyundai_edge.features import FlowWindow, absorption_score, sell_efficiency
from hyundai_edge.inference import infer
from hyundai_edge.ledger import PredictionSpec, add_prediction, evaluate_prediction, add_outcome_correction
from hyundai_edge.point_in_time import (
    add_observation,
    observation_payload_sha256,
    point_in_time_observations,
    verify_prediction_evidence,
)
from hyundai_edge.schema import init_db


def valid_spec(**overrides):
    data = dict(
        horizon_end="2026-09-16T15:30:00+09:00",
        dominant_path="retest 359-360 then recover toward 360-362",
        confidence=0.50,
        invalidation={"below_359_minutes": 5, "program_net_sell": -110000},
        evidence_snapshot={"program_net_sell": -98008},
        target_low=358500,
        target_high=362000,
    )
    data.update(overrides)
    return PredictionSpec(**data)


def test_sell_efficiency_known_window():
    value = sell_efficiency(FlowWindow(365000, 361000, -92356, -98008, minutes=42))
    assert value is not None and 700 < value < 710


def test_sell_efficiency_preserves_direction():
    assert sell_efficiency(FlowWindow(360000, 362000, -90000, -100000)) == -200


def test_absorption_higher_when_price_holds():
    hold = FlowWindow(360000, 360000, -90000, -100000, minutes=10)
    fall = FlowWindow(360000, 356000, -90000, -100000, minutes=10)
    assert absorption_score(hold) > absorption_score(fall)


def test_no_evidence_no_fake_ranking():
    result = infer({})
    assert result.status == "insufficient_evidence"
    assert result.ranking == ()
    assert result.calibrated is False


def test_completed_forced_flow_decays():
    assert infer({"forced_flow_known": 1, "forced_flow_completion": 1}).scores["forced_flow"] < 0.5


def test_active_forced_flow_can_rank_first():
    result = infer({
        "forced_flow_known": 1,
        "forced_flow_completion": 0,
        "institution_sell_z": 1,
        "short_ratio_z": 0.2,
        "borrow_balance_delta_z": -0.5,
    })
    assert result.ranking[0] == "forced_flow"


def test_mixed_short_inventory_flagged():
    result = infer({"short_ratio_z": 2, "borrow_balance_delta_z": 1, "short_balance_delta_z": -1})
    assert any("ambiguous" in item for item in result.contradictions)


def test_non_finite_features_rejected():
    for bad in (inf, -inf, nan):
        with pytest.raises(ValueError):
            infer({"short_ratio_z": bad})


def test_extreme_features_do_not_overflow():
    result = infer({"short_ratio_z": 1e9, "borrow_balance_delta_z": -1e9})
    assert all(0 <= value <= 1 for value in result.scores.values())


def test_prediction_validation(tmp_path: Path):
    db = init_db(tmp_path / "x.db")
    bad_specs = [
        valid_spec(horizon_end="bad"),
        valid_spec(dominant_path=""),
        valid_spec(invalidation={}),
        valid_spec(evidence_snapshot={}),
        valid_spec(target_low=4, target_high=3),
    ]
    for spec in bad_specs:
        with pytest.raises(ValueError):
            add_prediction(db, spec)


def test_prediction_immutable_and_outcome_separate(tmp_path: Path):
    db = init_db(tmp_path / "x.db")
    seed_edge_cases(db)
    pid = add_prediction(db, valid_spec(), prediction_id="P-TEST")
    with pytest.raises(sqlite3.DatabaseError):
        db.execute("UPDATE predictions SET dominant_path='rewrite' WHERE prediction_id=?", (pid,))
    evaluate_prediction(
        db, pid,
        actual_path="fixture",
        actual_low=359000,
        actual_high=362000,
        direction_score=1,
        range_score=1,
        timing_score=0.5,
        invalidation_triggered=False,
        error_class=None,
        postmortem="fixture",
    )
    assert db.execute("SELECT COUNT(*) FROM prediction_outcomes").fetchone()[0] == 1


def test_outcome_validation_and_immutability(tmp_path: Path):
    db = init_db(tmp_path / "x.db")
    pid = add_prediction(db, valid_spec(), prediction_id="P-OUT")
    with pytest.raises(ValueError):
        evaluate_prediction(
            db, pid,
            actual_path="x", actual_low=1, actual_high=2,
            direction_score=1.1, range_score=1, timing_score=1,
            invalidation_triggered=False, error_class=None, postmortem="x",
        )
    evaluate_prediction(
        db, pid,
        actual_path="x", actual_low=1, actual_high=2,
        direction_score=1, range_score=1, timing_score=1,
        invalidation_triggered=False, error_class=None, postmortem="first",
    )
    outcome_id = db.execute("SELECT outcome_id FROM prediction_outcomes").fetchone()[0]
    with pytest.raises(sqlite3.DatabaseError):
        db.execute("UPDATE prediction_outcomes SET postmortem='rewrite' WHERE outcome_id=?", (outcome_id,))
    correction_id = add_outcome_correction(
        db, outcome_id,
        correction={"actual_high": 3},
        reason="late official correction",
    )
    assert correction_id > 0
    with pytest.raises(sqlite3.DatabaseError):
        db.execute("UPDATE outcome_corrections SET reason='rewrite' WHERE correction_id=?", (correction_id,))


def test_point_in_time_filter_excludes_delayed_data(tmp_path: Path):
    db = init_db(tmp_path / "pit.db")
    early = add_observation(
        db,
        ts="2026-09-16T09:00:00+09:00",
        available_at="2026-09-16T09:00:01+09:00",
        metric="price",
        value=360000,
    )
    late = add_observation(
        db,
        ts="2026-09-16T00:00:00+09:00",
        available_at="2026-09-18T18:00:00+09:00",
        metric="reported_net_short",
        value=1000,
    )
    ids = {
        row["observation_id"]
        for row in point_in_time_observations(db, symbol="005380", as_of="2026-09-16T10:00:00+09:00")
    }
    assert early in ids and late not in ids


def test_prediction_creation_blocks_future_evidence(tmp_path: Path):
    db = init_db(tmp_path / "pit.db")
    future = add_observation(
        db,
        ts="2026-09-16T00:00:00+09:00",
        available_at="2099-01-01T00:00:00+00:00",
        metric="future",
        value=1,
    )
    with pytest.raises(ValueError):
        add_prediction(
            db,
            valid_spec(horizon_end="2099-01-02T00:00:00+00:00"),
            prediction_id="P-PIT",
            observation_ids=[future],
        )


def test_prediction_evidence_is_atomically_sealed_and_verifiable(tmp_path: Path):
    db = init_db(tmp_path / "pit.db")
    obs = add_observation(
        db,
        ts="2026-09-16T09:00:00+09:00",
        available_at="2026-09-16T09:00:01+09:00",
        metric="price",
        value=360000,
    )
    pid = add_prediction(
        db,
        valid_spec(horizon_end="2099-01-01T00:00:00+00:00"),
        prediction_id="P-HASH",
        observation_ids=[obs],
    )
    assert verify_prediction_evidence(db, pid)

    obs2 = add_observation(
        db,
        ts="2026-09-16T09:01:00+09:00",
        available_at="2026-09-16T09:01:01+09:00",
        metric="price",
        value=360500,
    )
    with pytest.raises(sqlite3.DatabaseError):
        db.execute(
            "INSERT INTO prediction_evidence(prediction_id, observation_id) VALUES (?, ?)",
            (pid, obs2),
        )


def test_scheduled_constraint_can_be_known_before_effective_time(tmp_path: Path):
    db = init_db(tmp_path / "scheduled.db")
    observation_id = add_observation(
        db,
        ts="2026-09-15T15:30:00+09:00",
        available_at="2026-09-11T16:00:00+09:00",
        metric="etf_rebalance_effective",
        text_value="delete 005380",
        temporal_semantics="scheduled",
    )
    rows = point_in_time_observations(db, symbol="005380", as_of="2026-09-12T09:00:00+09:00")
    assert observation_id in {row["observation_id"] for row in rows}


def test_realized_observation_cannot_arrive_before_event(tmp_path: Path):
    db = init_db(tmp_path / "realized.db")
    with pytest.raises(ValueError):
        add_observation(
            db,
            ts="2026-09-15T15:30:00+09:00",
            available_at="2026-09-11T16:00:00+09:00",
            metric="close",
            value=360000,
            temporal_semantics="realized",
        )


def test_payload_hash_canonicalizes_json_key_order():
    common = dict(
        ts="2026-09-16T09:00:00+09:00",
        available_at="2026-09-16T09:00:01+09:00",
        metric="x",
        value=1.0,
        text_value=None,
        symbol="005380",
        source_id=None,
        unit=None,
        venue_scope="KRX",
        normalization_version=None,
        temporal_semantics="realized",
    )
    a = observation_payload_sha256(raw_json='{"b":2,"a":1}', **common)
    b = observation_payload_sha256(raw_json='{"a":1,"b":2}', **common)
    assert a == b
