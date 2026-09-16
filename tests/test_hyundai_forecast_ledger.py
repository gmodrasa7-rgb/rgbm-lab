from dataclasses import FrozenInstanceError
from datetime import datetime, timedelta, timezone

import pytest

from engine.hyundai_forecast_ledger import (
    ForecastOutcome,
    ForecastTicket,
    calibration_summary,
    score_ticket,
)

NOW = datetime(2026, 9, 17, 7, 30, tzinfo=timezone.utc)


def ticket(**kwargs):
    defaults = dict(
        ticket_id="T-001",
        created_at=NOW,
        as_of_price=360000,
        horizon_days=5,
        event_name="close above 380k",
        probability=0.4,
        expected_low=345000,
        expected_high=390000,
        direction="up",
    )
    defaults.update(kwargs)
    return ForecastTicket(**defaults)


def test_ticket_is_immutable_and_hash_stable():
    t = ticket()
    first = t.ticket_hash()
    assert first == t.ticket_hash()
    with pytest.raises(FrozenInstanceError):
        t.as_of_price = 1


def test_hash_changes_when_forecast_changes():
    assert ticket(probability=0.4).ticket_hash() != ticket(probability=0.5).ticket_hash()


def test_cannot_score_before_window_closes():
    t = ticket()
    outcome = ForecastOutcome(observed_at=NOW + timedelta(days=4), final_price=380000)
    with pytest.raises(ValueError):
        score_ticket(t, outcome)


def test_scores_brier_direction_and_range():
    t = ticket()
    outcome = ForecastOutcome(
        observed_at=NOW + timedelta(days=5),
        final_price=382000,
        event_outcome=1,
        benchmark_return=0.01,
    )
    score = score_ticket(t, outcome)
    assert score.brier == pytest.approx(0.36)
    assert score.direction_hit is True
    assert score.range_hit is True
    assert score.relative_return == pytest.approx((382000 / 360000 - 1) - 0.01)


def test_summary():
    t1 = ticket(ticket_id="a", probability=0.8)
    t2 = ticket(ticket_id="b", probability=0.2, direction="down")
    o1 = ForecastOutcome(NOW + timedelta(days=5), 382000, 1)
    o2 = ForecastOutcome(NOW + timedelta(days=5), 350000, 0)
    summary = calibration_summary([score_ticket(t1, o1), score_ticket(t2, o2)])
    assert summary["n"] == 2
    assert summary["mean_brier"] == pytest.approx(0.04)
    assert summary["direction_hit_rate"] == pytest.approx(1.0)
