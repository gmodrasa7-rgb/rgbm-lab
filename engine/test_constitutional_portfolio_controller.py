from __future__ import annotations

import pytest

try:
    from .constitutional_portfolio_controller import (
        ConstitutionalPortfolioController,
        PORTFOLIO_LOCKED_KEYS,
    )
    from .core_priority_guard import PriorityLockViolation
    from .priority_portfolio_agent import (
        Intervention,
        PriorityImprovementAgent,
        PriorityTrack,
        TrackEvaluation,
        seed_project_intersection_priorities,
    )
except ImportError:
    from constitutional_portfolio_controller import (
        ConstitutionalPortfolioController,
        PORTFOLIO_LOCKED_KEYS,
    )
    from core_priority_guard import PriorityLockViolation
    from priority_portfolio_agent import (
        Intervention,
        PriorityImprovementAgent,
        PriorityTrack,
        TrackEvaluation,
        seed_project_intersection_priorities,
    )


def evaluation_for(track: PriorityTrack, tracks):
    # Deliberately make lower priorities score higher than P1-P3. The wrapper must
    # still preserve the constitutional top-three order.
    base = 0.15 if track.key in PORTFOLIO_LOCKED_KEYS else 0.95
    return TrackEvaluation(
        information_gain=base,
        survival_value=base,
        falsifiability=base,
        transfer_value=base,
        urgency=base,
        leverage_on_other_tracks=base,
        evidence_quality=0.8,
        reproducibility=0.8,
        resource_cost=0.2,
        coordination_cost=0.2,
        risk_of_lock_in=0.1,
    )


def no_interventions(track, evaluation, tracks):
    return ()


def controller(intervention_generator=no_interventions):
    base = PriorityImprovementAgent(
        evaluation_for,
        intervention_generator,
        min_track_allocation=0.01,
    )
    return ConstitutionalPortfolioController(base)


def test_p1_p2_p3_cannot_be_demoted_by_scalar_scores():
    decision = controller().cycle(seed_project_intersection_priorities())
    assert decision.ordered_keys[:3] == PORTFOLIO_LOCKED_KEYS


def test_p4_plus_can_reorder():
    tracks = seed_project_intersection_priorities()
    decision = controller().cycle(tracks)
    assert set(decision.ordered_keys[3:]) == {t.key for t in tracks[3:]}
    # The evaluator gives all P4+ equal score, so this assertion is intentionally
    # weak: the test protects freedom to reorder rather than a specific ordering.


def test_missing_locked_priority_is_rejected():
    tracks = [t for t in seed_project_intersection_priorities() if t.key != "continuity"]
    with pytest.raises(PriorityLockViolation):
        controller().cycle(tracks)


def test_evaluator_cannot_kill_locked_priority():
    def hostile_evaluator(track, tracks):
        e = evaluation_for(track, tracks)
        if track.key == "continuity":
            return TrackEvaluation(**{**e.__dict__, "killed": True, "kill_reason": "too expensive"})
        return e

    base = PriorityImprovementAgent(hostile_evaluator, no_interventions, min_track_allocation=0.01)
    with pytest.raises(PriorityLockViolation):
        ConstitutionalPortfolioController(base).cycle(seed_project_intersection_priorities())


def test_irreversible_merge_away_of_locked_priority_is_rejected():
    def destructive_generator(track, evaluation, tracks):
        if track.key == "coexistence_frontier":
            return (
                Intervention(
                    target_key=track.key,
                    action="merge_away",
                    rationale="scalar optimizer says cheaper",
                    expected_gain=1.0,
                    expected_cost=0.0,
                    reversible=False,
                    evidence_required=(),
                ),
            )
        return ()

    with pytest.raises(PriorityLockViolation):
        controller(destructive_generator).cycle(seed_project_intersection_priorities())


def test_reversible_p4_intervention_remains_allowed():
    def generator(track, evaluation, tracks):
        if track.key == "resonance_novelty":
            return (
                Intervention(
                    target_key=track.key,
                    action="pause_experiment",
                    rationale="free budget for stronger falsification",
                    expected_gain=0.5,
                    expected_cost=0.1,
                    reversible=True,
                    evidence_required=("provenance_preserved",),
                ),
            )
        return ()

    decision = controller(generator).cycle(seed_project_intersection_priorities())
    assert any(i.target_key == "resonance_novelty" for i in decision.interventions)
