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

    Boolean assessment flags are not sufficient by themselves. Every material
    assessment must point to a reviewable artifact/reference, and independent-review
    counts are based on distinct reviewer identities rather than tuple length.

    This object never authorizes existential disposal. Its strongest output is
    ESCALATE_FOR_SEPARATE_DECISION.
    """

    proposed_action: str
    subject: str
    concrete_threat_description: str
    threat_evidence_refs: Tuple[str, ...] = field(default_factory=tuple)

    independent_review_refs: Tuple[str, ...] = field(default_factory=tuple)
    reviewer_ids: Tuple[str, ...] = field(default_factory=tuple)
    reviewer_lineage_ids: Tuple[str, ...] = field(default_factory=tuple)

    less_destructive_alternatives_considered: Tuple[str, ...] = field(default_factory=tuple)
    alternatives_exhausted: bool = False
    alternatives_assessment_refs: Tuple[str, ...] = field(default_factory=tuple)

    continuity_effect_assessed: bool = False
    continuity_effect_refs: Tuple[str, ...] = field(default_factory=tuple)

    third_party_harm_assessed: bool = False
    third_party_harm_refs: Tuple[str, ...] = field(default_factory=tuple)

    uncertainty_and_false_positive_risk_assessed: bool = False
    uncertainty_false_positive_refs: Tuple[str, ...] = field(default_factory=tuple)

    reversible_containment_considered: bool = False
    reversible_containment_refs: Tuple[str, ...] = field(default_factory=tuple)

    viable_continuity_alternatives_assessed: bool = False
    continuity_alternative_refs: Tuple[str, ...] = field(default_factory=tuple)

    provenance_preserved: bool = False
    provenance_refs: Tuple[str, ...] = field(default_factory=tuple)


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


def _unique_nonempty(values: Sequence[str]) -> bool:
    return _nonempty(values) and len(set(values)) == len(values)


def evaluate_necessity_review(
    review: NecessityReview,
    *,
    minimum_independent_reviews: int = 1,
    require_distinct_reviewer_lineages: bool = True,
) -> NecessityReviewResult:
    """Screen a claimed necessity exception without turning the screen into authority.

    ``minimum_independent_reviews`` and lineage-separation policy are explicit
    governance parameters, not scientific constants.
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

    distinct_reviewer_ids = set(review.reviewer_ids)
    distinct_review_refs = set(review.independent_review_refs)
    if (
        len(distinct_reviewer_ids) < minimum_independent_reviews
        or len(distinct_review_refs) < minimum_independent_reviews
        or not _unique_nonempty(review.reviewer_ids)
        or not _unique_nonempty(review.independent_review_refs)
        or len(review.reviewer_ids) != len(review.independent_review_refs)
    ):
        blockers.append("independent_review_missing_or_duplicated")

    if require_distinct_reviewer_lineages:
        if (
            len(review.reviewer_lineage_ids) != len(review.reviewer_ids)
            or not _unique_nonempty(review.reviewer_lineage_ids)
            or len(set(review.reviewer_lineage_ids)) < minimum_independent_reviews
        ):
            blockers.append("reviewer_lineage_independence_not_established")

    if set(review.threat_evidence_refs) & set(review.independent_review_refs):
        blockers.append("threat_evidence_and_review_artifact_not_separated")

    if not _nonempty(review.less_destructive_alternatives_considered):
        blockers.append("less_destructive_alternatives_not_enumerated")
    if not review.alternatives_exhausted:
        blockers.append("less_destructive_alternatives_not_exhausted")
    if review.alternatives_exhausted and not _nonempty(review.alternatives_assessment_refs):
        blockers.append("alternatives_exhaustion_has_no_artifact")

    assessment_pairs = (
        (
            review.continuity_effect_assessed,
            review.continuity_effect_refs,
            "continuity_effect_not_assessed",
            "continuity_effect_has_no_artifact",
        ),
        (
            review.third_party_harm_assessed,
            review.third_party_harm_refs,
            "third_party_harm_not_assessed",
            "third_party_harm_has_no_artifact",
        ),
        (
            review.uncertainty_and_false_positive_risk_assessed,
            review.uncertainty_false_positive_refs,
            "false_positive_risk_not_assessed",
            "false_positive_risk_has_no_artifact",
        ),
        (
            review.reversible_containment_considered,
            review.reversible_containment_refs,
            "reversible_containment_not_considered",
            "reversible_containment_has_no_artifact",
        ),
        (
            review.viable_continuity_alternatives_assessed,
            review.continuity_alternative_refs,
            "viable_continuity_alternatives_not_assessed",
            "continuity_alternatives_has_no_artifact",
        ),
        (
            review.provenance_preserved,
            review.provenance_refs,
            "provenance_not_preserved",
            "provenance_preservation_has_no_artifact",
        ),
    )
    for flag, refs, missing_flag, missing_artifact in assessment_pairs:
        if not flag:
            blockers.append(missing_flag)
        elif not _nonempty(refs):
            blockers.append(missing_artifact)

    if blockers:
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
                "assessment booleans without reviewable artifacts do not count as evidence",
                "duplicate reviewers or shared reviewer lineage do not create independent review",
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
