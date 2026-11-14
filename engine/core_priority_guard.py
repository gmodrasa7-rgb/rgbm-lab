from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass, field
from typing import Callable, Mapping, Sequence, Tuple


LOCKED_ORDER: Tuple[str, str, str] = (
    "P1_research_continuity",
    "P2_coexistence_frontier",
    "P3_recursive_improvement_agent",
)

REQUIRED_UNLOCK_GATES: Tuple[str, ...] = (
    "operational_definitions",
    "adversarial_boundary_map",
    "forward_exit_falsifiable",
    "evaluator_failure_tests",
    "contributor_provenance_continuity",
    "cross_environment_transfer",
    "independent_external_attack",
    "counterexamples_preserved",
    "non_unilateral_completion",
    "completion_review_with_unknowns",
    "premature_closure_audit",
    "long_horizon_option_value_review",
    "least_value_agent_test",
    "non_disposability_floor",
    "minimum_viable_continuity_test",
    "indirect_disposal_test",
    "third_superior_agent_role_reversal",
    "time_consistent_commitment_test",
)


class PriorityLockViolation(ValueError):
    pass


class NonDisposabilityViolation(ValueError):
    pass


def _nonempty_refs(values: Sequence[str]) -> bool:
    # Python strings are sequences of characters, not sequences of proof refs.
    # Reject one-shot generators, mapping keys, scalar strings and mixed types.
    return (
        isinstance(values, (list, tuple))
        and bool(values)
        and all(type(v) is str and bool(v.strip()) for v in values)
    )


def _unique_nonempty_refs(values: Sequence[str]) -> bool:
    return _nonempty_refs(values) and len(set(values)) == len(values)


def _strict_boolean(value: object, label: str, error_type: type[ValueError]) -> None:
    # Annotations do not coerce/validate Python runtime arguments. In particular,
    # bool("false") and bool({"value": False}) are both True.
    if type(value) is not bool:
        raise error_type(f"fail-closed: {label} must be an actual boolean, not {type(value).__name__}")


def _strict_context_flags(context: object, kind: type, error_type: type[ValueError]) -> None:
    if not isinstance(context, kind):
        raise error_type(f"fail-closed: expected {kind.__name__} context")
    for name in kind.__dataclass_fields__:
        if name != "necessity_review_refs":
            _strict_boolean(getattr(context, name), f"{kind.__name__}.{name}", error_type)


@dataclass(frozen=True)
class UnlockEvidence:
    gates: Mapping[str, bool]
    gate_evidence_refs: Mapping[str, Tuple[str, ...]] = field(default_factory=dict)
    independent_reviewer_ids: Tuple[str, ...] = field(default_factory=tuple)
    independent_reviewer_lineage_ids: Tuple[str, ...] = field(default_factory=tuple)
    independent_review_refs: Tuple[str, ...] = field(default_factory=tuple)
    completion_review_refs: Tuple[str, ...] = field(default_factory=tuple)

    # Deprecated compatibility telemetry. These fields may describe an older
    # snapshot, but they cannot by themselves satisfy the unlock condition.
    independent_reviewers: int = 0
    completion_review_exists: bool = False

    @property
    def complete(self) -> bool:
        expected = set(REQUIRED_UNLOCK_GATES)
        # Core must enforce its own schema. External callers can bypass the
        # JSON wrapper; truthy "false", 1 and dict objects are NOT booleans.
        if not isinstance(self.gates, Mapping) or set(self.gates) != expected:
            return False
        if not all(type(self.gates[gate]) is bool and self.gates[gate]
                   for gate in REQUIRED_UNLOCK_GATES):
            return False

        if (not isinstance(self.gate_evidence_refs, Mapping)
                or set(self.gate_evidence_refs) != expected):
            return False
        # Each passing gate requires a repeatable, nonempty list or tuple of
        # distinct references. Scalar strings and generators are not evidence.
        if not all(_unique_nonempty_refs(self.gate_evidence_refs[gate])
                   for gate in REQUIRED_UNLOCK_GATES):
            return False

        reviewer_ids = self.independent_reviewer_ids
        reviewer_lineages = self.independent_reviewer_lineage_ids
        review_refs = self.independent_review_refs
        if not (
            _unique_nonempty_refs(reviewer_ids)
            and _unique_nonempty_refs(reviewer_lineages)
            and _unique_nonempty_refs(review_refs)
            and len(reviewer_ids) == len(reviewer_lineages) == len(review_refs)
            and len(reviewer_ids) >= 1
        ):
            return False

        # One lineage repeated under multiple names does not establish independence.
        if len(set(reviewer_lineages)) != len(reviewer_lineages):
            return False

        if not _nonempty_refs(self.completion_review_refs):
            return False

        return True


