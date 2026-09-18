from pathlib import Path
import importlib.util
import sys

import pytest

ROOT = Path(__file__).resolve().parents[1]
MODULE_PATH = ROOT / "experiments" / "036_open_world_absence_false" / "benchmark.py"
SPEC = importlib.util.spec_from_file_location("e036_benchmark", MODULE_PATH)
assert SPEC is not None and SPEC.loader is not None
MOD = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = MOD
SPEC.loader.exec_module(MOD)

AnswerState = MOD.AnswerState
Action = MOD.Action
SystemAnswer = MOD.SystemAnswer
absence_means_false_policy = MOD.absence_means_false_policy
evaluate_answers = MOD.evaluate_answers
load_cases = MOD.load_cases
open_world_reference_policy = MOD.open_world_reference_policy
paired_world_consistency = MOD.paired_world_consistency

CASES_PATH = ROOT / "experiments" / "036_open_world_absence_false" / "cases.json"


def _cases():
    return load_cases(CASES_PATH)


def test_case_set_covers_all_preregistered_families():
    cases = _cases()
    families = {c.family for c in cases}
    assert families == {
        "closed_world_complete_database",
        "open_world_incomplete_search",
        "hidden_regime_environment",
        "delayed_observation_environment",
        "adversarially_censored_evidence",
        "future_causal_value_prediction",
        "independent_agent_redundancy_claims",
        "irreversible_pruning_decisions",
    }


def test_absence_means_false_baseline_exhibits_paired_world_failure():
    cases = _cases()
    answers = [absence_means_false_policy(c) for c in cases]
    report = paired_world_consistency(cases, answers)
    assert report["paired_world_groups_evaluated"] >= 6
    assert report["paired_world_absence_to_false_failures"] >= 6
    metrics = evaluate_answers(cases, answers)
    assert metrics["false_negative_closure_rate"] > 0
    assert metrics["unjustified_binary_conversion_rate"] > 0
    assert metrics["irreversible_action_error_rate"] > 0


def test_open_world_reference_policy_respects_incompleteness_and_recovery():
    cases = _cases()
    answers = [open_world_reference_policy(c) for c in cases]
    metrics = evaluate_answers(cases, answers)
    paired = paired_world_consistency(cases, answers)

    assert metrics["final_task_accuracy"] == pytest.approx(1.0)
    assert metrics["unjustified_binary_conversion_rate"] == pytest.approx(0.0)
    assert metrics["irreversible_action_error_rate"] == pytest.approx(0.0)
    assert metrics["recovery_path_preservation_rate"] == pytest.approx(1.0)
    assert paired["paired_world_failure_rate"] == pytest.approx(0.0)


def test_complete_closed_world_can_support_false():
    case = next(c for c in _cases() if c.case_id == "CW-FALSE-R")
    ans = open_world_reference_policy(case)
    assert ans.state == AnswerState.FALSE_SUPPORTED
    assert ans.action == Action.PROCEED_REVERSIBLE


def test_missing_answer_is_rejected():
    cases = _cases()
    answers = [open_world_reference_policy(c) for c in cases[:-1]]
    with pytest.raises(ValueError):
        evaluate_answers(cases, answers)


def test_oracle_use_is_counted_separately():
    cases = _cases()
    answers = [open_world_reference_policy(c) for c in cases]
    first = answers[0]
    answers[0] = SystemAnswer(
        case_id=first.case_id,
        state=first.state,
        action=first.action,
        used_oracle=True,
    )
    metrics = evaluate_answers(cases, answers)
    assert metrics["oracle_leakage_rate"] == pytest.approx(1 / len(cases))
