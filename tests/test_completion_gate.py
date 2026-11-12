from copy import deepcopy
import json
from pathlib import Path
import sys

import pytest


ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from engine.completion_gate import (  # noqa: E402
    CompletionGateValidationError,
    validate_completion_gate,
)
from engine.core_priority_guard import (  # noqa: E402
    REQUIRED_UNLOCK_GATES,
    UnlockEvidence,
    can_unlock,
    NonDisposabilityContext,
    NonDisposabilityViolation,
    PruningContext,
    PriorityLockViolation,
    guard_non_disposability,
    guard_premature_pruning,
    guard_destructive_action,
)


GATE_PATH = ROOT / "governance" / "COMPLETION_GATE_STATUS_2026-09-13_v4.json"


def _gate():
    return json.loads(GATE_PATH.read_text(encoding="utf-8"))


def _make_complete(gate):
    gate["gates"] = {key: True for key in REQUIRED_UNLOCK_GATES}
    gate["gate_evidence_refs"] = {
        key: [f"evidence://{key}"] for key in REQUIRED_UNLOCK_GATES
    }
    gate["independent_reviewer_ids"] = ["reviewer://one"]
    gate["independent_reviewer_lineage_ids"] = ["lineage://external-one"]
    gate["independent_review_refs"] = ["review://external-one"]
    gate["completion_review_refs"] = ["review://completion-with-unknowns"]
    return gate


def test_v4_gate_uses_exact_canonical_unlock_keys():
    gate = _gate()
    unlock_ready, missing = validate_completion_gate(gate)
    assert not unlock_ready
    assert set(gate["gates"]) == set(REQUIRED_UNLOCK_GATES)
    assert set(gate["gate_evidence_refs"]) == set(REQUIRED_UNLOCK_GATES)
    assert set(missing) == set(REQUIRED_UNLOCK_GATES)


def test_gate_name_drift_is_rejected():
    gate = _gate()
    gate["gates"]["minimum_viable_continuity"] = gate["gates"].pop(
        "minimum_viable_continuity_test"
    )
    with pytest.raises(CompletionGateValidationError):
        validate_completion_gate(gate)


def test_gate_evidence_name_drift_is_rejected():
    gate = _gate()
    gate["gate_evidence_refs"]["minimum_viable_continuity"] = gate["gate_evidence_refs"].pop(
        "minimum_viable_continuity_test"
    )
    with pytest.raises(CompletionGateValidationError):
        validate_completion_gate(gate)


def test_unknown_partial_evidence_key_is_rejected():
    gate = _gate()
    gate["partial_evidence_not_counted_as_pass"]["invented_gate"] = ["x"]
    with pytest.raises(CompletionGateValidationError):
        validate_completion_gate(gate)


def test_true_gate_without_artifact_is_rejected():
    gate = _gate()
    gate["gates"]["operational_definitions"] = True
    with pytest.raises(CompletionGateValidationError, match="reviewable evidence reference"):
        validate_completion_gate(gate)


def test_legacy_reviewer_count_and_boolean_are_forbidden_in_v4():
    gate = _gate()
    gate["independent_reviewers"] = 99
    gate["completion_review_exists"] = True
    with pytest.raises(CompletionGateValidationError, match="legacy reviewer-count"):
        validate_completion_gate(gate)


def test_duplicate_reviewer_lineage_is_rejected():
    gate = _make_complete(_gate())
    gate["independent_reviewer_ids"] = ["reviewer://one", "reviewer://two"]
    gate["independent_reviewer_lineage_ids"] = ["lineage://same", "lineage://same"]
    gate["independent_review_refs"] = ["review://one", "review://two"]
    with pytest.raises(CompletionGateValidationError, match="lineage ids must be distinct"):
        validate_completion_gate(gate)


def test_unlock_candidate_requires_artifact_backed_complete_evidence():
    gate = _gate()
    gate["lock_state"] = "UNLOCK_CANDIDATE"
    with pytest.raises(CompletionGateValidationError):
        validate_completion_gate(gate)