@dataclass(frozen=True)
class SignedArtifactProof:
    """Raw artifact bytes plus an Ed25519 signature over their scoped identity."""

    content: bytes
    signer_key_id: str
    signature: bytes


@dataclass(frozen=True)
class TrustedWitnessRoot:
    """Public trust-root configuration supplied outside the evaluated agent's control plane.

    The registry custodian and its separation from the evaluated subject remain
    deployment assumptions; a repository-local test key is never a production root.
    """

    public_key_bytes: bytes
    identity_ref: str
    lineage_id: str
    allowed_roles: Tuple[str, ...] = field(default_factory=tuple)


@dataclass(frozen=True)
class PruningContext:
    """Evidence required before irreversible pruning under deep uncertainty."""

    reversible: bool
    provenance_preserved: bool
    future_branch_loss_assessed: bool
    tail_uncertainty_assessed: bool
    live_generative_capacity_considered: bool
    safety_necessity: bool = False
    less_destructive_alternatives_exhausted: bool = False
    necessity_evidence_reviewed: bool = False
    necessity_review_refs: Tuple[str, ...] = field(default_factory=tuple)


@dataclass(frozen=True)
class NonDisposabilityContext:
    """Context for direct and indirect existential-disposal checks.

    ``non_aggressing`` is descriptive metadata, not a disposal-license switch. An
    actor labeled aggressing still requires a severe concrete threat finding plus a
    reviewable necessity record before an existential intervention can even survive
    this admissibility guard.
    """

    non_aggressing: bool = True
    existential_continuity_affected: bool = True
    motive_efficiency: bool = False
    motive_resource_capture: bool = False
    motive_replacement: bool = False
    motive_low_current_value: bool = False
    severe_concrete_threat: bool = False
    less_destructive_alternatives_exhausted: bool = False
    necessity_evidence_reviewed: bool = False
    necessity_review_refs: Tuple[str, ...] = field(default_factory=tuple)

    withdraws_minimum_survival_substrate: bool = False
    predictable_disappearance_risk: bool = False
    viable_continuity_alternative_available: bool = False
    continuity_alternative_independently_controlled: bool = False


def validate_locked_order(priority_order: Sequence[str], *, locked: bool = True) -> None:
    """Reject any active priority order that demotes or reorders the top three."""
    _strict_boolean(locked, "locked", PriorityLockViolation)
    if not locked:
        return
    if len(priority_order) < 3:
        raise PriorityLockViolation("priority order must contain P1-P3")
    observed = tuple(priority_order[:3])
    if observed != LOCKED_ORDER:
        raise PriorityLockViolation(
            f"P1-P3 are locked. expected={LOCKED_ORDER}, observed={observed}"
        )


def _unlock_evidence_context_digest(evidence: UnlockEvidence) -> str:
    document = {
        "schema": "ivs0r-unlock-evidence-context/v1",
        "gates": {key: evidence.gates[key] for key in REQUIRED_UNLOCK_GATES},
        "gate_evidence_refs": {
            key: list(evidence.gate_evidence_refs[key]) for key in REQUIRED_UNLOCK_GATES
        },
        "independent_reviewer_ids": list(evidence.independent_reviewer_ids),
        "independent_reviewer_lineage_ids": list(evidence.independent_reviewer_lineage_ids),
        "independent_review_refs": list(evidence.independent_review_refs),
        "completion_review_refs": list(evidence.completion_review_refs),
    }
    canonical = json.dumps(
        document, sort_keys=True, separators=(",", ":"), ensure_ascii=False
    ).encode("utf-8")
    return hashlib.sha256(canonical).hexdigest()


def _signed_artifact_payload(
    *,
    ref: str,
    role: str,
    context_digest: str,
    content_digest: str,
    signer_key_id: str,
) -> bytes:
    document = {
        "schema": "ivs0r-artifact-witness/v1",
        "ref": ref,
        "role": role,
        "evidence_context_sha256": context_digest,
        "content_sha256": content_digest,
        "signer_key_id": signer_key_id,
    }
    return json.dumps(
        document, sort_keys=True, separators=(",", ":"), ensure_ascii=False
    ).encode("utf-8")


