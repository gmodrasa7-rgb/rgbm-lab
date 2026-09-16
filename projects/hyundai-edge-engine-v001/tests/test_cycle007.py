from hyundai_edge.short_reconstruction import TimedSignal, reconstruct_short_state


def s(value: float, age: float = 0.0, half_life: float = 2.0) -> TimedSignal:
    return TimedSignal(value_z=value, age_days=age, half_life_days=half_life)


def test_short_build_requires_inventory_confirmation_not_turnover_alone():
    turnover_only = reconstruct_short_state({"short_turnover_z": s(2.5)})
    assert turnover_only.state in {"ambiguous", "insufficient_fresh_evidence"}
    assert any("without inventory confirmation" in c for c in turnover_only.contradictions)

    confirmed = reconstruct_short_state({
        "short_turnover_z": s(1.5),
        "borrow_balance_delta_z": s(1.4),
        "reported_net_short_delta_z": s(1.2),
        "borrow_return_z": s(-0.3),
    })
    assert confirmed.state == "new_short_build"
    assert confirmed.support_scores["new_short_build"] > confirmed.support_scores["short_cover"]


def test_short_cover_state_from_returns_and_falling_inventory():
    result = reconstruct_short_state({
        "short_turnover_z": s(1.0),
        "borrow_balance_delta_z": s(-1.3),
        "borrow_return_z": s(1.5),
        "reported_net_short_delta_z": s(-1.1),
    })
    assert result.state == "short_cover"
    assert result.support_scores["short_cover"] > 0.8


def test_stale_short_signals_decay_instead_of_dominating():
    fresh = reconstruct_short_state({
        "borrow_balance_delta_z": s(2.0, age=0, half_life=1),
        "reported_net_short_delta_z": s(2.0, age=0, half_life=1),
    })
    stale = reconstruct_short_state({
        "borrow_balance_delta_z": s(2.0, age=10, half_life=1),
        "reported_net_short_delta_z": s(2.0, age=10, half_life=1),
    })
    assert fresh.support_scores["new_short_build"] > stale.support_scores["new_short_build"]
    assert stale.state == "insufficient_fresh_evidence"


def test_hedge_like_activity_can_dominate_without_directional_inventory_build():
    result = reconstruct_short_state({
        "uptick_exempt_share_z": s(2.2),
        "ssf_oi_delta_z": s(1.5),
        "ssf_basis_z": s(1.0),
        "reported_net_short_delta_z": s(0.0),
    })
    assert result.state == "hedge_like_activity"
    assert result.support_scores["hedge_like_activity"] > result.support_scores["new_short_build"]


def test_conflicting_inventory_footprints_are_explicit():
    result = reconstruct_short_state({
        "short_turnover_z": s(2.0),
        "borrow_balance_delta_z": s(1.5),
        "borrow_return_z": s(1.8),
        "reported_net_short_delta_z": s(-1.2),
    })
    assert result.state in {"ambiguous", "short_cover", "new_short_build"}
    assert result.contradictions
    assert result.calibrated is False