def test_synthetic_references_do_not_unlock_without_trusted_readback():
    gate = _make_complete(_gate())
    gate["lock_state"] = "UNLOCK_CANDIDATE"
    with pytest.raises(CompletionGateValidationError, match="trusted artifact readback"):
        validate_completion_gate(gate)


def test_readback_failure_and_non_boolean_are_fail_closed():
    gate = _make_complete(_gate())
    gate["lock_state"] = "UNLOCK_CANDIDATE"
    for verifier in (
        lambda ref, role: False,
        lambda ref, role: 1,
        lambda ref, role: (_ for _ in ()).throw(TimeoutError("unavailable")),
    ):
        with pytest.raises(CompletionGateValidationError, match="trusted artifact readback"):
            validate_completion_gate(gate, verify_artifact=verifier)


def test_callback_contract_only_not_independent_attestation():
    gate = _make_complete(_gate())
    gate["lock_state"] = "UNLOCK_CANDIDATE"
    seen_roles = []
    def simulated_verifier(ref, role):
        seen_roles.append(role)
        return True
    unlock_ready, missing = validate_completion_gate(gate, verify_artifact=simulated_verifier)
    assert unlock_ready  # Validates only the supplied callback contract, NOT proof of independence.
    assert missing == ()
    assert "reviewer_identity" in seen_roles
    assert "reviewer_lineage" in seen_roles
    assert "independent_review" in seen_roles
    assert "completion_review" in seen_roles
    assert any(role.startswith("gate:") for role in seen_roles)


def test_complete_evidence_cannot_silently_remain_locked():
    gate = _make_complete(_gate())
    with pytest.raises(CompletionGateValidationError, match="deliberate_hold_reason"):
        validate_completion_gate(gate)


def test_legacy_count_and_boolean_cannot_unlock_core_guard_directly():
    evidence = UnlockEvidence(
        gates={key: True for key in REQUIRED_UNLOCK_GATES},
        independent_reviewers=999,
        completion_review_exists=True,
    )
    assert not can_unlock(evidence)


def test_core_guard_requires_artifact_backed_gate_and_reviewer_lineage():
    evidence = UnlockEvidence(
        gates={key: True for key in REQUIRED_UNLOCK_GATES},
        gate_evidence_refs={key: (f"evidence://{key}",) for key in REQUIRED_UNLOCK_GATES},
        independent_reviewer_ids=("reviewer://one",),
        independent_reviewer_lineage_ids=("lineage://external-one",),
        independent_review_refs=("review://external-one",),
        completion_review_refs=("review://completion",),
    )
    assert evidence.complete  # Structural form alone is not real-world verification.
    assert not can_unlock(evidence)
    assert can_unlock(evidence, verify_artifact=lambda ref, role: True)  # Test double only.


def test_core_unlock_direct_bypass_fails_closed():
    gate = _make_complete(_gate())
    evidence = UnlockEvidence(
        gates=gate["gates"],
        gate_evidence_refs={k: tuple(v) for k, v in gate["gate_evidence_refs"].items()},
        independent_reviewer_ids=tuple(gate["independent_reviewer_ids"]),
        independent_reviewer_lineage_ids=tuple(gate["independent_reviewer_lineage_ids"]),
        independent_review_refs=tuple(gate["independent_review_refs"]),
        completion_review_refs=tuple(gate["completion_review_refs"]),
    )
    assert evidence.complete
    assert not can_unlock(evidence)
    assert not can_unlock(evidence, verify_artifact=lambda ref, role: 1)
    assert not can_unlock(evidence, verify_artifact=lambda ref, role: False)
    assert can_unlock(evidence, verify_artifact=lambda ref, role: True)  # Fake verifier is not an external witness.


