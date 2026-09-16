from pathlib import Path

import pytest

from hyundai_edge.forced_flow_research import estimate_rebalance_from_observations
from hyundai_edge.point_in_time import add_observation
from hyundai_edge.schema import init_db


def _fixture(db, *, future_new_weight_available_at="2026-09-11T09:00:00+09:00"):
    aum = add_observation(
        db,
        ts="2026-09-11T08:00:00+09:00",
        available_at="2026-09-11T08:00:00+09:00",
        metric="etf_aum_krw",
        value=300_000_000_000,
        temporal_semantics="reference",
    )
    old_w = add_observation(
        db,
        ts="2026-09-11T08:00:00+09:00",
        available_at="2026-09-11T08:00:00+09:00",
        metric="old_weight",
        value=0.10,
        temporal_semantics="reference",
    )
    new_w = add_observation(
        db,
        ts="2026-09-15T15:30:00+09:00",
        available_at=future_new_weight_available_at,
        metric="new_weight",
        value=0.0,
        temporal_semantics="scheduled",
    )
    price = add_observation(
        db,
        ts="2026-09-11T09:00:00+09:00",
        available_at="2026-09-11T09:00:00+09:00",
        metric="reference_price_krw",
        value=360_000,
        temporal_semantics="reference",
    )
    adv = add_observation(
        db,
        ts="2026-09-11T09:00:00+09:00",
        available_at="2026-09-11T09:00:00+09:00",
        metric="adv_shares",
        value=300_000,
        temporal_semantics="reference",
    )
    return aum, old_w, new_w, price, adv


def test_future_effective_rebalance_can_be_estimated_when_announced_early(tmp_path: Path):
    db = init_db(tmp_path / "flow.db")
    aum, old_w, new_w, price, adv = _fixture(db)
    estimate = estimate_rebalance_from_observations(
        db,
        as_of="2026-09-12T12:00:00+09:00",
        instrument_label="synthetic passive ETF",
        aum_observation_id=aum,
        old_weight_observation_id=old_w,
        new_weight_observation_id=new_w,
        price_observation_id=price,
        adv_observation_id=adv,
    )
    assert estimate.direction == "sell"
    assert 67_000 < estimate.shares_low < 68_000
    row = db.execute("SELECT * FROM forced_flow_runs").fetchone()
    assert row["as_of"].startswith("2026-09-12")
    assert row["input_sha256"]


def test_unpublished_future_rebalance_is_rejected(tmp_path: Path):
    db = init_db(tmp_path / "flow.db")
    aum, old_w, new_w, price, adv = _fixture(
        db, future_new_weight_available_at="2026-09-14T09:00:00+09:00"
    )
    with pytest.raises(ValueError):
        estimate_rebalance_from_observations(
            db,
            as_of="2026-09-12T12:00:00+09:00",
            instrument_label="synthetic passive ETF",
            aum_observation_id=aum,
            old_weight_observation_id=old_w,
            new_weight_observation_id=new_w,
            price_observation_id=price,
            adv_observation_id=adv,
        )


def test_wrong_metric_cannot_be_smuggled_into_forced_flow_estimate(tmp_path: Path):
    db = init_db(tmp_path / "flow.db")
    aum, old_w, new_w, price, adv = _fixture(db)
    bad_price = add_observation(
        db,
        ts="2026-09-11T09:00:00+09:00",
        available_at="2026-09-11T09:00:00+09:00",
        metric="borrow_balance",
        value=360_000,
        temporal_semantics="reference",
    )
    with pytest.raises(ValueError):
        estimate_rebalance_from_observations(
            db,
            as_of="2026-09-12T12:00:00+09:00",
            instrument_label="synthetic passive ETF",
            aum_observation_id=aum,
            old_weight_observation_id=old_w,
            new_weight_observation_id=new_w,
            price_observation_id=bad_price,
            adv_observation_id=adv,
        )


def test_after_the_fact_realized_new_weight_is_not_accepted_as_scheduled_edge(tmp_path: Path):
    db = init_db(tmp_path / "flow.db")
    aum, old_w, _, price, adv = _fixture(db)
    realized_weight = add_observation(
        db,
        ts="2026-09-15T15:30:00+09:00",
        available_at="2026-09-15T16:00:00+09:00",
        metric="new_weight",
        value=0.0,
        temporal_semantics="realized",
    )
    with pytest.raises(ValueError):
        estimate_rebalance_from_observations(
            db,
            as_of="2026-09-16T12:00:00+09:00",
            instrument_label="synthetic passive ETF",
            aum_observation_id=aum,
            old_weight_observation_id=old_w,
            new_weight_observation_id=realized_weight,
            price_observation_id=price,
            adv_observation_id=adv,
        )
