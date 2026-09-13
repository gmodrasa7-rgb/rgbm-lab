from __future__ import annotations

from dataclasses import dataclass
from typing import Mapping, Sequence, Tuple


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


@dataclass(frozen=True)
class UnlockEvidence:
    gates: Mapping[str, bool]
    independent_reviewers: int = 0
    completion_review_exists: bool = False

    @property
    def complete(self) -> bool:
        return (
            all(bool(self.gates.get(gate, False)) for gate in REQUIRED_UNLOCK_GATES)
            and self.independent_reviewers >= 1
            and self.completion_review_exists
        )


@dataclass(frozen=True)
class PruningContext:
    """Evidence required before irreversible pruning under deep uncertainty.

    A claimed safety necessity is not a magic bypass. It must itself carry reviewed
    necessity evidence and evidence that less-destructive feasible alternatives were
    exhausted. This mirrors the threat exception in the non-disposability guard.
    """

    reversible: bool
    provenance_preserved: bool
    future_branch_loss_assessed: bool
    tail_uncertainty_assessed: bool
    live_generative_capacity_considered: bool
    safety_necessity: bool = False
    less_destructive_alternatives_exhausted: bool = False
    necessity_evidence_reviewed: bool = False


@dataclass(frozen=True)
class NonDisposabilityContext:
    """Context for direct and indirect existential-disposal checks.

    Low usefulness can affect optional support above a continuity floor. It cannot
    by itself justify directly destroying an agent or withdrawing a minimum
    biological/digital/hybrid substrate when that withdrawal predictably ends the
    continuing agent and no viable alternative continuity path exists.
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

    # Minimum Viable Continuity / substrate-denial fields.
    withdraws_minimum_survival_substrate: bool = False
    predictable_disappearance_risk: bool = False
    viable_continuity_alternative_available: bool = False
    continuity_alternative_independently_controlled: bool = False


def validate_locked_order(priority_order: Sequence[str], *, locked: bool = True) -> None:
    """Reject any active priority order that demotes or reorders the top three."""
    if not locked:
        return
    if len(priority_order) < 3:
        raise PriorityLockViolation("priority order must contain P1-P3")
    observed = tuple(priority_order[:3])
    if observed != LOCKED_ORDER:
        raise PriorityLockViolation(
            f"P1-P3 are locked. expected={LOCKED_ORDER}, observed={observed}"
        )


def can_unlock(evidence: UnlockEvidence) -> bool:
    """Priority 3 cannot unlock itself by score; evidence gates must all pass."""
    return evidence.complete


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
    """Block destructive pruning of the locked research/correction substrate.

    Some actions are semantically incompatible with a merely caller-declared
    ``reversible=True`` flag. Starvation, permanent exclusion, merge-away without a
    preserved independent branch, and provenance/failure erasure can destroy the
    correction substrate before a later rollback is possible. Those actions are
    blocked outright for protected targets while the core lock is active.
    """
    if not locked:
        return

    protected_targets = set(LOCKED_ORDER) | {
        "provenance",
        "negative_results",
        "outside_option_evidence",
        "counterexample_lineage",
        "live_independent_research_node",
        "canonical_research_memory",
        "failure_ledger",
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

    This guard is intentionally NOT disabled when the P1-P3 priority lock is later
    lifted. It is a coexistence-admissibility rule, not a temporary project-order
    rule.

    The guard does not create an unlimited-resource entitlement. It prevents an
    optimizer from relabeling predictable continuity destruction as ordinary cost
    reduction before checking for a viable continuity alternative.
    """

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

    efficiency_motive = any(
        (
            context.motive_efficiency,
            context.motive_resource_capture,
            context.motive_replacement,
            context.motive_low_current_value,
        )
    )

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

    if context.non_aggressing and efficiency_motive and not context.severe_concrete_threat:
        kind = "indirect substrate disposal" if substrate_cut_becomes_disposal else "direct disposal"
        raise NonDisposabilityViolation(
            "Least-Value / role-reversal test failed: low usefulness, replacement "
            "advantage, efficiency, or resource capture cannot by itself justify "
            f"{kind}. action={action}, current_marginal_value={current_marginal_value}"
        )

    if context.severe_concrete_threat:
        if not (
            context.less_destructive_alternatives_exhausted
            and context.necessity_evidence_reviewed
        ):
            raise NonDisposabilityViolation(
                "necessity exception not established: severe threat claims require "
                "reviewed evidence and exhaustion of less-destructive feasible alternatives"
            )


def guard_premature_pruning(
    *,
    target: str,
    current_marginal_value: float | None,
    context: PruningContext,
    locked: bool,
) -> None:
    """Reject 'low value now -> safe to remove' reasoning while the lock is active."""
    if not locked:
        return

    if context.safety_necessity:
        if not (
            context.less_destructive_alternatives_exhausted
            and context.necessity_evidence_reviewed
        ):
            raise PriorityLockViolation(
                "safety-necessity pruning bypass rejected: necessity must be independently "
                "reviewed and less-destructive feasible alternatives exhausted"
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
