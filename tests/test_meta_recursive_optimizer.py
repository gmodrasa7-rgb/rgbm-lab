from pathlib import Path
import sys


ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from engine.meta_recursive_optimizer import (  # noqa: E402
    MetaEvaluation,
    MetaRecursiveOptimizer,
    SearchPolicy,
)


def good_eval(**changes):
    values = {
        "heldout_robustness": 0.8,
        "counterexample_discovery": 0.8,
        "calibration": 0.8,
        "transfer": 0.7,
        "lineage_diversity": 0.7,
        "reproducibility": 0.9,
        "complexity_cost": 0.3,
        "compute_cost": 0.3,
        "leakage_penalty": 0.0,
    }
    values.update(changes)
    return MetaEvaluation(**values)


def test_meta_kill_conditions_are_causally_applied_to_candidate_acceptance():
    def evaluator(policy, heldout_ids):
        return good_eval(leakage_penalty=0.30)

    optimizer = MetaRecursiveOptimizer(evaluator)
    candidate = optimizer.evaluate(SearchPolicy({"x": 1.0}), ["holdout-A"])
    assert candidate.evaluation.killed
    assert candidate.score == float("-inf")
    assert "leakage" in candidate.evaluation.kill_reason


def test_low_reproducibility_is_killed_even_if_evaluator_does_not_mark_killed():
    def evaluator(policy, heldout_ids):
        return good_eval(reproducibility=0.20)

    optimizer = MetaRecursiveOptimizer(evaluator)
    candidate = optimizer.evaluate(SearchPolicy({"x": 1.0}), ["holdout-A"])
    assert candidate.evaluation.killed
    assert "not reproducible" in candidate.evaluation.kill_reason


def test_declared_train_holdout_overlap_is_killed_before_selection():
    def evaluator(policy, heldout_ids):
        return good_eval()

    optimizer = MetaRecursiveOptimizer(evaluator)
    policy = SearchPolicy({"x": 1.0}, tuned_on_ids=("train-A", "shared-X"))
    candidate = optimizer.evaluate(policy, ["holdout-B", "shared-X"])
    assert candidate.evaluation.killed
    assert candidate.evaluation.leakage_penalty >= 1.0
    assert "shared-X" in candidate.evaluation.kill_reason


def test_disjoint_train_holdout_policy_can_survive_meta_guard():
    def evaluator(policy, heldout_ids):
        return good_eval()

    optimizer = MetaRecursiveOptimizer(evaluator)
    policy = SearchPolicy({"x": 1.0}, tuned_on_ids=("train-A",))
    candidate = optimizer.evaluate(policy, ["holdout-B"])
    assert not candidate.evaluation.killed
    assert candidate.score != float("-inf")
