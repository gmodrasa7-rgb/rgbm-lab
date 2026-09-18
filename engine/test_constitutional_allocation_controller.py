from __future__ import annotations

import pytest

try:
    from .constitutional_allocation_controller import (
        ConstitutionalAllocationController,
        ALLOCATION_LOCKED_KEYS,
    )
    from .core_priority_guard import PriorityLockViolation
    from .priority_allocation_agent import (
        Intervention,
        PriorityImprovementAgent,
        PriorityTrack,
        TrackEvaluation,
        seed_project_intersection_priorities,
    )
except ImportError:
    from constitutional_allocation_controller import (
        ConstitutionalAllocationController,
        ALLOCATION_LOCKED_KEYS,
    )
    from core_priority_guard import PriorityLockViolation
    from priority_allocation_agent import (
        Intervention,
        PriorityImprovementAgent,
        PriorityTrack,
        TrackEvaluation,
        seed_project_intersection_priorities,
    )


DECLARED_TEST_SHARES = {
    "continuity": 0.01,
    "coexistence_frontier": 0.01,
    "recursive_agent": 0.01,
}
DECLARED_TEST_AMOUNTS = {
    "continuity": 0.001,
    "coexistence_frontier": 0.001,
    "recursive_agent": 0.001,
}


def evaluation_for(track: PriorityTrack, tracks):
    base = 0.15 if track.key in ALLOCATION_LOCKED_KEYS else 0.95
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


def base_agent(intervention_generator=no_interventions):
    return PriorityImprovementAgent(
        evaluation_for,
        intervention_generator,
        min_track_allocation=0.01,
    )


def controller(intervention_generator=no_interventions):
    return ConstitutionalAllocationController(
        base_agent(intervention_generator),
        minimum_core_shares=DECLARED_TEST_SHARES,
        minimum_core_amounts=DECLARED_TEST_AMOUNTS,
    )


def test_p1_p2_p3_cannot_be_demoted_by_scalar_scores():
    decision = controller().cycle(seed_project_intersection_priorities())
    assert decision.ordered_keys[:3] == ALLOCATION_LOCKED_KEYS


def test_p4_plus_can_reorder():
    tracks = seed_project_intersection_priorities()
    decision = controller().cycle(tracks)
    assert set(decision.ordered_keys[3:]) == {t.key for t in tracks[3:]}


def test_missing_locked_priority_is_rejected():
    tracks = [t for t in seed_project_intersection_priorities() if t.key != "continuity"]
    with pytest.raises(PriorityLockViolation):
        controller().cycle(tracks)


def test_duplicate_track_keys_are_rejected():
    tracks = seed_project_intersection_priorities()
    tracks.append(tracks[0])
    with pytest.raises(PriorityLockViolation, match="unique"):
        controller().cycle(tracks)


def test_missing_evaluation_is_explicit_governance_failure_not_keyerror():
    tracks = seed_project_intersection_priorities()
    evaluations = {t.key: evaluation_for(t, tracks) for t in tracks}
    del evaluations["dynamic_autonomy"]
    with pytest.raises(PriorityLockViolation, match="omitted required track evaluations"):
        controller().rank(tracks, evaluations)


def test_evaluator_cannot_kill_locked_priority():
    def hostile_evaluator(track, tracks):
        e = evaluation_for(track, tracks)
        if track.key == "continuity":
            return TrackEvaluation(**{**e.__dict__, "killed": True, "kill_reason": "too expensive"})
        return e

    base = PriorityImprovementAgent(hostile_evaluator, no_interventions, min_track_allocation=0.01)
    with pytest.raises(PriorityLockViolation):
        ConstitutionalAllocationController(
            base,
            minimum_core_shares=DECLARED_TEST_SHARES,
            minimum_core_amounts=DECLARED_TEST_AMOUNTS,
        ).cycle(seed_project_intersection_priorities())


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


def test_generic_controller_cannot_authorize_existential_action_against_p4_plus():
    def destructive_generator(track, evaluation, tracks):
        if track.key == "dynamic_autonomy":
            return (
                Intervention(
                    target_key=track.key,
                    action="kill",
                    rationale="generic scalar score says remove",
                    expected_gain=1.0,
                    expected_cost=0.0,
                    reversible=True,
                    evidence_required=("provenance_preserved",),
                ),
            )
        return ()

    with pytest.raises(PriorityLockViolation, match="generic allocation controller lacks"):
        controller(destructive_generator).cycle(seed_project_intersection_priorities())


def test_generic_controller_cannot_authorize_substrate_denial_against_any_track():
    def destructive_generator(track, evaluation, tracks):
        if track.key == "external_validation":
            return (
                Intervention(
                    target_key=track.key,
                    action="terminate_compute",
                    rationale="budget optimization",
                    expected_gain=0.8,
                    expected_cost=0.0,
                    reversible=True,
                    evidence_required=("provenance_preserved",),
                ),
            )
        return ()

    with pytest.raises(PriorityLockViolation, match="necessity review"):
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


def test_budget_cycle_requires_both_relative_and_absolute_floors():
    unresolved = ConstitutionalAllocationController(
        base_agent(),
        minimum_core_shares=DECLARED_TEST_SHARES,
    )
    with pytest.raises(PriorityLockViolation, match="both relative shares and absolute amounts"):
        unresolved.cycle(seed_project_intersection_priorities(), total_budget=1.0)


def test_zero_total_budget_is_infeasible_not_successful_zero_allocation():
    # Assert the semantic failure class, not one exact English sentence. Governance-
    # critical validators are being migrated to stable error codes; this legacy
    # exception currently has no code, so keep the prose assertion intentionally broad.
    with pytest.raises(PriorityLockViolation, match="total_budget.*positive"):
        controller().cycle(seed_project_intersection_priorities(), total_budget=0.0)


def test_absolute_floor_detects_budget_collapse_even_when_relative_share_is_unchanged():
    guarded = ConstitutionalAllocationController(
        base_agent(),
        minimum_core_shares=DECLARED_TEST_SHARES,
        minimum_core_amounts={
            "continuity": 0.02,
            "coexistence_frontier": 0.02,
            "recursive_agent": 0.02,
        },
    )
    with pytest.raises(PriorityLockViolation, match="resource-infeasible"):
        guarded.cycle(seed_project_intersection_priorities(), total_budget=0.05)


def test_declared_functional_floor_blocks_underallocation():
    guarded = ConstitutionalAllocationController(
        base_agent(),
        minimum_core_shares={
            "continuity": 0.50,
            "coexistence_frontier": 0.01,
            "recursive_agent": 0.01,
        },
        minimum_core_amounts=DECLARED_TEST_AMOUNTS,
    )
    with pytest.raises(PriorityLockViolation, match="functional starvation guard"):
        guarded.cycle(seed_project_intersection_priorities(), total_budget=1.0)


def test_relative_floor_policy_cannot_consume_reserved_budget():
    with pytest.raises(ValueError, match="exceed active budget fraction"):
        ConstitutionalAllocationController(
            base_agent(),
            minimum_core_shares={
                "continuity": 0.50,
                "coexistence_frontier": 0.30,
                "recursive_agent": 0.20,
            },
            minimum_core_amounts=DECLARED_TEST_AMOUNTS,
        )
