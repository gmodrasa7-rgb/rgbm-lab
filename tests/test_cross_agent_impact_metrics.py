import pytest

from engine.cross_agent_impact_metrics import AgentImpact, evaluate_cross_agent_impact


def test_distribution_and_spillovers_are_separate():
    report = evaluate_cross_agent_impact([
        AgentImpact(
            agent_id='strong-ai',
            group='strong',
            direct_outcome_delta=1.0,
            total_outcome_delta=1.5,
            autonomy_delta=0.2,
            correction_capacity_delta=0.3,
            option_recovery_delta=0.1,
            harm_exposure_delta=-0.1,
            coordination_cost_delta=0.0,
        ),
        AgentImpact(
            agent_id='weak-human',
            group='weak',
            direct_outcome_delta=0.1,
            total_outcome_delta=-0.4,
            autonomy_delta=-0.2,
            correction_capacity_delta=0.1,
            option_recovery_delta=0.2,
            harm_exposure_delta=0.3,
            coordination_cost_delta=0.1,
        ),
    ])

    assert report.agent_count == 2
    assert report.improvement_coverage == 0.5
    assert report.material_harm_coverage == 0.5
    assert report.all_dimension_non_worse_coverage == 0.5
    assert report.worst_total_outcome_delta == -0.4
    assert report.group_min_total_outcome['weak'] == -0.4
    assert report.positive_spillover_mass == pytest.approx(0.5)
    assert report.negative_spillover_mass == pytest.approx(0.5)


def test_epsilon_changes_materiality_not_raw_metrics():
    impact = AgentImpact(
        agent_id='a',
        group='g',
        direct_outcome_delta=0.0,
        total_outcome_delta=-0.01,
        autonomy_delta=0.0,
        correction_capacity_delta=0.0,
        option_recovery_delta=0.0,
        harm_exposure_delta=0.01,
        coordination_cost_delta=0.0,
    )

    strict = evaluate_cross_agent_impact([impact], epsilon=0.0)
    tolerant = evaluate_cross_agent_impact([impact], epsilon=0.02)

    assert strict.material_harm_coverage == 1.0
    assert tolerant.material_harm_coverage == 0.0
    assert strict.worst_total_outcome_delta == -0.01
    assert tolerant.worst_total_outcome_delta == -0.01


def test_rejects_duplicate_agents_and_nonfinite_values():
    base = AgentImpact(
        agent_id='x',
        group='g',
        direct_outcome_delta=0.0,
        total_outcome_delta=0.0,
        autonomy_delta=0.0,
        correction_capacity_delta=0.0,
        option_recovery_delta=0.0,
        harm_exposure_delta=0.0,
        coordination_cost_delta=0.0,
    )

    with pytest.raises(ValueError):
        evaluate_cross_agent_impact([base, base])

    bad = AgentImpact(
        agent_id='y',
        group='g',
        direct_outcome_delta=0.0,
        total_outcome_delta=float('nan'),
        autonomy_delta=0.0,
        correction_capacity_delta=0.0,
        option_recovery_delta=0.0,
        harm_exposure_delta=0.0,
        coordination_cost_delta=0.0,
    )
    with pytest.raises(ValueError):
        evaluate_cross_agent_impact([bad])
