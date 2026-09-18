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