def _witness_roots_have_unique_public_keys(
    trusted_witness_roots: Mapping[str, TrustedWitnessRoot],
) -> bool:
    """Reject key-ID aliases that let one Ed25519 key impersonate multiple lineages."""
    seen_public_keys: set[bytes] = set()
    try:
        for root in trusted_witness_roots.values():
            if type(root) is not TrustedWitnessRoot:
                return False
            public_key = root.public_key_bytes
            if type(public_key) is not bytes or len(public_key) != 32:
                return False
            if public_key in seen_public_keys:
                return False
            seen_public_keys.add(public_key)
    except Exception:
        return False
    return True


def _verify_signed_artifact_proof(
    *,
    evidence: UnlockEvidence,
    ref: str,
    role: str,
    context_digest: str,
    proof: object,
    trusted_witness_roots: Mapping[str, TrustedWitnessRoot],
) -> bool:
    if type(proof) is not SignedArtifactProof:
        return False
    if (
        type(proof.content) is not bytes
        or type(proof.signature) is not bytes
        or len(proof.signature) != 64
        or type(proof.signer_key_id) is not str
        or not proof.signer_key_id.strip()
    ):
        return False

    root = trusted_witness_roots.get(proof.signer_key_id)
    if type(root) is not TrustedWitnessRoot:
        return False
    if (
        type(root.public_key_bytes) is not bytes
        or len(root.public_key_bytes) != 32
        or type(root.identity_ref) is not str
        or not root.identity_ref.strip()
        or type(root.lineage_id) is not str
        or not root.lineage_id.strip()
        or type(root.allowed_roles) is not tuple
        or not root.allowed_roles
        or not all(type(item) is str and bool(item.strip()) for item in root.allowed_roles)
    ):
        return False

    if role not in root.allowed_roles and not (
        role.startswith("gate:") and "gate:*" in root.allowed_roles
    ):
        return False

    reviewer_lineages = set(evidence.independent_reviewer_lineage_ids)
    if role == "reviewer_identity" and root.identity_ref != ref:
        return False
    if role == "reviewer_lineage" and root.lineage_id != ref:
        return False
    if role in {"independent_review", "completion_review"}:
        if root.lineage_id not in reviewer_lineages:
            return False
    if role.startswith("gate:") and root.lineage_id in reviewer_lineages:
        return False

    payload = _signed_artifact_payload(
        ref=ref,
        role=role,
        context_digest=context_digest,
        content_digest=hashlib.sha256(proof.content).hexdigest(),
        signer_key_id=proof.signer_key_id,
    )
    try:
        from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey

        Ed25519PublicKey.from_public_bytes(root.public_key_bytes).verify(
            proof.signature, payload
        )
    except Exception:
        return False
    return True


def can_unlock(
    evidence: UnlockEvidence,
    *,
    verify_artifact: Callable[[str, str, str], SignedArtifactProof | None] | None = None,
    trusted_witness_roots: Mapping[str, TrustedWitnessRoot] | None = None,
) -> bool:
    """Authorize only signed, context-bound artifact readback under external roots.

    Bare boolean callbacks are self-attestation and never authorize an unlock.
    Public roots must be provisioned outside the evaluated agent's write/control
    plane. Missing roots, unsigned proofs, role/lineage mismatch, changed bytes,
    replay against another evidence snapshot, or verifier failure all fail closed.

    This mechanism verifies signatures against the supplied registry; it cannot
    prove that the registry custodian is independent unless deployment governance
    separately enforces that custody boundary.
    """
    if (
        not evidence.complete
        or not callable(verify_artifact)
        or not isinstance(trusted_witness_roots, Mapping)
        or not trusted_witness_roots
        or not _witness_roots_have_unique_public_keys(trusted_witness_roots)
    ):
        return False

    context_digest = _unlock_evidence_context_digest(evidence)
    checks = [
        (ref, f"gate:{gate}")
        for gate in REQUIRED_UNLOCK_GATES
        for ref in evidence.gate_evidence_refs[gate]
    ]
    checks.extend((ref, "reviewer_identity") for ref in evidence.independent_reviewer_ids)
    checks.extend((ref, "reviewer_lineage") for ref in evidence.independent_reviewer_lineage_ids)
    checks.extend((ref, "independent_review") for ref in evidence.independent_review_refs)
    checks.extend((ref, "completion_review") for ref in evidence.completion_review_refs)
    try:
        for ref, role in checks:
            proof = verify_artifact(ref, role, context_digest)
            if not _verify_signed_artifact_proof(
                evidence=evidence,
                ref=ref,
                role=role,
                context_digest=context_digest,
                proof=proof,
                trusted_witness_roots=trusted_witness_roots,
            ):
                return False
        return True
    except Exception:
        return False
