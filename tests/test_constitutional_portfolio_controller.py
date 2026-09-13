import pytest

from engine.constitutional_portfolio_controller import ConstitutionalPortfolioController
from engine.core_priority_guard import PriorityLockViolation
from engine.priority_portfolio_agent import (
    PriorityImprovementAgent,
    TrackEvaluation,
    seed_project_intersection_priorities,
)


def evaluator(track, tracks):
    # Deliberately flat so no synthetic score can be used to justify changing the
    # constitutional ordering or starving a core track.
    return TrackEvaluation(
        information_gain=0.5,
        survival_value=0.5,
        falsifiability=0.5,
        transfer_value=0.5,
        urgency=0.5,
        leverage_on_other_tracks=0.5,
        evidence_quality=0.5,
        reproducibility=0.5,
        resource_cost=0.5,
        coordination_cost=0.5,
        risk_of_lock_in=0.5,
    )


def no_interventions(track, evaluation, ordered):
    return []


def base_agent():
    return PriorityImprovementAgent(evaluator, no_interventions)


def test_budget_cycle_requires_explicit_core_continuity_floors():
    controller = ConstitutionalPortfolioController(base_agent())
    with pytest.raises(PriorityLockViolation, match="minimum viable allocation floor"):
        controller.cycle(seed_project_intersection_priorities(), total_budget=1.0)


def test_small_declared_floor_allows_cycle_but_keeps_core_order_fixed():
    controller = ConstitutionalPortfolioController(
        base_agent(),
        minimum_core_shares={
            "continuity": 0.01,
            "coexistence_frontier": 0.01,
            "recursive_agent": 0.01,
        },
    )
    decision = controller.cycle(seed_project_intersection_priorities(), total_budget=1.0)
    assert decision.ordered_keys[:3] == (
        "continuity",
        "coexistence_frontier",
        "recursive_agent",
    )
    for key in decision.ordered_keys[:3]:
        assert decision.resource_allocation[key] >= 0.01


def test_epsilon_allocation_cannot_satisfy_a_declared_functional_floor():
    controller = ConstitutionalPortfolioController(
        base_agent(),
        minimum_core_shares={
            "continuity": 0.50,
            "coexistence_frontier": 0.01,
            "recursive_agent": 0.01,
        },
    )
    with pytest.raises(PriorityLockViolation, match="functional starvation guard"):
        controller.cycle(seed_project_intersection_priorities(), total_budget=1.0)


def test_floor_policy_cannot_consume_reserved_budget():
    with pytest.raises(ValueError, match="exceed active budget"):
        ConstitutionalPortfolioController(
            base_agent(),
            minimum_core_shares={
                "continuity": 0.50,
                "coexistence_frontier": 0.30,
                "recursive_agent": 0.20,
            },
        )