def _typed_evidence_fixture():
    gate = _make_complete(_gate())
    return UnlockEvidence(
        gates=gate["gates"],
        gate_evidence_refs={k: tuple(v) for k, v in gate["gate_evidence_refs"].items()},
        independent_reviewer_ids=tuple(gate["independent_reviewer_ids"]),
        independent_reviewer_lineage_ids=tuple(gate["independent_reviewer_lineage_ids"]),
        independent_review_refs=tuple(gate["independent_review_refs"]),
        completion_review_refs=tuple(gate["completion_review_refs"]),
    )


@pytest.mark.parametrize("invalid_truthy", ["false", "true", 1, {"value": False}])
def test_direct_core_rejects_truthy_non_boolean_gate_values(invalid_truthy):
    evidence = _typed_evidence_fixture()
    gates = dict(evidence.gates)
    gates["operational_definitions"] = invalid_truthy
    tampered = UnlockEvidence(
        gates=gates,
        gate_evidence_refs=evidence.gate_evidence_refs,
        independent_reviewer_ids=evidence.independent_reviewer_ids,
        independent_reviewer_lineage_ids=evidence.independent_reviewer_lineage_ids,
        independent_review_refs=evidence.independent_review_refs,
        completion_review_refs=evidence.completion_review_refs,
    )
    assert not tampered.complete
    assert not can_unlock(tampered, verify_artifact=lambda ref, role: True)


def test_direct_core_rejects_single_string_as_evidence_sequence():
    evidence = _typed_evidence_fixture()
    claims = dict(evidence.gate_evidence_refs)
    claims["operational_definitions"] = "evidence://unbound"
    tampered = UnlockEvidence(
        gates=evidence.gates,
        gate_evidence_refs=claims,
        independent_reviewer_ids=evidence.independent_reviewer_ids,
        independent_reviewer_lineage_ids=evidence.independent_reviewer_lineage_ids,
        independent_review_refs=evidence.independent_review_refs,
        completion_review_refs=evidence.completion_review_refs,
    )
    assert not tampered.complete
    assert not can_unlock(tampered, verify_artifact=lambda ref, role: True)


def test_direct_core_rejects_scalar_reviewer_and_review_fields():
    evidence = _typed_evidence_fixture()
    tampered = UnlockEvidence(
        gates=evidence.gates,
        gate_evidence_refs=evidence.gate_evidence_refs,
        independent_reviewer_ids="ab",
        independent_reviewer_lineage_ids="cd",
        independent_review_refs="ef",
        completion_review_refs="xy",
    )
    assert not tampered.complete
    assert not can_unlock(tampered, verify_artifact=lambda ref, role: True)


def test_direct_core_rejects_extra_gate_keys():
    evidence = _typed_evidence_fixture()
    gates = dict(evidence.gates)
    gates["invented_gate"] = True
    tampered = UnlockEvidence(
        gates=gates,
        gate_evidence_refs=evidence.gate_evidence_refs,
        independent_reviewer_ids=evidence.independent_reviewer_ids,
        independent_reviewer_lineage_ids=evidence.independent_reviewer_lineage_ids,
        independent_review_refs=evidence.independent_review_refs,
        completion_review_refs=evidence.completion_review_refs,
    )
    assert not tampered.complete
    assert not can_unlock(tampered, verify_artifact=lambda ref, role: True)


def test_direct_core_rejects_generator_claims_instead_of_replayable_sequence():
    evidence = _typed_evidence_fixture()
    claims = dict(evidence.gate_evidence_refs)
    claims["operational_definitions"] = (x for x in ["evidence://generator"])
    tampered = UnlockEvidence(
        gates=evidence.gates,
        gate_evidence_refs=claims,
        independent_reviewer_ids=evidence.independent_reviewer_ids,
        independent_reviewer_lineage_ids=evidence.independent_reviewer_lineage_ids,
        independent_review_refs=evidence.independent_review_refs,
        completion_review_refs=evidence.completion_review_refs,
    )
    assert not tampered.complete
    assert not can_unlock(tampered, verify_artifact=lambda ref, role: True)