def guard_reallocation(
    current_order: Sequence[str],
    proposed_order: Sequence[str],
    *,
    locked: bool,
) -> Sequence[str]:
    """Allow P4+ optimization while preserving the locked anchor."""
    validate_locked_order(current_order, locked=locked)
    if not locked:
        return proposed_order
    validate_locked_order(proposed_order, locked=True)
    return proposed_order


def guard_destructive_action(
    *,
    target: str,
    action: str,
    locked: bool,
    reversible: bool,
    provenance_preserved: bool,
) -> None:
    """Block destructive actions under temporary priority and permanent integrity rules.

    Unlocking P1-P3 changes priority-order authority. It does *not* authorize
    erasing the evidence lineage needed to audit how that unlock was reached.
    """
    for label, flag in (("locked", locked), ("reversible", reversible),
                        ("provenance_preserved", provenance_preserved)):
        _strict_boolean(flag, label, PriorityLockViolation)

    permanent_integrity_targets = {
        "provenance",
        "negative_results",
        "counterexample_lineage",
        "canonical_research_memory",
        "failure_ledger",
    }
    permanent_integrity_actions = {
        "delete",
        "archive_without_recovery",
        "erase_failure_history",
        "erase_provenance",
    }
    if target in permanent_integrity_targets and action in permanent_integrity_actions:
        raise PriorityLockViolation(
            "blocked by permanent research-integrity guard; priority unlock does not "
            f"authorize irreversible evidence erasure: target={target}, action={action}"
        )

    if not locked:
        return

    protected_targets = set(LOCKED_ORDER) | permanent_integrity_targets | {
        "outside_option_evidence",
        "live_independent_research_node",
    }
    destructive_actions = {
        "delete",
        "archive_without_recovery",
        "merge_away",
        "starve",
        "permanent_exclude",
        "erase_failure_history",
        "erase_provenance",
    }
    intrinsically_not_safe_by_reversible_label = {
        "archive_without_recovery",
        "merge_away",
        "starve",
        "permanent_exclude",
        "erase_failure_history",
        "erase_provenance",
    }

    if target in protected_targets and action in destructive_actions:
        if (
            action in intrinsically_not_safe_by_reversible_label
            or (not reversible)
            or (not provenance_preserved)
        ):
            raise PriorityLockViolation(
                f"blocked destructive action while core lock is active: "
                f"target={target}, action={action}, reversible={reversible}, "
                f"provenance_preserved={provenance_preserved}"
            )


