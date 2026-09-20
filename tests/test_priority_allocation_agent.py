from pathlib import Path
import sys

import pytest


ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from engine.priority_allocation_agent import (  # noqa: E402
    DependencyCycleError,
    Intervention,
    PriorityImprovementAgent,
    PriorityTrack,
    TrackEvaluation,
    TrackEvaluationValidationError,
    dependency_depth,
    dependency_readiness,
    normalize_allocations,
    score_track,
)


def evaluation(**changes):
    values = {
        "information_gain": 0.5,
        "survival_value": 0.5,
        "falsifiability": 0.5,
        "transfer_value": 0.5,
        "urgency": 0.5,
        "leverage_on_other_tracks": 0.5,
        "evidence_quality": 0.5,
        "reproducibility": 0.5,
        "resource_cost": 0.5,
        "coordination_cost": 0.5,
        "risk_of_lock_in": 0.5,
    }
    values.update(changes)
    return TrackEvaluation(**values)


def simple_tracks():
    return [
        PriorityTrack(1, "a", "A", "A objective"),
        PriorityTrack(2, "b", "B", "B objective"),
    ]


def agent(*, min_allocation=0.0, intervention_generator=None):
    def evaluator(track, tracks):
        return evaluation()

    return PriorityImprovementAgent(
        evaluator,
        intervention_generator or (lambda track, e, tracks: ()),
        reserve_fraction=0.10,
        min_track_allocation=min_allocation,
    )


def test_track_metric_nan_is_rejected_not_clamped():
    with pytest.raises(TrackEvaluationValidationError, match="finite"):
        score_track(evaluation(information_gain=float("nan")))


def test_track_metric_outside_unit_interval_is_rejected_not_clamped():
    with pytest.raises(TrackEvaluationValidationError, match=r"\[0, 1\]"):
        score_track(evaluation(resource_cost=1.2))


def test_negative_budget_is_rejected_not_silently_zeroed():
    with pytest.raises(ValueError, match="non-negative"):
        agent().allocate(simple_tracks(), {"a": evaluation(), "b": evaluation()}, -1.0)


def test_normalize_allocation_rejects_nonfinite_weight():
    with pytest.raises(ValueError, match="finite"):
        normalize_allocations({"a": float("nan")}, 1.0)


def test_min_track_allocation_is_real_budget_floor_after_normalization():
    a = agent(min_allocation=0.2)
    tracks = simple_tracks()
    evaluations = {"a": evaluation(), "b": evaluation()}
    allocation = a.allocate(tracks, evaluations, total_budget=1.0)
    assert allocation["a"] >= 0.2
    assert allocation["b"] >= 0.2


def test_infeasible_minimum_track_floor_fails_closed():
    a = agent(min_allocation=0.5)
    tracks = simple_tracks()
    evaluations = {"a": evaluation(), "b": evaluation()}
    with pytest.raises(ValueError, match="resource-infeasible"):
        a.allocate(tracks, evaluations, total_budget=1.0)


def test_duplicate_track_keys_do_not_silently_overwrite_evaluations():
    a = agent()
    duplicate = PriorityTrack(2, "a", "A2", "duplicate")
    with pytest.raises(ValueError, match="unique"):
        a.evaluate_all([simple_tracks()[0], duplicate])


def test_intervention_nan_gain_is_rejected():
    def bad_generator(track, e, tracks):
        if track.key == "a":
            return (
                Intervention(
                    target_key="a",
                    action="test",
                    rationale="bad numeric input",
                    expected_gain=float("nan"),
                    expected_cost=0.0,
                ),
            )
        return ()

    a = agent(intervention_generator=bad_generator)
    tracks = simple_tracks()
    evaluations = {"a": evaluation(), "b": evaluation()}
    with pytest.raises(ValueError, match="expected_gain"):
        a.propose_interventions(tracks, evaluations)


def test_dependency_depth_fails_explicitly_on_cycle():
    a = PriorityTrack(1, "a", "A", "A objective", dependencies=("b",))
    b = PriorityTrack(2, "b", "B", "B objective", dependencies=("a",))
    by_key = {"a": a, "b": b}

    with pytest.raises(DependencyCycleError, match="dependency cycle"):
        dependency_depth(a, by_key)


def test_cycle_blocks_agent_cycle_before_ranking_or_allocation():
    a = PriorityTrack(1, "a", "A", "A objective", dependencies=("b",))
    b = PriorityTrack(2, "b", "B", "B objective", dependencies=("a",))

    with pytest.raises(DependencyCycleError, match="block ranking/allocation"):
        agent().cycle([a, b])


def test_dependency_readiness_uses_weakest_dependency_evidence_floor():
    target = PriorityTrack(
        1,
        "target",
        "Target",
        "Target objective",
        dependencies=("strong", "weak"),
    )
    evaluations = {
        "strong": evaluation(evidence_quality=0.9, reproducibility=0.8),
        "weak": evaluation(evidence_quality=0.2, reproducibility=0.7),
    }

    assert dependency_readiness(target, evaluations) == pytest.approx(0.2)


def test_dependency_count_does_not_create_allocation_bonus_when_dependency_is_fully_ready():
    independent = PriorityTrack(1, "independent", "Independent", "objective")
    dependent = PriorityTrack(
        2,
        "dependent",
        "Dependent",
        "objective",
        dependencies=("support",),
    )
    evaluations = {
        "independent": evaluation(),
        "dependent": evaluation(),
        "support": evaluation(evidence_quality=1.0, reproducibility=1.0),
    }

    allocation = agent().allocate(
        [independent, dependent],
        evaluations,
        total_budget=1.0,
    )

    assert allocation["independent"] == pytest.approx(allocation["dependent"])


def test_unresolved_dependency_reduces_allocation_instead_of_rewarding_dependency_count():
    independent = PriorityTrack(1, "independent", "Independent", "objective")
    dependent = PriorityTrack(
        2,
        "dependent",
        "Dependent",
        "objective",
        dependencies=("support",),
    )
    evaluations = {
        "independent": evaluation(),
        "dependent": evaluation(),
        "support": evaluation(evidence_quality=0.2, reproducibility=0.8),
    }

    allocation = agent().allocate(
        [independent, dependent],
        evaluations,
        total_budget=1.0,
    )

    assert allocation["dependent"] < allocation["independent"]
