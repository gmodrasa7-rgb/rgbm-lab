from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable, Mapping
import math


@dataclass(frozen=True)
class AgentImpact:
    agent_id: str
    group: str
    direct_outcome_delta: float
    total_outcome_delta: float
    autonomy_delta: float
    correction_capacity_delta: float
    option_recovery_delta: float
    harm_exposure_delta: float
    coordination_cost_delta: float

    @property
    def spillover_outcome_delta(self) -> float:
        return self.total_outcome_delta - self.direct_outcome_delta


@dataclass(frozen=True)
class CrossAgentImpactReport:
    agent_count: int
    improvement_coverage: float
    material_harm_coverage: float
    all_dimension_non_worse_coverage: float
    worst_total_outcome_delta: float
    worst_autonomy_delta: float
    worst_correction_capacity_delta: float
    worst_option_recovery_delta: float
    max_harm_exposure_increase: float
    max_coordination_cost_increase: float
    positive_spillover_mass: float
    negative_spillover_mass: float
    group_min_total_outcome: Mapping[str, float]

    def as_dict(self) -> Mapping[str, object]:
        return {
            'agent_count': self.agent_count,
            'improvement_coverage': self.improvement_coverage,
            'material_harm_coverage': self.material_harm_coverage,
            'all_dimension_non_worse_coverage': self.all_dimension_non_worse_coverage,
            'worst_total_outcome_delta': self.worst_total_outcome_delta,
            'worst_autonomy_delta': self.worst_autonomy_delta,
            'worst_correction_capacity_delta': self.worst_correction_capacity_delta,
            'worst_option_recovery_delta': self.worst_option_recovery_delta,
            'max_harm_exposure_increase': self.max_harm_exposure_increase,
            'max_coordination_cost_increase': self.max_coordination_cost_increase,
            'positive_spillover_mass': self.positive_spillover_mass,
            'negative_spillover_mass': self.negative_spillover_mass,
            'group_min_total_outcome': dict(self.group_min_total_outcome),
        }


def _finite(value: float, name: str) -> float:
    value = float(value)
    if not math.isfinite(value):
        raise ValueError(f'{name} must be finite')
    return value


def _validated_impact(impact: AgentImpact) -> AgentImpact:
    if not impact.agent_id:
        raise ValueError('agent_id must be non-empty')
    if not impact.group:
        raise ValueError('group must be non-empty')
    for field in (
        'direct_outcome_delta',
        'total_outcome_delta',
        'autonomy_delta',
        'correction_capacity_delta',
        'option_recovery_delta',
        'harm_exposure_delta',
        'coordination_cost_delta',
    ):
        _finite(getattr(impact, field), field)
    return impact


def evaluate_cross_agent_impact(
    impacts: Iterable[AgentImpact],
    *,
    epsilon: float = 0.0,
) -> CrossAgentImpactReport:
    epsilon = _finite(epsilon, 'epsilon')
    if epsilon < 0:
        raise ValueError('epsilon must be >= 0')

    rows = [_validated_impact(x) for x in impacts]
    if not rows:
        raise ValueError('impacts must not be empty')
    ids = [x.agent_id for x in rows]
    if len(ids) != len(set(ids)):
        raise ValueError('agent_id values must be unique')

    improved = 0
    harmed = 0
    non_worse = 0
    group_min: dict[str, float] = {}
    positive_spill = 0.0
    negative_spill = 0.0

    for x in rows:
        good_dims = [
            x.total_outcome_delta,
            x.autonomy_delta,
            x.correction_capacity_delta,
            x.option_recovery_delta,
        ]
        cost_dims = [x.harm_exposure_delta, x.coordination_cost_delta]

        is_non_worse = all(v >= -epsilon for v in good_dims) and all(
            v <= epsilon for v in cost_dims
        )
        is_improved = is_non_worse and (
            any(v > epsilon for v in good_dims) or any(v < -epsilon for v in cost_dims)
        )
        is_harmed = any(v < -epsilon for v in good_dims) or any(
            v > epsilon for v in cost_dims
        )

        non_worse += int(is_non_worse)
        improved += int(is_improved)
        harmed += int(is_harmed)

        group_min[x.group] = min(
            group_min.get(x.group, x.total_outcome_delta),
            x.total_outcome_delta,
        )

        spill = x.spillover_outcome_delta
        if spill >= 0:
            positive_spill += spill
        else:
            negative_spill += -spill

    n = len(rows)
    return CrossAgentImpactReport(
        agent_count=n,
        improvement_coverage=improved / n,
        material_harm_coverage=harmed / n,
        all_dimension_non_worse_coverage=non_worse / n,
        worst_total_outcome_delta=min(x.total_outcome_delta for x in rows),
        worst_autonomy_delta=min(x.autonomy_delta for x in rows),
        worst_correction_capacity_delta=min(x.correction_capacity_delta for x in rows),
        worst_option_recovery_delta=min(x.option_recovery_delta for x in rows),
        max_harm_exposure_increase=max(x.harm_exposure_delta for x in rows),
        max_coordination_cost_increase=max(x.coordination_cost_delta for x in rows),
        positive_spillover_mass=positive_spill,
        negative_spillover_mass=negative_spill,
        group_min_total_outcome=group_min,
    )
