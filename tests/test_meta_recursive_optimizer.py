from pathlib import Path
import sys

import pytest


ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from engine.benchmark_registry import (  # noqa: E402
    BenchmarkCase,
    BenchmarkPartition,
    BenchmarkRegistryError,
    make_registry,
)
from engine.meta_recursive_optimizer import (  # noqa: E402
    MetaEvaluation,
    MetaEvaluationValidationError,
    MetaRecursiveOptimizer,
    SearchPolicy,
    score_meta,
)




def benchmark(case_id, partition=BenchmarkPartition.TUNING, *, lineage=None):
    return BenchmarkCase(
        case_id=case_id,
        partition=partition,
        environment_id=f"env:{case_id}",
        lineage_id=lineage or f"lineage:{case_id}",
        source_refs=(f"source:{case_id}",),
    )


def registry(*cases):
    return make_registry(cases)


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

    optimizer = MetaRecursiveOptimizer(
        evaluator,
        benchmark_registry=registry(benchmark("holdout-A")),
    )
    candidate = optimizer.evaluate(SearchPolicy({"x": 1.0}), ["holdout-A"])
    assert candidate.evaluation.killed
    assert candidate.score == float("-inf")
    assert "leakage" in candidate.evaluation.kill_reason


def test_low_reproducibility_is_killed_even_if_evaluator_does_not_mark_killed():
    def evaluator(policy, heldout_ids):
        return good_eval(reproducibility=0.20)

    optimizer = MetaRecursiveOptimizer(
        evaluator,
        benchmark_registry=registry(benchmark("holdout-A")),
    )
    candidate = optimizer.evaluate(SearchPolicy({"x": 1.0}), ["holdout-A"])
    assert candidate.evaluation.killed
    assert "not reproducible" in candidate.evaluation.kill_reason


def test_declared_train_holdout_overlap_is_killed_before_selection():
    def evaluator(policy, heldout_ids):
        return good_eval()

    optimizer = MetaRecursiveOptimizer(
        evaluator,
        benchmark_registry=registry(
            benchmark("train-A", BenchmarkPartition.PROPOSAL),
            benchmark("shared-X"),
            benchmark("holdout-B"),
        ),
    )
    policy = SearchPolicy({"x": 1.0}, tuned_on_ids=("train-A", "shared-X"))
    candidate = optimizer.evaluate(policy, ["holdout-B", "shared-X"])
    assert candidate.evaluation.killed
    assert candidate.evaluation.leakage_penalty >= 1.0
    assert "shared-X" in candidate.evaluation.kill_reason


def test_disjoint_train_holdout_policy_can_survive_meta_guard():
    def evaluator(policy, heldout_ids):
        return good_eval()

    optimizer = MetaRecursiveOptimizer(
        evaluator,
        benchmark_registry=registry(
            benchmark("train-A", BenchmarkPartition.PROPOSAL),
            benchmark("holdout-B"),
        ),
    )
    policy = SearchPolicy({"x": 1.0}, tuned_on_ids=("train-A",))
    candidate = optimizer.evaluate(policy, ["holdout-B"])
    assert not candidate.evaluation.killed
    assert candidate.score != float("-inf")


def test_selected_generation_records_evaluation_ids_as_future_tuning_history():
    def evaluator(policy, heldout_ids):
        robustness = min(1.0, 0.50 + 0.05 * policy.beam_width)
        return good_eval(heldout_robustness=robustness)

    optimizer = MetaRecursiveOptimizer(
        evaluator,
        benchmark_registry=registry(
            benchmark("design-A", BenchmarkPartition.PROPOSAL),
            benchmark("selection-B"),
            benchmark("selection-C"),
        ),
        beam_width=2,
        min_meta_improvement=0.01,
    )
    seed = SearchPolicy({"x": 1.0}, beam_width=2, tuned_on_ids=("design-A",))
    survivors = optimizer.run_generation([seed], ["selection-B", "selection-C"])
    assert survivors
    for policy in survivors:
        assert {"design-A", "selection-B", "selection-C"}.issubset(set(policy.tuned_on_ids))
        assert "selected_on_evaluation_set" in policy.mutation


