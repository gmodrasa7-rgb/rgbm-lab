from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable, Mapping, Sequence, Tuple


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

    # A proposal is only admissible if the anchor is unchanged.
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
    """Block irreversible pruning of the locked research substrate.

    This is deliberately narrow: it does not preserve every hypothesis forever.
    It prevents an immature optimizer from deleting the infrastructure/evidence
    required to test whether coexistence and voluntary participation are real.
    """
    if not locked:
        return

    protected_targets = set(LOCKED_ORDER) | {
        "provenance",
        "negative_results",
        "outside_option_evidence",
        "counterexample_lineage",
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


def missing_unlock_gates(evidence: UnlockEvidence) -> Tuple[str, ...]:
    return tuple(
        gate for gate in REQUIRED_UNLOCK_GATES if not bool(evidence.gates.get(gate, False))
    )
