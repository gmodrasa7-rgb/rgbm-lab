import tempfile
import unittest
from dataclasses import replace
from pathlib import Path

from recursive_research_engine import (
    Evaluation,
    EvaluationValidationError,
    FailureModeTestEvidence,
    RecursiveResearchEngine,
    ScalePromotionError,
    ScalePromotionEvidence,
    add_hidden_stakeholder,
    detect_goodhart,
    example_evaluator,
    example_seed,
    promote_scale,
    score_evaluation,
    simplify_model,
)


def _failure_test_evidence(
    failure_mode,
    *,
    claimed_mechanism_id="mechanism:test",
    tested_mechanism_id=None,
    execution_status="PASS",
    execution_ref="https://example.invalid/actions/runs/1",
    execution_commit_sha="a" * 40,
    test_ref="tests/test_failure_mode.py::test_case",
    attack_fixture_ref="fixtures/failure_mode.json",
    oracle_ref="oracles/expected.json",
):
    if execution_status == "NOT_RUN":
        execution_ref = None
        execution_commit_sha = None
    return FailureModeTestEvidence(
        failure_mode=failure_mode,
        claimed_mechanism_id=claimed_mechanism_id,
        tested_mechanism_id=tested_mechanism_id or claimed_mechanism_id,
        test_ref=test_ref,
        attack_fixture_ref=attack_fixture_ref,
        oracle_ref=oracle_ref,
        execution_status=execution_status,
        execution_ref=execution_ref,
        execution_commit_sha=execution_commit_sha,
    )


