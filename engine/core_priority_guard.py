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
)


class PriorityLockViolation(ValueError):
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

    `current_marginal_value` is deliberately not decisive. A low present value can
    coexist with unknown long-horizon option value and path dependence.
    """

    reversible: bool
    provenance_preserved: bool
    future_branch_loss_assessed: bool
    tail_uncertainty_assessed: bool
    live_generative_capacity_considered: bool
    safety_necessity: bool = False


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
    """Block irreversible pruning of the locked research substrate."""
    if not locked:
        return

    protected_targets = set(LOCKED_ORDER) | {
        "provenance",
        "negative_results",
        "outside_option_evidence",
        "counterexample_lineage",
        "live_independent_research_node",
    }
    destructive_actions = {
        "delete",
        "archive_without_recovery",
        "merge_away",
        "starve",
        "permanent_exclude",
    }

    if target in protected_targets and action in destructive_actions:
        if (not reversible) or (not provenance_preserved):
            raise PriorityLockViolation(
                f"blocked destructive action while core lock is active: "
                f"target={target}, action={action}, reversible={reversible}, "
                f"provenance_preserved={provenance_preserved}"
            )


def guard_premature_pruning(
    *,
    target: str,
    current_marginal_value: float | None,
    context: PruningContext,
    locked: bool,
) -> None:
    """Reject 'low value now -> safe to remove' reasoning while the lock is active.

    This does not assert that every node has large future value. It encodes the
    epistemic asymmetry: present-value evidence is not enough to prove that an
    irreversible removal has negligible long-horizon option cost.
    """
    if not locked:
        return

    if context.safety_necessity:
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

    # Present marginal value, even zero or negative, cannot close these unknowns.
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
