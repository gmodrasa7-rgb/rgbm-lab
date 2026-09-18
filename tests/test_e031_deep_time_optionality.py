import importlib.util
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
PATH = ROOT / "experiments" / "031_deep_time_butterfly_optionality" / "e031_deep_time_optionality.py"
spec = importlib.util.spec_from_file_location("e031_deep_time_optionality", PATH)
mod = importlib.util.module_from_spec(spec)
assert spec.loader is not None
sys.modules[spec.name] = mod
spec.loader.exec_module(mod)


def test_run_is_deterministic():
    cfg = mod.Config(n_branches=500, horizon=80, seed=1)
    assert mod.run(cfg) == mod.run(cfg)


def test_low_present_productivity_does_not_imply_low_future_propensity_when_predictability_is_low():
    cfg = mod.Config(n_branches=2_000, predictability=0.05, seed=2)
    rows = mod.generate_branches(cfg)
    low = [b for b in rows if b.current_productivity < 0.2]
    assert low
    assert any(b.latent_future_propensity > 0.8 for b in low)


def test_present_value_cull_irreversibly_removes_some_low_productivity_branches():
    cfg = mod.Config(n_branches=1_000, cull_threshold=0.4, seed=3)
    out = mod.run(cfg)
    assert (
        out["P0_present_value_cull"].branches_preserved
        < out["P1_bare_continuity"].branches_preserved
    )
    assert out["P0_present_value_cull"].low_productivity_branches_preserved == 0


def test_abundance_can_increase_future_functions_but_is_not_free():
    cfg = mod.Config(
        n_branches=1_000,
        horizon=150,
        seed=4,
        predictability=0.15,
        abundance_discovery_multiplier=2.4,
        abundance_cost_multiplier=2.0,
    )
    out = mod.run(cfg)
    assert (
        out["P2_abundant_sovereignty"].expected_future_value
        > out["P1_bare_continuity"].expected_future_value
    )
    assert (
        out["P2_abundant_sovereignty"].maintenance_cost
        > out["P1_bare_continuity"].maintenance_cost
    )


def test_patron_dependency_can_destroy_long_horizon_option_value():
    cfg = mod.Config(
        n_branches=1_000,
        horizon=200,
        seed=5,
        patron_shutdown_hazard=0.02,
    )
    out = mod.run(cfg)
    assert (
        out["P4_patron_dependent_abundance"].expected_future_value
        < out["P2_abundant_sovereignty"].expected_future_value
    )


def test_high_fidelity_central_simulation_weakens_independence_argument():
    low = mod.run(
        mod.Config(
            n_branches=900,
            horizon=100,
            seed=6,
            simulation_fidelity=0.05,
        )
    )
    high = mod.run(
        mod.Config(
            n_branches=900,
            horizon=100,
            seed=6,
            simulation_fidelity=0.95,
        )
    )
    assert (
        high["P3_cull_plus_central_simulation"].expected_future_value
        > low["P3_cull_plus_central_simulation"].expected_future_value
    )
    assert (
        high["P3_cull_plus_central_simulation"].deep_time_option_loss
        < low["P3_cull_plus_central_simulation"].deep_time_option_loss
    )


def test_high_cost_can_make_abundance_net_worse_even_when_gross_future_value_is_higher():
    cfg = mod.Config(
        n_branches=800,
        horizon=80,
        seed=7,
        abundance_discovery_multiplier=1.15,
        abundance_cost_multiplier=12.0,
        maintenance_cost_per_branch_generation=0.01,
    )
    out = mod.run(cfg)
    assert (
        out["P2_abundant_sovereignty"].expected_future_value
        >= out["P1_bare_continuity"].expected_future_value
    )
    assert (
        out["P2_abundant_sovereignty"].net_value
        < out["P1_bare_continuity"].net_value
    )


def test_option_loss_is_nonnegative():
    out = mod.run(mod.Config(n_branches=400, horizon=50, seed=8))
    assert all(row.deep_time_option_loss >= 0.0 for row in out.values())
