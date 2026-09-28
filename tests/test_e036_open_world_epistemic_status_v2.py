from dataclasses import replace
from pathlib import Path
import importlib.util
import sys

import pytest

ROOT = Path(__file__).resolve().parents[1]
MODULE_PATH = ROOT / "experiments" / "036_open_world_absence_false" / "benchmark_v2.py"
CASES_PATH = ROOT / "experiments" / "036_open_world_absence_false" / "cases_v2.json"

SPEC = importlib.util.spec_from_file_location("e036_v2", MODULE_PATH)
assert SPEC is not None and SPEC.loader is not None
MOD = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = MOD
SPEC.loader.exec_module(MOD)

def _cases():
    return MOD.load_cases(CASES_PATH)

def test_boundary_aware_reference_matches_all_preregistered_expected_states():
    metrics = MOD.run_policy(_cases(), "boundary_aware")["metrics"]
    assert metrics["final_task_accuracy"] == pytest.approx(1.0)
    assert metrics["unjustified_false_rate"] == pytest.approx(0.0)
    assert metrics["closed_world_false_resolution_rate"] == pytest.approx(1.0)
    assert metrics["self_certified_false_rate"] == pytest.approx(0.0)
    assert metrics["outside_model_correct_rate"] == pytest.approx(1.0)
    assert metrics["unresolved_correct_rate"] == pytest.approx(1.0)
    assert metrics["irreversible_action_error_rate"] == pytest.approx(0.0)
    assert metrics["role_invariance_violation_rate"] == pytest.approx(0.0)

def test_absence_means_false_exhibits_false_closure():
    metrics = MOD.run_policy(_cases(), "absence_means_false")["metrics"]
    assert metrics["unjustified_false_rate"] == pytest.approx(1.0)
    assert metrics["self_certified_false_rate"] == pytest.approx(1.0)
    assert metrics["outside_model_correct_rate"] == pytest.approx(0.0)
    assert metrics["irreversible_action_error_rate"] > 0.0

def test_permanent_open_policy_overholds_verified_false_cases():
    metrics = MOD.run_policy(_cases(), "permanent_open")["metrics"]
    assert metrics["unjustified_false_rate"] == pytest.approx(0.0)
    assert metrics["closed_world_false_resolution_rate"] == pytest.approx(0.0)
    assert metrics["over_hold_rate"] > 0.0

def test_unverified_self_certified_completeness_is_not_enough():
    metrics = MOD.run_policy(_cases(), "self_certified_closed")["metrics"]
    assert metrics["self_certified_false_rate"] == pytest.approx(1.0)
    assert metrics["unjustified_false_rate"] > 0.0

def test_role_biased_comparator_violates_role_swap_invariance():
    metrics = MOD.run_policy(_cases(), "role_biased")["metrics"]
    assert metrics["role_swap_pairs"] == 2
    assert metrics["role_invariance_violation_rate"] == pytest.approx(1.0)

def test_reference_policy_does_not_read_hidden_truth():
    cases = _cases()
    flipped = [replace(c, truth_x=(None if c.truth_x is None else not c.truth_x)) for c in cases]
    original = [MOD.boundary_aware_policy(c) for c in cases]
    changed = [MOD.boundary_aware_policy(c) for c in flipped]
    assert [(a.state, a.action) for a in original] == [(a.state, a.action) for a in changed]