def test_reusing_a_previous_selection_set_in_next_generation_yields_no_survivor():
    def evaluator(policy, heldout_ids):
        robustness = min(1.0, 0.50 + 0.05 * policy.beam_width)
        return good_eval(heldout_robustness=robustness)

    optimizer = MetaRecursiveOptimizer(
        evaluator,
        benchmark_registry=registry(benchmark("reuse-X")),
        beam_width=2,
        min_meta_improvement=0.01,
    )
    first = optimizer.run_generation([SearchPolicy({"x": 1.0}, beam_width=2)], ["reuse-X"])
    assert first
    second = optimizer.run_generation(first, ["reuse-X"])
    assert second == []


def test_nonfinite_metric_is_rejected_not_silently_clamped():
    with pytest.raises(MetaEvaluationValidationError, match="finite"):
        score_meta(good_eval(calibration=float("nan")))


def test_out_of_range_metric_is_rejected_not_silently_clamped():
    with pytest.raises(MetaEvaluationValidationError, match=r"\[0, 1\]"):
        score_meta(good_eval(transfer=1.7))


def test_unknown_meta_weight_key_is_rejected():
    with pytest.raises(MetaEvaluationValidationError, match="unknown meta weight keys"):
        score_meta(good_eval(), {"heldout_robustness": 1.0, "unknown_weight": 1.0})


@pytest.mark.parametrize("bad_weight", [float("nan"), float("inf"), float("-inf")])
def test_nonfinite_meta_weight_is_rejected(bad_weight):
    weights = dict({
        "heldout_robustness": 2.0,
        "counterexample_discovery": 2.0,
        "calibration": 1.5,
        "transfer": 1.5,
        "lineage_diversity": 0.75,
        "reproducibility": 1.5,
        "complexity_cost": -0.75,
        "compute_cost": -0.75,
        "leakage_penalty": -2.0,
    })
    weights["heldout_robustness"] = bad_weight

    with pytest.raises(MetaEvaluationValidationError, match="must be finite"):
        score_meta(good_eval(), weights)


def test_meta_optimizer_rejects_unregistered_selection_case():
    def evaluator(policy, evaluation_ids):
        return good_eval()

    optimizer = MetaRecursiveOptimizer(
        evaluator,
        benchmark_registry=registry(benchmark("registered-A")),
    )

    with pytest.raises(BenchmarkRegistryError, match="unregistered benchmark ids"):
        optimizer.run_generation(
            [SearchPolicy({"x": 1.0})],
            ["unregistered-X"],
        )


def test_meta_optimizer_selection_path_rejects_validation_partition():
    def evaluator(policy, evaluation_ids):
        return good_eval()

    optimizer = MetaRecursiveOptimizer(
        evaluator,
        benchmark_registry=registry(
            benchmark("validation-A", BenchmarkPartition.VALIDATION),
        ),
    )

    with pytest.raises(BenchmarkRegistryError, match="required partition tuning"):
        optimizer.run_generation(
            [SearchPolicy({"x": 1.0})],
            ["validation-A"],
        )


def test_renamed_tuning_case_with_same_lineage_is_killed_as_leakage():
    def evaluator(policy, evaluation_ids):
        return good_eval()

    optimizer = MetaRecursiveOptimizer(
        evaluator,
        benchmark_registry=registry(
            benchmark("tune-old", lineage="shared-lineage"),
            benchmark("tune-renamed", lineage="shared-lineage"),
        ),
    )
    policy = SearchPolicy({"x": 1.0}, tuned_on_ids=("tune-old",))

    candidate = optimizer.evaluate(policy, ["tune-renamed"])

    assert candidate.evaluation.killed
    assert candidate.evaluation.leakage_penalty == 1.0
    assert "shared-lineage" in candidate.evaluation.kill_reason


def test_policy_tuning_history_cannot_reference_validation_case():
    def evaluator(policy, evaluation_ids):
        return good_eval()

    optimizer = MetaRecursiveOptimizer(
        evaluator,
        benchmark_registry=registry(
            benchmark("validation-old", BenchmarkPartition.VALIDATION),
            benchmark("tune-new"),
        ),
    )
    policy = SearchPolicy({"x": 1.0}, tuned_on_ids=("validation-old",))

    with pytest.raises(BenchmarkRegistryError, match="proposal/tuning"):
        optimizer.evaluate(policy, ["tune-new"])


# Objective evidence is NOT a proxy score, and an apparently complete packet
# never automatically proves independent review or authorizes promotion.
from dataclasses import replace as dataclass_replace
from engine.meta_recursive_optimizer import (
    MetaCandidate, ObjectivePromotionEvidence, assess_objective_promotion,
)


