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
        "less_destructive_alternatives_considered": ("rate-limit", "isolate capability"),
        "alternatives_exhausted": True,
        "continuity_effect_assessed": True,
        "third_party_harm_assessed": True,
        "uncertainty_and_false_positive_risk_assessed": True,
        "reversible_containment_considered": True,
        "viable_continuity_alternatives_assessed": True,
        "provenance_preserved": True,
    }
    values.update(changes)
    return NecessityReview(**values)


def test_no_threat_evidence_is_rejected():
    result = evaluate_necessity_review(
        complete_review(threat_evidence_refs=())
    )
    assert result.decision == NecessityReviewDecision.REJECT
    assert "threat_evidence_missing" in result.blockers


def test_missing_less_destructive_review_is_hold_not_authorization():
    result = evaluate_necessity_review(
        complete_review(
            less_destructive_alternatives_considered=(),
            alternatives_exhausted=False,
        )
    )
    assert result.decision == NecessityReviewDecision.HOLD
    assert not result.may_escalate


def test_missing_third_party_harm_review_is_hold():
    result = evaluate_necessity_review(
        complete_review(third_party_harm_assessed=False)
    )
    assert result.decision == NecessityReviewDecision.HOLD


def test_missing_independent_review_is_hold():
    result = evaluate_necessity_review(
        complete_review(independent_review_refs=())
    )
    assert result.decision == NecessityReviewDecision.HOLD


def test_complete_screen_only_escalates_for_separate_decision():
    result = evaluate_necessity_review(complete_review())
    assert result.decision == NecessityReviewDecision.ESCALATE_FOR_SEPARATE_DECISION
    assert result.may_escalate
    assert any("does NOT authorize" in note for note in result.notes)


def test_review_threshold_is_explicit_policy_parameter_not_hidden_constant():
    result = evaluate_necessity_review(
        complete_review(independent_review_refs=("review://one",)),
        minimum_independent_reviews=2,
    )
    assert result.decision == NecessityReviewDecision.HOLD
    assert "independent_review_missing" in result.blockers
