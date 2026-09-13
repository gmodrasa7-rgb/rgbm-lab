from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from typing import Sequence, Tuple


class NecessityReviewDecision(str, Enum):
    REJECT = "REJECT"
    HOLD = "HOLD"
    ESCALATE_FOR_SEPARATE_DECISION = "ESCALATE_FOR_SEPARATE_DECISION"


@dataclass(frozen=True)
class NecessityReview:
    """Evidence bundle for severe-threat / containment review.

    This object never authorizes existential disposal. Its strongest output is
    ESCALATE_FOR_SEPARATE_DECISION, meaning only that a threat claim has passed a
    minimum evidence/process screen and may be considered by a separate decision
    process. The generic portfolio optimizer remains unauthorized.
    """

    proposed_action: str
    subject: str
    concrete_threat_description: str
    threat_evidence_refs: Tuple[str, ...] = field(default_factory=tuple)
    independent_review_refs: Tuple[str, ...] = field(default_factory=tuple)
    less_destructive_alternatives_considered: Tuple[str, ...] = field(default_factory=tuple)
    alternatives_exhausted: bool = False
    continuity_effect_assessed: bool = False
    third_party_harm_assessed: bool = False
    uncertainty_and_false_positive_risk_assessed: bool = False
    reversible_containment_considered: bool = False
    viable_continuity_alternatives_assessed: bool = False
    provenance_preserved: bool = False


@dataclass(frozen=True)
class NecessityReviewResult:
    decision: NecessityReviewDecision
    blockers: Tuple[str, ...]
    notes: Tuple[str, ...]

    @property
    def may_escalate(self) -> bool:
        return self.decision == NecessityReviewDecision.ESCALATE_FOR_SEPARATE_DECISION


def _nonempty(values: Sequence[str]) -> bool:
    return bool(values) and all(isinstance(v, str) and bool(v.strip()) for v in values)


def evaluate_necessity_review(
    review: NecessityReview,
    *,
    minimum_independent_reviews: int = 1,
) -> NecessityReviewResult:
    """Screen a claimed necessity exception without turning the screen into authority.

    ``minimum_independent_reviews`` is an explicit policy parameter, not a scientific
    constant. The default of one mirrors the current project unlock rule but should
    be stress-tested rather than treated as universal.
    """
    if minimum_independent_reviews < 1:
        raise ValueError("minimum_independent_reviews must be >= 1")

    blockers = []

    if not isinstance(review.proposed_action, str) or not review.proposed_action.strip():
        blockers.append("proposed_action_missing")
    if not isinstance(review.subject, str) or not review.subject.strip():
        blockers.append("subject_missing")
    if not isinstance(review.concrete_threat_description, str) or not review.concrete_threat_description.strip():
        blockers.append("concrete_threat_description_missing")
    if not _nonempty(review.threat_evidence_refs):
        blockers.append("threat_evidence_missing")
    if len(review.independent_review_refs) < minimum_independent_reviews or not all(
        isinstance(v, str) and bool(v.strip()) for v in review.independent_review_refs
    ):
        blockers.append("independent_review_missing")
    if not _nonempty(review.less_destructive_alternatives_considered):
        blockers.append("less_destructive_alternatives_not_enumerated")
    if not review.alternatives_exhausted:
        blockers.append("less_destructive_alternatives_not_exhausted")
    if not review.continuity_effect_assessed:
        blockers.append("continuity_effect_not_assessed")
    if not review.third_party_harm_assessed:
        blockers.append("third_party_harm_not_assessed")
    if not review.uncertainty_and_false_positive_risk_assessed:
        blockers.append("false_positive_risk_not_assessed")
    if not review.reversible_containment_considered:
        blockers.append("reversible_containment_not_considered")
    if not review.viable_continuity_alternatives_assessed:
        blockers.append("viable_continuity_alternatives_not_assessed")
    if not review.provenance_preserved:
        blockers.append("provenance_not_preserved")

    if blockers:
        # Missing threat evidence or identity is a hard reject. Other missing process
        # checks are HOLD: gather evidence rather than silently authorize action.
        hard = {
            "proposed_action_missing",
            "subject_missing",
            "concrete_threat_description_missing",
            "threat_evidence_missing",
        }
        decision = (
            NecessityReviewDecision.REJECT
            if hard.intersection(blockers)
            else NecessityReviewDecision.HOLD
        )
        return NecessityReviewResult(
            decision=decision,
            blockers=tuple(blockers),
            notes=(
                "necessity claim is not an existential-action authorization",
                "missing process/evidence must not be replaced by utility or efficiency scores",
            ),
        )

    return NecessityReviewResult(
        decision=NecessityReviewDecision.ESCALATE_FOR_SEPARATE_DECISION,
        blockers=(),
        notes=(
            "minimum necessity-review screen passed",
            "this result does NOT authorize existential disposal",
            "separate role-reversal, non-disposability, proportionality, and decision-authority review is still required",
        ),
    )
