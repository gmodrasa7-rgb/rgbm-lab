import importlib.util
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
PATH = ROOT / "experiments" / "026_structured_disagreement_information_gain" / "e026_independence_sweep.py"
spec = importlib.util.spec_from_file_location("e026_independence_sweep", PATH)
mod = importlib.util.module_from_spec(spec)
assert spec.loader is not None
sys.modules[spec.name] = mod
spec.loader.exec_module(mod)


def test_run_is_deterministic():
    cfg = mod.Config(n_tasks=4_000, seed=1)
    assert mod.run(cfg) == mod.run(cfg)


def test_independent_static_pool_gets_no_free_interaction_bonus():
    cfg = mod.Config(n_tasks=5_000, seed=2)
    results = mod.run(cfg)
    assert results["independent_static_pool"] == results["independent_structured_toy"]


def test_independent_lineages_reduce_failure_persistence_under_strong_shift():
    cfg = mod.Config(
        n_tasks=12_000,
        seed=3,
        shift_probability=0.55,
        shift_strength=1.8,
        lineage_bias_sd=0.25,
        noise_sd=0.65,
    )
    results = mod.run(cfg)
    independent = results["independent_static_pool"]
    correlated = results["same_lineage_rho_0_95"]
    assert independent.shift_correctness > correlated.shift_correctness
    assert independent.failure_correlation_proxy < correlated.failure_correlation_proxy


def test_nominal_many_same_lineage_does_not_erase_systematic_bias():
    cfg = mod.Config(
        n_tasks=10_000,
        seed=4,
        shift_probability=0.50,
        shift_strength=1.7,
        lineage_bias_sd=0.20,
        noise_sd=0.60,
    )
    results = mod.run(cfg)
    assert (
        results["same_lineage_rho_0_70"].shift_correctness
        < results["independent_static_pool"].shift_correctness
    )


def test_independence_can_introduce_false_corrections_on_normal_cases():
    cfg = mod.Config(
        n_tasks=12_000,
        seed=5,
        shift_probability=0.05,
        shift_strength=1.2,
        lineage_bias_sd=0.60,
        noise_sd=0.40,
    )
    results = mod.run(cfg)
    # The mechanism is not free: independent lineage variation sometimes changes
    # a correct strong-baseline answer into a wrong ensemble answer.
    assert results["independent_static_pool"].false_correction_rate > 0.0


def test_correlation_sweep_keeps_cost_matched():
    cfg = mod.Config(n_tasks=3_000, seed=6)
    sweep = mod.correlation_sweep(cfg)
    assert len({row.cost_units for row in sweep.values()}) == 1
    assert next(iter(sweep.values())).cost_units == cfg.members
