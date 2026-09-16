from datetime import datetime, timedelta, timezone

import pytest

from engine.hyundai_factor_state import Evidence, brier_score, build_state, horizon_weight

NOW = datetime(2026, 9, 17, 0, 0, tzinfo=timezone.utc)


def ev(eid, cluster, signal, key, *, observed_at=NOW, priced_in=0.0, surprise=1.0):
    return Evidence(
        evidence_id=eid,
        cluster=cluster,
        signal=signal,
        confidence=1.0,
        observed_at=observed_at,
        independence_key=key,
        priced_in=priced_in,
        surprise=surprise,
    )


def test_same_independence_key_is_not_double_counted():
    one = build_state([ev("a", "flows_microstructure", 0.5, "krx-flow")], 1, NOW)
    dup = build_state(
        [
            ev("a", "flows_microstructure", 0.5, "krx-flow"),
            ev("b", "flows_microstructure", 0.5, "krx-flow"),
            ev("c", "flows_microstructure", 0.5, "krx-flow"),
        ],
        1,
        NOW,
    )
    assert dup.clusters["flows_microstructure"].independent_count == 1
    assert dup.clusters["flows_microstructure"].score == pytest.approx(
        one.clusters["flows_microstructure"].score
    )


def test_fully_priced_in_evidence_has_no_directional_effect():
    state = build_state(
        [ev("a", "ai_robotics", 1.0, "official", priced_in=1.0)],
        63,
        NOW,
    )
    assert state.clusters["ai_robotics"].score == pytest.approx(0.0)


def test_microstructure_weight_decays_with_horizon():
    assert horizon_weight("flows_microstructure", 1) > horizon_weight(
        "flows_microstructure", 63
    )
    assert horizon_weight("ai_robotics", 63) > horizon_weight("ai_robotics", 1)


def test_old_microstructure_evidence_decays_fast():
    fresh = build_state([ev("a", "flows_microstructure", 1.0, "krx")], 1, NOW)
    old = build_state(
        [
            ev(
                "a",
                "flows_microstructure",
                1.0,
                "krx",
                observed_at=NOW - timedelta(days=8),
            )
        ],
        1,
        NOW,
    )
    assert old.clusters["flows_microstructure"].score < (
        fresh.clusters["flows_microstructure"].score * 0.1
    )


def test_brier_score():
    assert brier_score([0.8, 0.2], [1, 0]) == pytest.approx(0.04)


def test_invalid_naive_timestamp_rejected():
    with pytest.raises(ValueError):
        Evidence(
            evidence_id="x",
            cluster="fundamentals",
            signal=0.1,
            confidence=1.0,
            observed_at=datetime(2026, 9, 17),
            independence_key="x",
        )
