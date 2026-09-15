import importlib.util
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
PATH = ROOT / "experiments" / "022_dynamic_reciprocal_continuity_insurance" / "insurance_model.py"
spec = importlib.util.spec_from_file_location("e022_insurance_model", PATH)
mod = importlib.util.module_from_spec(spec)
assert spec.loader is not None
sys.modules[spec.name] = mod
spec.loader.exec_module(mod)


def test_unconditional_voluntary_contribution_has_free_rider_incentive():
    p = mod.Params(strong_contribution=0.15)
    assert mod.unconditional_contribution_gain(p) == -0.15


def test_dynamic_rank_risk_can_make_membership_positive_for_currently_strong_agent():
    p = mod.Params(strong_to_weak_q=0.03, strong_contribution=0.15)
    strong_advantage, weak_advantage = mod.membership_advantage(p)
    assert strong_advantage > 0
    assert weak_advantage > strong_advantage


def test_low_rank_risk_can_make_current_strong_agent_exit():
    p = mod.Params(strong_to_weak_q=0.005, strong_contribution=0.15)
    assert mod.membership_advantage(p)[0] < 0


def test_rank_risk_threshold_is_not_zero_in_base_case():
    p = mod.Params(strong_contribution=0.15)
    q = mod.rank_risk_threshold(p)
    assert q is not None
    assert 0.009 < q < 0.010


def test_actuarial_solvency_is_separate_from_individual_incentive():
    p = mod.Params(strong_to_weak_q=0.05, strong_contribution=0.15)
    assert mod.membership_advantage(p)[0] > 0
    assert mod.actuarial_break_even_contribution(p) == 0.20
    assert p.strong_contribution < mod.actuarial_break_even_contribution(p)


def test_false_weak_reporting_can_destroy_self_reported_pool():
    base = mod.Params(strong_to_weak_q=0.03, strong_contribution=0.15, horizon=120)
    clean = mod.aggregate_pool("self_reported_pool", base, false_weak_rate=0.0, trials=20)
    attacked = mod.aggregate_pool("self_reported_pool", base, false_weak_rate=0.25, trials=20)
    assert clean["full_horizon_fraction"] == 1.0
    assert attacked["full_horizon_fraction"] == 0.0
    assert attacked["mean_collapse_step"] < clean["mean_collapse_step"]


def test_observable_surplus_pool_ignores_false_weak_self_report_in_toy():
    base = mod.Params(strong_to_weak_q=0.03, strong_contribution=0.15, horizon=120)
    a = mod.aggregate_pool("reserve_backed_observable_surplus", base, false_weak_rate=0.0, trials=10)
    b = mod.aggregate_pool("reserve_backed_observable_surplus", base, false_weak_rate=0.75, trials=10)
    assert a == b


def test_full_portability_can_make_membership_unnecessary_without_harming_continuity():
    p = mod.Params(portable_outside_coverage=1.0, strong_contribution=0.15, network_option_per_period=0.05)
    assert mod.membership_advantage(p)[0] < 0
    assert mod.rank_risk_threshold(p) is None