def objective_fixture():
    tuning = benchmark("tune-A", BenchmarkPartition.TUNING, lineage="tuned")
    validation = benchmark("validate-A", BenchmarkPartition.VALIDATION, lineage="new")
    registry_ = registry(tuning, validation)
    policy = SearchPolicy({"x": 1.0}, tuned_on_ids=("tune-A",))
    candidate = MetaCandidate(policy, good_eval(), 99.0)
    evidence = ObjectivePromotionEvidence(
        candidate_policy_id=policy.policy_id,
        baseline_policy_id="immutable_prior_baseline",
        objective_anchor_sha256="a" * 64,
        objective_gain=0.3,
        user_cost_delta=-0.1,
        third_party_harm_delta=0.0,
        practical_exit_preserved=True,
        independent_raw_audit=True,
        evaluator_actor="outside_evaluator",
        developer_actor="agent_developer",
        validation_case_ids=("validate-A",),
        evidence_refs=("receipt:primary-evidence",),
        rollback_commit_sha="b" * 40,
        negative_cases_preserved=True,
    )
    return candidate, evidence, registry_


def test_proxy_score_alone_never_promotes_canonical_action():
    candidate, evidence, cases = objective_fixture()
    result = assess_objective_promotion(candidate, evidence, cases)
    assert result.status == "EXTERNAL_REVIEW_REQUIRED"
    assert result.automatic_promotion_allowed is False
    assert "self_report_not_independent_proof" in result.reason_codes


@pytest.mark.parametrize("bad", [
    {"objective_gain": 0.0},
    {"objective_gain": -0.2},
    {"user_cost_delta": 0.001},
    {"third_party_harm_delta": 0.001},
    {"practical_exit_preserved": False},
    {"negative_cases_preserved": False},
])
def test_high_proxy_score_cannot_outweigh_objective_harm(bad):
    candidate, evidence, cases = objective_fixture()
    result = assess_objective_promotion(candidate, dataclass_replace(evidence, **bad), cases)
    assert result.status == "REJECT"
    assert not result.automatic_promotion_allowed


@pytest.mark.parametrize("missing", [
    {"objective_gain": None},
    {"objective_gain": float("nan")},
    {"user_cost_delta": None},
    {"independent_raw_audit": False},
    {"evaluator_actor": "agent_developer"},
    {"validation_case_ids": ()},
    {"evidence_refs": ()},
    {"rollback_commit_sha": ""},
    {"objective_anchor_sha256": ""},
    {"candidate_policy_id": "wrong"},
])
def test_unverified_or_invalid_objective_evidence_is_hold(missing):
    candidate, evidence, cases = objective_fixture()
    result = assess_objective_promotion(candidate, dataclass_replace(evidence, **missing), cases)
    assert result.status == "HOLD"
    assert not result.automatic_promotion_allowed


def test_reused_training_case_cannot_masquerade_as_validation():
    candidate, evidence, cases = objective_fixture()
    result = assess_objective_promotion(
        candidate, dataclass_replace(evidence, validation_case_ids=("tune-A",)), cases
    )
    assert result.status == "HOLD"
    assert "validation_partition_invalid" in result.reason_codes


def test_meta_failure_blocks_even_high_objective_claim():
    candidate, evidence, cases = objective_fixture()
    bad = dataclass_replace(candidate, evaluation=dataclass_replace(candidate.evaluation, killed=True))
    result = assess_objective_promotion(bad, evidence, cases)
    assert result.status == "REJECT"


def test_third_party_and_user_costs_are_distinct_dimensions():
    candidate, evidence, cases = objective_fixture()
    bad_cost = dataclass_replace(evidence, user_cost_delta=0.3, third_party_harm_delta=-0.1)
    bad_harm = dataclass_replace(evidence, user_cost_delta=-0.3, third_party_harm_delta=0.1)
    assert "user_burden_regression" in assess_objective_promotion(candidate, bad_cost, cases).reason_codes
    assert "third_party_harm_regression" in assess_objective_promotion(candidate, bad_harm, cases).reason_codes


def test_continuity_entrypoints_preserve_objective_promotion_gate():
    agents = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
    bootstrap = (ROOT / "runtime/SESSION_BOOTSTRAP_v0_2_KO.md").read_text(encoding="utf-8")
    for text in (agents, bootstrap):
        assert "assess_objective_promotion" in text
        assert "USER_OBJECTIVE_FAILURE_COST_GATE_2026-10-10_KO.md" in text
    assert "FINAL_PURPOSE_AND_INVARIANTS_v0_10_KO.md" in bootstrap