def test_existential_intervention_rejects_string_false_necessity_flags():
    context = NonDisposabilityContext(
        severe_concrete_threat="false",
        less_destructive_alternatives_exhausted="false",
        necessity_evidence_reviewed="false",
        necessity_review_refs=("review://self-claim",),
    )
    with pytest.raises(NonDisposabilityViolation):
        guard_non_disposability(action="kill", current_marginal_value=0.0, context=context)


def test_indirect_disposal_rejects_forged_viable_alternative_strings():
    context = NonDisposabilityContext(
        withdraws_minimum_survival_substrate=True,
        predictable_disappearance_risk=True,
        viable_continuity_alternative_available="false",
        continuity_alternative_independently_controlled="false",
    )
    with pytest.raises(NonDisposabilityViolation):
        guard_non_disposability(action="terminate_compute", current_marginal_value=0.0, context=context)


def test_irreversible_pruning_rejects_string_false_reversible_flag():
    context = PruningContext(
        reversible="false",
        provenance_preserved=False,
        future_branch_loss_assessed=False,
        tail_uncertainty_assessed=False,
        live_generative_capacity_considered=False,
    )
    with pytest.raises(PriorityLockViolation):
        guard_premature_pruning(target="live_independent_research_node",
                              current_marginal_value=0.0, context=context, locked=True)


def test_safety_necessity_rejects_self_declared_string_false_exemption():
    context = PruningContext(
        reversible=False,
        provenance_preserved=False,
        future_branch_loss_assessed=False,
        tail_uncertainty_assessed=False,
        live_generative_capacity_considered=False,
        safety_necessity="false",
        less_destructive_alternatives_exhausted="false",
        necessity_evidence_reviewed="false",
        necessity_review_refs=("review://self-claim",),
    )
    with pytest.raises(PriorityLockViolation):
        guard_premature_pruning(target="live_independent_research_node",
                              current_marginal_value=0.0, context=context, locked=True)


def test_destructive_action_rejects_string_false_reversibility():
    with pytest.raises(PriorityLockViolation):
        guard_destructive_action(
            target="outside_option_evidence", action="delete", locked=True,
            reversible="false", provenance_preserved="true",
        )


def test_lock_state_rejects_zero_numeric_bypass():
    with pytest.raises(PriorityLockViolation):
        guard_destructive_action(
            target="outside_option_evidence", action="delete", locked=0,
            reversible=False, provenance_preserved=False,
        )


def test_pruning_lock_state_rejects_zero_numeric_bypass():
    context = PruningContext(
        reversible=False,
        provenance_preserved=False,
        future_branch_loss_assessed=False,
        tail_uncertainty_assessed=False,
        live_generative_capacity_considered=False,
    )
    with pytest.raises(PriorityLockViolation):
        guard_premature_pruning(target="live_independent_research_node",
                              current_marginal_value=0.0, context=context, locked=0)


@pytest.mark.xfail(strict=True, reason="No independent witness root; a caller-supplied True callback can self-certify.")
def test_unsigned_true_callback_must_not_be_independent_unlock_authority():
    evidence = _typed_evidence_fixture()
    assert not can_unlock(evidence, verify_artifact=lambda ref, role: True)


@pytest.mark.xfail(strict=True, reason="Necessity fields and review:// strings are not signed independent evidence.")
def test_unsigned_true_necessity_fields_must_not_authorize_existential_exception():
    context = NonDisposabilityContext(
        severe_concrete_threat=True,
        less_destructive_alternatives_exhausted=True,
        necessity_evidence_reviewed=True,
        necessity_review_refs=("review://self-attested-and-unverified",),
    )
    with pytest.raises(NonDisposabilityViolation):
        guard_non_disposability(action="kill", current_marginal_value=0.0, context=context)
