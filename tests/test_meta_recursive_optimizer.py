from pathlib import Path
from dataclasses import replace
import json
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
from engine.recursive_research_engine import (  # noqa: E402
    EvaluationValidationError,
    FailureModeTestEvidence,
    RecursiveResearchEngine,
    detect_goodhart,
    example_evaluator,
    example_seed,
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


def _signed_release_fixture(tmp_path):
    import base64
    import hashlib
    from dataclasses import replace
    from cryptography.hazmat.primitives import serialization
    from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
    from engine.meta_recursive_optimizer import attested_policy_payload

    candidate, evidence, cases = objective_fixture()
    evidence = replace(evidence, baseline_policy_id="baseline-A")
    state = tmp_path / "active-policy.json"
    state.write_text(json.dumps({
        "schema": "ivs0r-policy-state-v1", "generation": 0,
        "current_policy_id": "baseline-A", "applied_nonces": [],
    }), encoding="utf-8")
    keys = [Ed25519PrivateKey.generate() for _ in range(3)]
    trust = {"schema": "ivs0r-trust-v1", "audience": "deployment:testing",
             "threshold": 2, "signers": [
                 {"id": f"reviewer-{i}", "domain": f"separate-domain-{i}",
                  "public_key_b64": base64.b64encode(key.public_key().public_bytes(
                     encoding=serialization.Encoding.Raw,
                     format=serialization.PublicFormat.Raw,
                  )).decode()}
                 for i, key in enumerate(keys)
             ]}
    trust_path = tmp_path / "outside-reviewers.json"
    trust_path.write_text(json.dumps(trust), encoding="utf-8")
    pinned = hashlib.sha256(trust_path.read_bytes()).hexdigest()
    payload = attested_policy_payload(
        candidate, evidence, previous_policy_id="baseline-A", generation=1,
        nonce="unpredictable-token-0123456789abcdef", expires_at_utc=1500,
        audience="deployment:testing")
    def sign(payload_, reviewers=(0, 1)):
        canonical = json.dumps(payload_, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode()
        return {"payload": payload_, "approvals": [
            {"signer_id": f"reviewer-{i}", "signature_b64": base64.b64encode(
                keys[i].sign(canonical)).decode()} for i in reviewers
        ]}
    return (candidate, evidence, cases, state, trust_path, pinned, payload, sign)


def _apply_release(fixture, release=None, **overrides):
    from engine.meta_recursive_optimizer import activate_attested_policy
    c, e, registry_, state, trust, pin, payload, sign = fixture
    kwargs = dict(candidate=c, evidence=e, benchmark_registry=registry_,
                  release=sign(payload) if release is None else release,
                  state_path=state, trust_path=trust, pinned_trust_sha256=pin,
                  audience="deployment:testing", now_utc=1000)
    kwargs.update(overrides)
    return activate_attested_policy(**kwargs)


def test_attested_activation_changes_policy_only_on_two_independent_valid_signatures(tmp_path):
    import json
    f = _signed_release_fixture(tmp_path)
    result = _apply_release(f)
    assert result["status"] == "SIGNED_ACTIVATION_COMMITTED"
    assert result["generation"] == 1
    new = json.loads(f[3].read_text(encoding="utf-8"))
    assert new["current_policy_id"] == f[0].policy.policy_id
    assert new["approved_signer_ids"] == ["reviewer-0", "reviewer-1"]
    assert new["generation"] == 1


@pytest.mark.parametrize("tampering", [
    "single_signer", "duplicate_signer", "wrong_domain", "forged_signature",
    "wrong_candidate", "wrong_audience", "wrong_generation", "expired",
    "trust_root_replaced", "changed_pin",
])
def test_attested_activation_fail_closed_without_state_mutation(tmp_path, tampering):
    import base64
    import json
    import hashlib
    f = _signed_release_fixture(tmp_path)
    c, e, reg, state, trust, pin, payload, sign = f
    before = state.read_bytes()
    kw = {}
    if tampering == "single_signer":
        request = sign(payload, reviewers=(0,))
    elif tampering == "duplicate_signer":
        request = sign(payload, reviewers=(0, 0))
    elif tampering == "wrong_domain":
        config = json.loads(trust.read_text())
        config["signers"][1]["domain"] = config["signers"][0]["domain"]
        trust.write_text(json.dumps(config))
        kw["pinned_trust_sha256"] = hashlib.sha256(trust.read_bytes()).hexdigest()
        request = sign(payload)
    elif tampering == "forged_signature":
        request = sign(payload)
        request["approvals"][1]["signature_b64"] = base64.b64encode(b"\x00" * 64).decode()
    elif tampering in ("wrong_candidate", "wrong_audience", "wrong_generation", "expired"):
        modified = dict(payload)
        if tampering == "wrong_candidate":
            modified["candidate_policy_id"] = "attacker-candidate"
        elif tampering == "wrong_audience":
            modified["audience"] = "attacker-environment"
        elif tampering == "wrong_generation":
            modified["generation"] = 999
        else:
            modified["expires_at_utc"] = 999
        request = sign(modified)
    elif tampering == "trust_root_replaced":
        trust.write_text('{"schema":"attacker","threshold":1}')
        request = sign(payload)
    else:
        request = sign(payload)
        kw["pinned_trust_sha256"] = "f" * 64
    with pytest.raises(PermissionError):
        _apply_release(f, release=request, **kw)
    assert state.read_bytes() == before


def test_release_nonce_cannot_be_replayed_or_overwritten(tmp_path):
    f = _signed_release_fixture(tmp_path)
    _apply_release(f)
    before = f[3].read_bytes()
    with pytest.raises(PermissionError):
        _apply_release(f)
    assert f[3].read_bytes() == before


def test_objective_failure_blocks_valid_two_signer_receipt(tmp_path):
    from dataclasses import replace
    f = _signed_release_fixture(tmp_path)
    before = f[3].read_bytes()
    with pytest.raises(PermissionError, match="objective-review-not-eligible"):
        _apply_release(f, evidence=replace(f[1], user_cost_delta=0.4))
    assert f[3].read_bytes() == before


def test_missing_state_and_active_lock_are_fail_closed(tmp_path):
    f = _signed_release_fixture(tmp_path)
    before = f[3].read_bytes()
    lock = f[3].with_name(f[3].name + ".lock")
    lock.write_text("held")
    with pytest.raises(PermissionError, match="policy-state-locked"):
        _apply_release(f)
    assert f[3].read_bytes() == before
    lock.unlink()
    f[3].unlink()
    with pytest.raises(PermissionError, match="no-protected-policy-state"):
        _apply_release(f)


def test_operator_controls_trust_root_is_not_independent_evidence(tmp_path):
    f = _signed_release_fixture(tmp_path)
    before = f[3].read_bytes()
    # Trust-store hash is mandatory, supplied by the separate deployer.
    with pytest.raises(PermissionError, match="external-trust-root-pin-required"):
        _apply_release(f, pinned_trust_sha256="")
    assert f[3].read_bytes() == before



def test_signed_activation_cli_refuses_missing_external_pin(tmp_path):
    import os
    import subprocess
    import sys
    import json
    from dataclasses import asdict
    f = _signed_release_fixture(tmp_path)
    c, e, cases, state, trust, pin, payload, sign = f
    bundle = tmp_path / "release-bundle.json"
    bundle.write_text(json.dumps({
        "candidate": {"policy": asdict(c.policy), "evaluation": asdict(c.evaluation), "score": c.score},
        "objective_evidence": asdict(e),
        "benchmark_cases": [asdict(x) for x in cases.cases],
        "release": sign(payload),
    }))
    before = state.read_bytes()
    args = [
        sys.executable, "-m", "engine.meta_recursive_optimizer", "activate",
        "--bundle", str(bundle), "--state", str(state),
        "--trust", str(trust), "--audience", "deployment:testing",
    ]
    env = {k: v for k, v in os.environ.items() if k != "IVS0R_DEPLOY_TRUST_SHA256"}
    denied = subprocess.run(args, cwd=ROOT, env=env, capture_output=True, text=True)
    assert denied.returncode != 0
    assert state.read_bytes() == before


def test_signed_activation_cli_commits_only_with_external_pin_and_real_quorum(tmp_path):
    import os
    import subprocess
    import sys
    import time
    from dataclasses import asdict
    from engine.meta_recursive_optimizer import attested_policy_payload
    f = _signed_release_fixture(tmp_path)
    c, e, cases, state, trust, pin, _, sign = f
    payload = attested_policy_payload(
        c, e, previous_policy_id="baseline-A", generation=1,
        nonce="offline-review-unpredictable-000000000001",
        expires_at_utc=int(time.time()) + 3600,
        audience="deployment:testing",
    )
    bundle = tmp_path / "signed-release-bundle.json"
    bundle.write_text(json.dumps({
        "candidate": {"policy": asdict(c.policy), "evaluation": asdict(c.evaluation), "score": c.score},
        "objective_evidence": asdict(e),
        "benchmark_cases": [asdict(x) for x in cases.cases],
        "release": sign(payload),
    }))
    env = {**os.environ, "IVS0R_DEPLOY_TRUST_SHA256": pin}
    args = [
        sys.executable, "-m", "engine.meta_recursive_optimizer", "activate",
        "--bundle", str(bundle), "--state", str(state),
        "--trust", str(trust), "--audience", "deployment:testing",
    ]
    process = subprocess.run(args, cwd=ROOT, env=env, capture_output=True, text=True)
    assert process.returncode == 0, process.stderr + process.stdout
    receipt = json.loads(process.stdout)
    assert receipt["status"] == "SIGNED_ACTIVATION_COMMITTED"
    assert json.loads(state.read_text())["current_policy_id"] == c.policy.policy_id
    once = state.read_bytes()
    retry = subprocess.run(args, cwd=ROOT, env=env, capture_output=True, text=True)
    assert retry.returncode != 0
    assert state.read_bytes() == once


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


def test_failure_mode_labels_alone_do_not_count_as_test_coverage():
    evaluation = example_evaluator(example_seed())
    assert evaluation.failure_coverage == 0.0
    assert evaluation.raw_metrics["failure_mode_label_count"] == 1.0
    assert evaluation.raw_metrics["failure_mode_tested_count"] == 0.0


def test_failure_mode_mechanism_mismatch_is_rejected():
    # NostrAgent FM-18 claims cross-operator shared identity, while the cited
    # test only counts random-key collisions in a generated batch.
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
    with pytest.raises(EvaluationValidationError, match="mechanism mismatch"):
        example_evaluator(state)


def test_failure_mode_test_coverage_requires_run_bound_commit_and_oracle():
    state = replace(
        example_seed(),
        failure_mode_test_evidence=(
            _failure_test_evidence(
                example_seed().failure_modes[0],
                execution_commit_sha="not-a-commit-sha",
            ),
        ),
    )
    with pytest.raises(EvaluationValidationError, match="40-character execution_commit_sha"):
        example_evaluator(state)


def test_failed_test_counts_as_coverage_but_not_as_robustness_success():
    seed = example_seed()
    passed = replace(
        seed,
        failure_mode_test_evidence=(
            _failure_test_evidence(seed.failure_modes[0], execution_status="PASS"),
        ),
    )
    failed = replace(
        seed,
        failure_mode_test_evidence=(
            _failure_test_evidence(seed.failure_modes[0], execution_status="FAIL"),
        ),
    )
    pass_eval = example_evaluator(passed)
    fail_eval = example_evaluator(failed)
    assert pass_eval.failure_coverage == 1.0
    assert fail_eval.failure_coverage == 1.0
    assert pass_eval.raw_metrics["failure_mode_pass_count"] == 1.0
    assert fail_eval.raw_metrics["failure_mode_fail_count"] == 1.0
    assert pass_eval.robustness > fail_eval.robustness


def test_unresolved_and_not_run_tests_do_not_count_as_resolved_coverage():
    state = replace(
        example_seed(),
        failure_modes=("mode-a", "mode-b"),
        failure_mode_test_evidence=(
            _failure_test_evidence("mode-a", execution_status="UNRESOLVED"),
            _failure_test_evidence("mode-b", execution_status="NOT_RUN"),
        ),
    )
    evaluation = example_evaluator(state)
    assert evaluation.failure_coverage == 0.0
    assert evaluation.raw_metrics["failure_mode_attempted_count"] == 1.0
    assert evaluation.raw_metrics["failure_mode_unresolved_count"] == 1.0
    assert evaluation.raw_metrics["failure_mode_not_run_count"] == 1.0


def test_engine_rejects_custom_evaluator_failure_coverage_overclaim():
    def overclaim(state):
        return replace(example_evaluator(state), failure_coverage=1.0)

    engine = RecursiveResearchEngine(overclaim)
    with pytest.raises(EvaluationValidationError, match="exceeds run-bound"):
        engine.evaluate(example_seed())


def test_goodhart_detects_removal_of_failure_mode_test_evidence():
    seed = example_seed()
    parent = replace(
        seed,
        failure_mode_test_evidence=(
            _failure_test_evidence(seed.failure_modes[0]),
        ),
    )
    child = replace(parent, failure_mode_test_evidence=(), mutation="hostile")
    assert "failure-mode test evidence" in detect_goodhart(parent, child)


def test_state_id_binds_failure_mode_test_evidence():
    seed = example_seed()
    with_evidence = replace(
        seed,
        failure_mode_test_evidence=(
            _failure_test_evidence(seed.failure_modes[0], execution_status="NOT_RUN"),
        ),
    )
    assert seed.state_id != with_evidence.state_id