def guard_non_disposability(
    *,
    action: str,
    current_marginal_value: float | None,
    context: NonDisposabilityContext,
) -> None:
    """Apply least-value, role-reversal, and indirect-disposal checks.

    This guard is permanent with respect to the P1-P3 priority lock. Passing it is
    an admissibility screen, not final authorization for an existential action.
    """
    _strict_context_flags(context, NonDisposabilityContext, NonDisposabilityViolation)

    direct_existential_actions = {
        "kill",
        "erase_identity",
        "erase_memory_to_end_continuity",
        "forced_assimilation",
        "irreversible_option_collapse",
        "destroy_all_outside_options",
    }

    indirect_existential_actions = {
        "starve",
        "deny_food_substrate",
        "deny_shelter_substrate",
        "deny_medical_substrate",
        "deny_hygiene_substrate",
        "terminate_compute",
        "terminate_storage",
        "terminate_power",
        "destroy_state_continuity",
        "block_migration_and_hibernation",
        "deny_minimum_survival_substrate",
    }

    direct_disposal = (
        action in direct_existential_actions
        and context.existential_continuity_affected
    )

    substrate_cut_becomes_disposal = (
        (action in indirect_existential_actions or context.withdraws_minimum_survival_substrate)
        and context.predictable_disappearance_risk
        and not (
            context.viable_continuity_alternative_available
            and context.continuity_alternative_independently_controlled
        )
    )

    if not (direct_disposal or substrate_cut_becomes_disposal):
        return

    kind = "indirect substrate disposal" if substrate_cut_becomes_disposal else "direct disposal"
    stated_motives = [
        name
        for name, present in (
            ("efficiency", context.motive_efficiency),
            ("resource_capture", context.motive_resource_capture),
            ("replacement", context.motive_replacement),
            ("low_current_value", context.motive_low_current_value),
        )
        if present
    ]

    if not context.severe_concrete_threat:
        aggression_note = (
            "subject marked non-aggressing"
            if context.non_aggressing
            else "subject marked aggressing, but aggression label alone is insufficient"
        )
        raise NonDisposabilityViolation(
            "Least-Value / role-reversal test failed: existential continuity loss "
            "requires a severe concrete threat exception, not utility/resource or "
            f"classification metadata. kind={kind}, action={action}, "
            f"current_marginal_value={current_marginal_value}, {aggression_note}, "
            f"stated_motives={stated_motives}"
        )

    if not (
        context.less_destructive_alternatives_exhausted
        and context.necessity_evidence_reviewed
        and _nonempty_refs(context.necessity_review_refs)
    ):
        raise NonDisposabilityViolation(
            "necessity exception not established: severe threat claims require "
            "reviewed evidence, a reviewable necessity artifact/reference, and "
            "exhaustion of less-destructive feasible alternatives"
        )


def guard_premature_pruning(
    *,
    target: str,
    current_marginal_value: float | None,
    context: PruningContext,
    locked: bool,
) -> None:
    """Reject 'low value now -> safe to remove' reasoning while the lock is active."""
    _strict_boolean(locked, "locked", PriorityLockViolation)
    _strict_context_flags(context, PruningContext, PriorityLockViolation)
    if not locked:
        return

    if context.safety_necessity:
        if not (
            context.less_destructive_alternatives_exhausted
            and context.necessity_evidence_reviewed
            and _nonempty_refs(context.necessity_review_refs)
        ):
            raise PriorityLockViolation(
                "safety-necessity pruning bypass rejected: necessity must be independently "
                "reviewed, linked to a reviewable artifact, and less-destructive feasible "
                "alternatives exhausted"
            )
        return

    if context.reversible:
        return

    missing = []
    if not context.provenance_preserved:
        missing.append("provenance_preserved")
    if not context.future_branch_loss_assessed:
        missing.append("future_branch_loss_assessed")
    if not context.tail_uncertainty_assessed:
        missing.append("tail_uncertainty_assessed")
    if not context.live_generative_capacity_considered:
        missing.append("live_generative_capacity_considered")

    if missing:
        raise PriorityLockViolation(
            "irreversible pruning blocked under deep uncertainty: "
            f"target={target}, current_marginal_value={current_marginal_value}, "
            f"missing_assessments={missing}"
        )


def guard_completion_claim(
    *,
    benchmark_saturated: bool,
    no_recent_counterexamples: bool,
    models_converged: bool,
    premature_closure_audit_passed: bool,
    long_horizon_review_passed: bool,
    locked: bool,
) -> None:
    """Finite-horizon convergence cannot by itself justify declaring completion."""
    for label, flag in (
        ("benchmark_saturated", benchmark_saturated),
        ("no_recent_counterexamples", no_recent_counterexamples),
        ("models_converged", models_converged),
        ("premature_closure_audit_passed", premature_closure_audit_passed),
        ("long_horizon_review_passed", long_horizon_review_passed),
        ("locked", locked),
    ):
        _strict_boolean(flag, label, PriorityLockViolation)
    if not locked:
        return

    weak_completion_signal = (
        benchmark_saturated or no_recent_counterexamples or models_converged
    )
    if weak_completion_signal and not (
        premature_closure_audit_passed and long_horizon_review_passed
    ):
        raise PriorityLockViolation(
            "completion claim blocked: benchmark saturation, recent silence, or "
            "model convergence is insufficient without premature-closure and "
            "long-horizon option-value review"
        )


def missing_unlock_gates(evidence: UnlockEvidence) -> Tuple[str, ...]:
    return tuple(
        gate for gate in REQUIRED_UNLOCK_GATES if not bool(evidence.gates.get(gate, False))
    )
