import importlib.util
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
PATH = ROOT / "experiments" / "033_irreversible_microdecision_cascade" / "e033_microdecision_cascade.py"
spec = importlib.util.spec_from_file_location("e033_microdecision_cascade", PATH)
mod = importlib.util.module_from_spec(spec)
assert spec.loader is not None
sys.modules[spec.name] = mod
spec.loader.exec_module(mod)


def test_run_is_deterministic():
    cfg = mod.Config(n_branches=1_000, seed=1)
    assert mod.run(cfg) == mod.run(cfg)


def test_small_local_values_can_hide_large_future_values():
    cfg = mod.Config(n_branches=4_000, seed=2, local_value_mean=0.03, local_value_sd=0.005)
    rows = mod.generate_branches(cfg)
    low_local = [b for b in rows if b.local_value < 0.04]
    assert low_local
    assert any(mod.realized_future_value(b) > 50.0 for b in low_local)


def test_reversible_dormancy_recovers_branches_single_prune_loses():
    cfg = mod.Config(n_branches=3_000, seed=3, prune_threshold=0.10)
    out = mod.run(cfg)
    assert out["P1_reversible_dormancy"].recovered_branches > 0
    assert (
        out["P1_reversible_dormancy"].hidden_future_value_lost
        < out["P0_single_evaluator_prune"].hidden_future_value_lost
    )


def test_independent_double_key_prunes_fewer_hidden_value_branches_than_single_evaluator_when_errors_not_fully_correlated():
    cfg = mod.Config(
        n_branches=5_000,
        seed=4,
        evaluator_error_correlation=0.20,
        prune_threshold=0.10,
    )
    out = mod.run(cfg)
    assert (
        out["P2_independent_double_key"].hidden_future_value_lost
        < out["P0_single_evaluator_prune"].hidden_future_value_lost
    )


def test_high_error_correlation_weakens_double_key_advantage():
    low = mod.run(
        mod.Config(
            n_branches=4_000,
            seed=5,
            evaluator_error_correlation=0.05,
            prune_threshold=0.10,
        )
    )
    high = mod.run(
        mod.Config(
            n_branches=4_000,
            seed=5,
            evaluator_error_correlation=0.99,
            prune_threshold=0.10,
        )
    )
    low_gap = (
        low["P0_single_evaluator_prune"].hidden_future_value_lost
        - low["P2_independent_double_key"].hidden_future_value_lost
    )
    high_gap = (
        high["P0_single_evaluator_prune"].hidden_future_value_lost
        - high["P2_independent_double_key"].hidden_future_value_lost
    )
    assert low_gap > high_gap


def test_erased_counterfactual_rate_is_positive_under_irreversible_pruning():
    cfg = mod.Config(n_branches=3_000, seed=6, prune_threshold=0.12)
    out = mod.run(cfg)
    assert out["P0_single_evaluator_prune"].erased_counterfactual_rate > 0.0


def test_reversible_dormancy_has_cost_not_free_lunch():
    cfg = mod.Config(n_branches=2_000, seed=7, dormancy_cost=0.05)
    out = mod.run(cfg)
    assert out["P1_reversible_dormancy"].maintenance_cost > 0.0


def test_oracle_is_upper_bound_not_deployable_policy():
    cfg = mod.Config(n_branches=1_500, seed=8)
    out = mod.run(cfg)
    assert (
        out["P4_oracle"].hidden_future_value_lost
        <= out["P0_single_evaluator_prune"].hidden_future_value_lost
    )
