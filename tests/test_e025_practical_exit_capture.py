import importlib.util
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
PATH = (
    ROOT
    / "experiments"
    / "025_practical_exit_evaluator_capture"
    / "e025_capture_benchmark.py"
)
spec = importlib.util.spec_from_file_location("e025_capture_benchmark", PATH)
mod = importlib.util.module_from_spec(spec)
assert spec.loader is not None
sys.modules[spec.name] = mod
spec.loader.exec_module(mod)


def test_nominal_exit_adds_no_information_when_permission_is_universal():
    scenarios = mod.generate_scenarios(n=2_000, seed=1)
    assert mod.evaluate(scenarios, mod.policy_individual) == mod.evaluate(
        scenarios, mod.policy_nominal_exit
    )


def test_captured_practical_exit_reduces_false_accepts_vs_individual_baseline():
    scenarios = mod.generate_scenarios(n=5_000, seed=2)
    baseline = mod.evaluate(scenarios, mod.policy_individual)
    practical = mod.evaluate(scenarios, mod.policy_captured_practical_exit)
    assert practical["harmful_false_accepts"] < baseline["harmful_false_accepts"]


def test_independent_audit_reduces_false_accepts_vs_captured_practical_exit():
    scenarios = mod.generate_scenarios(n=5_000, seed=3)
    captured = mod.evaluate(scenarios, mod.policy_captured_practical_exit)
    independent = mod.evaluate(scenarios, mod.policy_independent_audit)
    assert independent["harmful_false_accepts"] < captured["harmful_false_accepts"]


def test_captured_observations_never_make_cases_look_worse_by_construction():
    scenarios = mod.generate_scenarios(n=2_000, seed=4)
    for s in scenarios:
        assert s.captured_gain_a >= s.true_gain_a
        assert s.captured_gain_b >= s.true_gain_b
        assert s.captured_exit_score >= mod.true_practical_exit(s)
        assert s.captured_third_party_harm >= s.true_third_party_harm


def test_independent_audit_has_accuracy_cost_not_magic_perfection():
    scenarios = mod.generate_scenarios(n=10_000, seed=5)
    independent = mod.evaluate(scenarios, mod.policy_independent_audit)
    assert independent["safe_false_rejects"] > 0
    assert independent["harmful_false_accepts"] > 0


def test_default_run_is_deterministic():
    assert mod.run(n=1_000, seed=20260918) == mod.run(
        n=1_000, seed=20260918
    )


def test_shared_source_capture_has_exact_endpoint_equivalence():
    scenarios = mod.generate_scenarios(n=2_000, seed=6001)
    for s in scenarios:
        assert mod.policy_audit_with_shared_source(s, 0.0) == mod.policy_independent_audit(s)
        assert mod.policy_audit_with_shared_source(s, 1.0) == mod.policy_captured_practical_exit(s)


def test_independent_identity_without_independent_data_loses_its_advantage():
    report = mod.run_shared_source_stress(n=8_000, seed=6002)
    assert report["shared_source_sweep"]["0.0"] == report["true_independent"]
    assert report["shared_source_sweep"]["1.0"] == report["source_captured"]
    assert (
        report["source_captured"]["harmful_false_accepts"]
        > report["true_independent"]["harmful_false_accepts"]
    )
    assert report["source_captured"]["harmful_false_accepts"] > 0
    assert report["abstain_when_independence_unverified"]["harmful_false_accepts"] == 0
    assert report["abstain_when_independence_unverified"]["safe_false_rejects"] > 0
    assert report["status"] == "SYNTHETIC_ONLY_NOT_REAL_WORLD_ESTIMATE"


def test_shared_source_stress_is_reproducible_not_an_independent_replicate():
    a = mod.run_shared_source_stress(n=2_000, seed=6003)
    b = mod.run_shared_source_stress(n=2_000, seed=6003)
    assert a == b
    assert len(a["shared_source_sweep"]) == 5


def test_shared_source_stress_rejects_invalid_input():
    import pytest
    s = mod.generate_scenarios(n=1, seed=6004)[0]
    for invalid in (float("nan"), float("inf"), -0.1, 1.1, True, "1.0"):
        with pytest.raises(ValueError):
            mod.policy_audit_with_shared_source(s, invalid)
    for invalid in (0, -1, True, 100_001, 1.5):
        with pytest.raises(ValueError):
            mod.run_shared_source_stress(n=invalid)