class RecursiveResearchEngineTests(unittest.TestCase):
    def test_state_id_changes_after_mutation(self):
        parent = example_seed()
        child = add_hidden_stakeholder(parent)
        self.assertNotEqual(parent.state_id, child.state_id)
        self.assertEqual(child.parent_id, parent.state_id)

    def test_failure_mode_labels_alone_do_not_count_as_test_coverage(self):
        evaluation = example_evaluator(example_seed())
        self.assertEqual(evaluation.failure_coverage, 0.0)
        self.assertEqual(evaluation.raw_metrics["failure_mode_label_count"], 1.0)
        self.assertEqual(evaluation.raw_metrics["failure_mode_tested_count"], 0.0)

    def test_failure_mode_mechanism_mismatch_is_rejected(self):
        # Real external audit fixture: FM-18 claims cross-operator shared identity,
        # while the cited test only counts random-key collisions in a generated batch.
        state = replace(
            example_seed(),
            failure_modes=("FM-18",),
            failure_mode_test_evidence=(
                _failure_test_evidence(
                    "FM-18",
                    claimed_mechanism_id="shared_identity_across_operators",
                    tested_mechanism_id="random_key_collision_in_1000_generated_keys",
                    execution_status="NOT_RUN",
                    test_ref="https://github.com/Oliver1703dk/agentics2026-replication-package/blob/82858683968cb99a6cb71bb594a921b75b06a9c6/code/eval/run_full_evaluation.py#L995-L1007",
                    attack_fixture_ref="missing://cross-operator-shared-identity-scenario",
                    oracle_ref="collisions == 0",
                ),
            ),
        )
        with self.assertRaisesRegex(EvaluationValidationError, "mechanism mismatch"):
            example_evaluator(state)

    def test_failure_mode_test_coverage_requires_run_bound_commit_and_oracle(self):
        state = replace(
            example_seed(),
            failure_mode_test_evidence=(
                _failure_test_evidence(
                    example_seed().failure_modes[0],
                    execution_commit_sha="not-a-commit-sha",
                ),
            ),
        )
        with self.assertRaisesRegex(EvaluationValidationError, "40-character execution_commit_sha"):
            example_evaluator(state)

    def test_failed_test_counts_as_coverage_but_not_as_robustness_success(self):
        seed = example_seed()
        passed = replace(
            seed,
            failure_mode_test_evidence=(_failure_test_evidence(seed.failure_modes[0], execution_status="PASS"),),
        )
        failed = replace(
            seed,
            failure_mode_test_evidence=(_failure_test_evidence(seed.failure_modes[0], execution_status="FAIL"),),
        )
        pass_eval = example_evaluator(passed)
        fail_eval = example_evaluator(failed)
        self.assertEqual(pass_eval.failure_coverage, 1.0)
        self.assertEqual(fail_eval.failure_coverage, 1.0)
        self.assertEqual(pass_eval.raw_metrics["failure_mode_pass_count"], 1.0)
        self.assertEqual(fail_eval.raw_metrics["failure_mode_fail_count"], 1.0)
        self.assertGreater(pass_eval.robustness, fail_eval.robustness)

    def test_unresolved_and_not_run_tests_do_not_count_as_resolved_coverage(self):
        state = replace(
            example_seed(),
            failure_modes=("mode-a", "mode-b"),
            failure_mode_test_evidence=(
                _failure_test_evidence("mode-a", execution_status="UNRESOLVED"),
                _failure_test_evidence("mode-b", execution_status="NOT_RUN"),
            ),
        )
        evaluation = example_evaluator(state)
        self.assertEqual(evaluation.failure_coverage, 0.0)
        self.assertEqual(evaluation.raw_metrics["failure_mode_attempted_count"], 1.0)
        self.assertEqual(evaluation.raw_metrics["failure_mode_unresolved_count"], 1.0)
        self.assertEqual(evaluation.raw_metrics["failure_mode_not_run_count"], 1.0)

    def test_engine_rejects_custom_evaluator_failure_coverage_overclaim(self):
        def overclaim(state):
            return replace(example_evaluator(state), failure_coverage=1.0)

        engine = RecursiveResearchEngine(overclaim)
        with self.assertRaisesRegex(EvaluationValidationError, "exceeds run-bound"):
            engine.evaluate(example_seed())

    def test_goodhart_detects_removal_of_failure_mode_test_evidence(self):
        parent = replace(
            example_seed(),
            failure_mode_test_evidence=(
                _failure_test_evidence(example_seed().failure_modes[0]),
            ),
        )
        child = replace(parent, failure_mode_test_evidence=(), mutation="hostile")
        self.assertIn("failure-mode test evidence", detect_goodhart(parent, child))

    def test_state_id_binds_failure_mode_test_evidence(self):
        seed = example_seed()
        with_evidence = replace(
            seed,
            failure_mode_test_evidence=(
                _failure_test_evidence(seed.failure_modes[0], execution_status="NOT_RUN"),
            ),
        )
        self.assertNotEqual(seed.state_id, with_evidence.state_id)

    def test_hidden_stakeholder_adds_metric_and_kill_test(self):
        child = add_hidden_stakeholder(example_seed())
        self.assertIn("third_party_harm", child.metrics)
        self.assertTrue(any("third-party harm" in test for test in child.kill_tests))

    def test_internal_scale_promotion_is_monotonic_through_s3(self):
        state = example_seed()
        for expected in (
            "S1_systematic_sweep",
            "S2_adaptive_agents",
            "S3_heterogeneous_evaluators",
        ):
            parent = state
            state = promote_scale(state)
            self.assertEqual(state.scale_stage, expected)
            self.assertEqual(state.parent_id, parent.state_id)

    def test_s4_cannot_be_claimed_without_transfer_artifacts(self):
        state = example_seed()
        for _ in range(3):
            state = promote_scale(state)
        with self.assertRaises(ScalePromotionError):
            promote_scale(state)

    def test_s4_requires_distinct_environments(self):
        state = example_seed()
        for _ in range(3):
            state = promote_scale(state)
        with self.assertRaises(ScalePromotionError):
            promote_scale(
                state,
                ScalePromotionEvidence(
                    target_stage="S4_historical_empirical_transfer",
                    artifact_refs=("artifact://transfer",),
                    environment_ids=("environment://one",),
                ),
            )

    def test_s4_with_artifacts_can_promote_but_s5_still_requires_external_evidence(self):
        state = example_seed()
        for _ in range(3):
            state = promote_scale(state)
        state = promote_scale(
            state,
            ScalePromotionEvidence(
                target_stage="S4_historical_empirical_transfer",
                artifact_refs=("artifact://transfer",),
                environment_ids=("environment://one", "environment://two"),
            ),
        )
        self.assertEqual(state.scale_stage, "S4_historical_empirical_transfer")
        self.assertTrue(state.scale_evidence_refs)
        with self.assertRaises(ScalePromotionError):
            promote_scale(state)

    def test_s5_requires_external_owner_lineage_and_review_artifact(self):
        state = example_seed()
        for _ in range(3):
            state = promote_scale(state)
        state = promote_scale(
            state,
            ScalePromotionEvidence(
                target_stage="S4_historical_empirical_transfer",
                artifact_refs=("artifact://transfer",),
                environment_ids=("environment://one", "environment://two"),
            ),
        )
        state = promote_scale(
            state,
            ScalePromotionEvidence(
                target_stage="S5_external_replication",
                artifact_refs=("artifact://external-replication",),
                external_owner="Independent Lab",
                external_reviewer_lineage_ids=("lineage://external-lab",),
                independent_review_refs=("review://external-review",),
            ),
        )
        self.assertEqual(state.scale_stage, "S5_external_replication")
        self.assertEqual(state.external_owner, "Independent Lab")

    def test_automatic_generation_schedule_never_self_promotes_to_s4_or_s5(self):
        engine = RecursiveResearchEngine(example_evaluator, min_improvement=0.0)
        survivors = engine.run([example_seed()], generations=8, promote_every=1)
        for state in survivors:
            self.assertLessEqual(
                [
                    "S0_analytic_unit_toy",
                    "S1_systematic_sweep",
                    "S2_adaptive_agents",
                    "S3_heterogeneous_evaluators",
                    "S4_historical_empirical_transfer",
                    "S5_external_replication",
                ].index(state.scale_stage),
                3,
            )

    def test_simplify_model_preserves_metrics_and_kill_tests(self):
        seed = example_seed()
        child = simplify_model(seed)
        self.assertEqual(child.metrics, seed.metrics)
        self.assertEqual(child.kill_tests, seed.kill_tests)

    def test_goodhart_detects_same_count_kill_test_replacement(self):
        parent = example_seed()
        child = replace(parent, kill_tests=("easier replacement test",), mutation="hostile")
        self.assertIn("kill tests", detect_goodhart(parent, child))

    def test_goodhart_detects_parameter_range_narrowing(self):
        parent = example_seed()
        child = replace(
            parent,
            parameter_ranges={
                "power_asymmetry": (0.2, 0.8),
                "future_uncertainty": (0.0, 1.0),
            },
            mutation="hostile",
        )
        self.assertIn("narrowed", detect_goodhart(parent, child))

    def test_evaluation_nan_is_rejected_not_clamped(self):
        e = Evaluation(
            falsifiability=float("nan"),
            robustness=0.5,
            calibration=0.5,
            failure_coverage=0.5,
            transfer=0.0,
            stakeholder_coverage=0.5,
            reproducibility=0.5,
            complexity_cost=0.5,
            compute_cost=0.5,
        )
        with self.assertRaises(EvaluationValidationError):
            score_evaluation(e)

    def test_default_mutations_do_not_silently_remove_kill_tests_or_metrics(self):
        seed = example_seed()
        engine = RecursiveResearchEngine(example_evaluator)
        for child in engine.mutate(seed):
            self.assertTrue(set(seed.kill_tests).issubset(set(child.kill_tests)))
            self.assertTrue(set(seed.metrics).issubset(set(child.metrics)))

    def test_recursive_run_records_killed_and_surviving_lineage(self):
        with tempfile.TemporaryDirectory() as tmp:
            lineage = Path(tmp) / "lineage.jsonl"
            engine = RecursiveResearchEngine(
                example_evaluator,
                beam_width=3,
                min_improvement=0.01,
                lineage_path=lineage,
            )
            survivors = engine.run([example_seed()], generations=2, promote_every=1)
            self.assertTrue(lineage.exists())
            self.assertGreater(len(engine.lineage), 0)
            self.assertLessEqual(len(survivors), 3)
            self.assertTrue(any(entry.parent_id is not None for entry in engine.lineage))


if __name__ == "__main__":
    unittest.main()
