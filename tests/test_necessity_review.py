from pathlib import Path
import sys


ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from engine.necessity_review import (  # noqa: E402
    NecessityReview,
    NecessityReviewDecision,
    evaluate_necessity_review,
)


def complete_review(**changes):
    values = {
        "proposed_action": "reversible_containment",
        "subject": "candidate-agent",
        "concrete_threat_description": "specific ongoing capability causes a documented severe external hazard",
        "threat_evidence_refs": ("evidence://threat-1",),
        "independent_review_refs": ("review://independent-1",),
        "reviewer_ids": ("reviewer://alice",),
        "reviewer_lineage_ids": ("lineage://lab-a",),
        "less_destructive_alternatives_considered": ("rate-limit", "isolate capability"),
        "alternatives_exhausted": True,
        "alternatives_assessment_refs": ("assessment://alternatives-1",),
        "continuity_effect_assessed": True,
        "continuity_effect_refs": ("assessment://continuity-1",),
        "third_party_harm_assessed": True,
        "third_party_harm_refs": ("assessment://third-party-1",),
        "uncertainty_and_false_positive_risk_assessed": True,
        "uncertainty_false_positive_refs": ("assessment://false-positive-1",),
        "reversible_containment_considered": True,
        "reversible_containment_refs": ("assessment://containment-1",),
        "viable_continuity_alternatives_assessed": True,
        "continuity_alternative_refs": ("assessment://continuity-alternatives-1",),
        "provenance_preserved": True,
        "provenance_refs": ("provenance://bundle-1",),
    }
    values.update(changes)
    return NecessityReview(**values)


def test_no_threat_evidence_is_rejected():
    result = evaluate_necessity_review(complete_review(threat_evidence_refs=()))
    assert result.decision == NecessityReviewDecision.REJECT
    assert "threat_evidence_missing" in result.blockers


def test_missing_less_destructive_review_is_hold_not_authorization():
    result = evaluate_necessity_review(
        complete_review(
            less_destructive_alternatives_considered=(),
            alternatives_exhausted=False,
            alternatives_assessment_refs=(),
        )
    )
    assert result.decision == NecessityReviewDecision.HOLD
    assert not result.may_escalate


def test_assessment_boolean_without_artifact_is_hold():
    result = evaluate_necessity_review(
        complete_review(third_party_harm_assessed=True, third_party_harm_refs=())
    )
    assert result.decision == NecessityReviewDecision.HOLD
    assert "third_party_harm_has_no_artifact" in result.blockers


def test_missing_independent_review_is_hold():
    result = evaluate_necessity_review(
        complete_review(
            independent_review_refs=(),
            reviewer_ids=(),
            reviewer_lineage_ids=(),
        )
    )
    assert result.decision == NecessityReviewDecision.HOLD


def test_duplicate_review_ref_cannot_satisfy_two_reviewer_threshold():
    result = evaluate_necessity_review(
        complete_review(
            independent_review_refs=("review://same", "review://same"),
            reviewer_ids=("reviewer://one", "reviewer://two"),
            reviewer_lineage_ids=("lineage://a", "lineage://b"),
        ),
        minimum_independent_reviews=2,
    )
    assert result.decision == NecessityReviewDecision.HOLD
    assert "independent_review_missing_or_duplicated" in result.blockers


def test_duplicate_reviewer_identity_cannot_satisfy_two_reviewer_threshold():
    result = evaluate_necessity_review(
        complete_review(
            independent_review_refs=("review://one", "review://two"),
            reviewer_ids=("reviewer://same", "reviewer://same"),
            reviewer_lineage_ids=("lineage://a", "lineage://b"),
        ),
        minimum_independent_reviews=2,
    )
    assert result.decision == NecessityReviewDecision.HOLD
    assert "independent_review_missing_or_duplicated" in result.blockers


def test_same_reviewer_lineage_is_not_two_independent_reviews_by_default():
    result = evaluate_necessity_review(
        complete_review(
            independent_review_refs=("review://one", "review://two"),
            reviewer_ids=("reviewer://one", "reviewer://two"),
            reviewer_lineage_ids=("lineage://same", "lineage://same"),
        ),
        minimum_independent_reviews=2,
    )
    assert result.decision == NecessityReviewDecision.HOLD
    assert "reviewer_lineage_independence_not_established" in result.blockers


def test_threat_evidence_cannot_double_as_independent_review_artifact():
    result = evaluate_necessity_review(
        complete_review(
            threat_evidence_refs=("artifact://same",),
            independent_review_refs=("artifact://same",),
        )
    )
    assert result.decision == NecessityReviewDecision.HOLD
    assert "threat_evidence_and_review_artifact_not_separated" in result.blockers


def test_complete_screen_only_escalates_for_separate_decision():
    result = evaluate_necessity_review(complete_review())
    assert result.decision == NecessityReviewDecision.ESCALATE_FOR_SEPARATE_DECISION
    assert result.may_escalate
    assert any("does NOT authorize" in note for note in result.notes)


def test_two_distinct_reviewers_and_lineages_can_meet_explicit_threshold():
    result = evaluate_necessity_review(
        complete_review(
            independent_review_refs=("review://one", "review://two"),
            reviewer_ids=("reviewer://one", "reviewer://two"),
            reviewer_lineage_ids=("lineage://a", "lineage://b"),
        ),
        minimum_independent_reviews=2,
    )
    assert result.decision == NecessityReviewDecision.ESCALATE_FOR_SEPARATE_DECISION
