from __future__ import annotations

from dataclasses import dataclass, field, replace
from hashlib import sha256
import json
import math
from typing import Callable, Dict, Iterable, List, Mapping, Optional, Sequence, Tuple

from engine.benchmark_registry import (
    BenchmarkPartition,
    BenchmarkRegistry,
    BenchmarkRegistryError,
    validate_registry,
)


@dataclass(frozen=True)
class SearchPolicy:
    """Versioned research-search policy.

    ``tuned_on_ids`` contains every benchmark/scenario identifier that has influenced
    selection of this policy lineage. A set may be called held-out only until it is
    used to choose among candidate policies; after selection it becomes tuning
    history for the survivor and may not be reused as future held-out evidence.
    """

    operator_weights: Mapping[str, float]
    beam_width: int = 5
    min_improvement: float = 0.05
    promotion_interval: int = 2
    exploration_ratio: float = 0.25
    complexity_budget: float = 1.0
    compute_budget: float = 1.0
    tuned_on_ids: Tuple[str, ...] = field(default_factory=tuple)
    parent_id: Optional[str] = None
    mutation: str = "seed_policy"

    @property
    def policy_id(self) -> str:
        payload = json.dumps(
            {
                "operator_weights": dict(sorted(self.operator_weights.items())),
                "beam_width": self.beam_width,
                "min_improvement": self.min_improvement,
                "promotion_interval": self.promotion_interval,
                "exploration_ratio": self.exploration_ratio,
                "complexity_budget": self.complexity_budget,
                "compute_budget": self.compute_budget,
                "tuned_on_ids": self.tuned_on_ids,
                "parent_id": self.parent_id,
                "mutation": self.mutation,
            },
            sort_keys=True,
        )
        return sha256(payload.encode("utf-8")).hexdigest()[:16]


@dataclass(frozen=True)
class MetaEvaluation:
    heldout_robustness: float
    counterexample_discovery: float
    calibration: float
    transfer: float
    lineage_diversity: float
    reproducibility: float
    complexity_cost: float
    compute_cost: float
    leakage_penalty: float = 0.0
    killed: bool = False
    kill_reason: str = ""
    details: Mapping[str, float] = field(default_factory=dict)


@dataclass(frozen=True)
class MetaCandidate:
    policy: SearchPolicy
    evaluation: MetaEvaluation
    score: float


META_WEIGHTS: Dict[str, float] = {
    "heldout_robustness": 2.0,
    "counterexample_discovery": 2.0,
    "calibration": 1.5,
    "transfer": 1.5,
    "lineage_diversity": 0.75,
    "reproducibility": 1.5,
    "complexity_cost": -0.75,
    "compute_cost": -0.75,
    "leakage_penalty": -2.0,
}

META_UNIT_INTERVAL_FIELDS: Tuple[str, ...] = tuple(META_WEIGHTS)


class MetaEvaluationValidationError(ValueError):
    pass


def _validate_meta_evaluation(e: MetaEvaluation) -> None:
    for name in META_UNIT_INTERVAL_FIELDS:
        value = float(getattr(e, name))
        if not math.isfinite(value):
            raise MetaEvaluationValidationError(f"{name} must be finite, got {value!r}")
        if not 0.0 <= value <= 1.0:
            raise MetaEvaluationValidationError(
                f"{name} must be in [0, 1]; silent clamping is forbidden, got {value}"
            )


def score_meta(e: MetaEvaluation, weights: Mapping[str, float] = META_WEIGHTS) -> float:
    _validate_meta_evaluation(e)
    if e.killed:
        return float("-inf")

    unknown = sorted(set(weights) - set(META_UNIT_INTERVAL_FIELDS))
    if unknown:
        raise MetaEvaluationValidationError(f"unknown meta weight keys: {unknown}")

    for key, weight in weights.items():
        value = float(weight)
        if not math.isfinite(value):
            raise MetaEvaluationValidationError(
                f"weight {key} must be finite, got {value!r}"
            )

    values = {name: float(getattr(e, name)) for name in META_UNIT_INTERVAL_FIELDS}
    return sum(float(weights[k]) * values[k] for k in weights)


def _child(policy: SearchPolicy, mutation: str, **changes) -> SearchPolicy:
    return replace(
        policy,
        parent_id=policy.policy_id,
        mutation=mutation,
        **changes,
    )


def _mark_selection_influence(policy: SearchPolicy, evaluation_ids: Sequence[str]) -> SearchPolicy:
    """Turn a selected candidate's evaluation set into explicit tuning lineage."""
    merged = tuple(sorted(set(policy.tuned_on_ids) | {str(x) for x in evaluation_ids}))
    if merged == policy.tuned_on_ids:
        return policy
    return replace(
        policy,
        tuned_on_ids=merged,
        parent_id=policy.policy_id,
        mutation=f"{policy.mutation}|selected_on_evaluation_set",
    )


def mutate_operator_portfolio(policy: SearchPolicy) -> List[SearchPolicy]:
    children: List[SearchPolicy] = []
    names = sorted(policy.operator_weights)
    for name in names:
        current = float(policy.operator_weights[name])
        for direction, delta in (("up", 0.20), ("down", -0.20)):
            weights = dict(policy.operator_weights)
            weights[name] = max(0.0, min(2.0, current + delta))
            children.append(
                _child(policy, f"operator_{direction}:{name}", operator_weights=weights)
            )
    return children


def mutate_search_geometry(policy: SearchPolicy) -> List[SearchPolicy]:
    return [
        _child(policy, "beam_wider", beam_width=min(64, policy.beam_width + 2)),
        _child(policy, "beam_narrower", beam_width=max(1, policy.beam_width - 1)),
        _child(
            policy,
            "lower_improvement_threshold",
            min_improvement=max(0.0, policy.min_improvement * 0.75),
        ),
        _child(
            policy,
            "raise_improvement_threshold",
            min_improvement=min(1.0, policy.min_improvement * 1.25 + 0.005),
        ),
        _child(
            policy,
            "more_exploration",
            exploration_ratio=min(0.95, policy.exploration_ratio + 0.10),
        ),
        _child(
            policy,
            "less_exploration",
            exploration_ratio=max(0.0, policy.exploration_ratio - 0.10),
        ),
    ]


def mutate_scale_scheduler(policy: SearchPolicy) -> List[SearchPolicy]:
    return [
        _child(
            policy,
            "promote_slower",
            promotion_interval=min(20, policy.promotion_interval + 1),
        ),
        _child(
            policy,
            "promote_faster",
            promotion_interval=max(1, policy.promotion_interval - 1),
        ),
        _child(
            policy,
            "increase_compute_budget",
            compute_budget=min(10.0, policy.compute_budget * 1.5),
        ),
        _child(
            policy,
            "decrease_compute_budget",
            compute_budget=max(0.1, policy.compute_budget / 1.5),
        ),
        _child(
            policy,
            "increase_complexity_budget",
            complexity_budget=min(10.0, policy.complexity_budget * 1.5),
        ),
        _child(
            policy,
            "decrease_complexity_budget",
            complexity_budget=max(0.1, policy.complexity_budget / 1.5),
        ),
    ]


PolicyEvaluator = Callable[[SearchPolicy, Sequence[str]], MetaEvaluation]


def meta_kill_conditions(e: MetaEvaluation) -> Tuple[bool, str]:
    """Reference meta-level failure rules."""
    _validate_meta_evaluation(e)
    if e.leakage_penalty >= 0.25:
        return True, "evaluation leakage / train-on-test behavior"
    if e.reproducibility < 0.30:
        return True, "research policy is not reproducible"
    if e.compute_cost > 0.85 and e.heldout_robustness < 0.40:
        return True, "scale-up consumes compute without held-out robustness"
    if e.complexity_cost > 0.85 and e.counterexample_discovery < 0.30:
        return True, "complexity increased without discovering stronger counterexamples"
    return False, ""


class MetaRecursiveOptimizer:
    """Evolves the research procedure while keeping evaluation outside the procedure.

    A generation-level evaluation set is used to select candidates, so it is only
    *temporarily* held out. Once it influences selection, its identifiers are written
    into the surviving policy's ``tuned_on_ids``. A later untouched validation or
    external-replication partition must use different case/lineage identifiers.
    """

    def __init__(
        self,
        evaluator: PolicyEvaluator,
        *,
        benchmark_registry: BenchmarkRegistry,
        beam_width: int = 4,
        min_meta_improvement: float = 0.03,
        weights: Mapping[str, float] = META_WEIGHTS,
    ) -> None:
        validate_registry(benchmark_registry)
        self.evaluator = evaluator
        self.benchmark_registry = benchmark_registry
        self._benchmark_by_id = dict(benchmark_registry.by_id())
        self.beam_width = beam_width
        self.min_meta_improvement = min_meta_improvement
        self.weights = dict(weights)
        self.history: List[MetaCandidate] = []

    def _registered_ids(
        self,
        ids: Sequence[str],
        *,
        partition: BenchmarkPartition,
    ) -> Tuple[str, ...]:
        normalized = tuple(str(x) for x in ids)
        if not normalized:
            raise BenchmarkRegistryError("evaluation benchmark ids must not be empty")
        if len(normalized) != len(set(normalized)):
            raise BenchmarkRegistryError("evaluation benchmark ids must be unique")

        unknown = [case_id for case_id in normalized if case_id not in self._benchmark_by_id]
        if unknown:
            raise BenchmarkRegistryError(
                f"unregistered benchmark ids: {sorted(unknown)}"
            )

        wrong_partition = [
            case_id
            for case_id in normalized
            if self._benchmark_by_id[case_id].partition != partition
        ]
        if wrong_partition:
            raise BenchmarkRegistryError(
                f"benchmark ids are not in required partition {partition.value}: "
                f"{sorted(wrong_partition)}"
            )
        return normalized

    def _validate_policy_tuning_history(self, policy: SearchPolicy) -> Tuple[str, ...]:
        tuned_ids = tuple(str(x) for x in policy.tuned_on_ids)
        if len(tuned_ids) != len(set(tuned_ids)):
            raise BenchmarkRegistryError("policy tuned_on_ids must be unique")

        unknown = [case_id for case_id in tuned_ids if case_id not in self._benchmark_by_id]
        if unknown:
            raise BenchmarkRegistryError(
                f"policy references unregistered tuning ids: {sorted(unknown)}"
            )

        invalid = [
            case_id
            for case_id in tuned_ids
            if self._benchmark_by_id[case_id].partition
            not in {BenchmarkPartition.PROPOSAL, BenchmarkPartition.TUNING}
        ]
        if invalid:
            raise BenchmarkRegistryError(
                "policy tuning history may contain only proposal/tuning cases: "
                f"{sorted(invalid)}"
            )
        return tuned_ids

    def evaluate(
        self,
        policy: SearchPolicy,
        evaluation_ids: Sequence[str],
        *,
        partition: BenchmarkPartition = BenchmarkPartition.TUNING,
    ) -> MetaCandidate:
        evaluation_ids = self._registered_ids(
            evaluation_ids,
            partition=partition,
        )
        tuned_ids = self._validate_policy_tuning_history(policy)

        tuned_set = set(tuned_ids)
        evaluation_set = set(evaluation_ids)
        overlap_ids = sorted(evaluation_set & tuned_set)

        tuned_lineages = {
            self._benchmark_by_id[case_id].lineage_id for case_id in tuned_ids
        }
        evaluation_lineages = {
            self._benchmark_by_id[case_id].lineage_id for case_id in evaluation_ids
        }
        overlap_lineages = sorted(tuned_lineages & evaluation_lineages)

        evaluation = self.evaluator(policy, evaluation_ids)
        _validate_meta_evaluation(evaluation)
        if overlap_ids or overlap_lineages:
            reasons = []
            if overlap_ids:
                reasons.append(f"case_ids={overlap_ids}")
            if overlap_lineages:
                reasons.append(f"lineages={overlap_lineages}")
            evaluation = replace(
                evaluation,
                leakage_penalty=1.0,
                killed=True,
                kill_reason="benchmark leakage: " + ", ".join(reasons),
            )
        elif not evaluation.killed:
            should_kill, reason = meta_kill_conditions(evaluation)
            if should_kill:
                evaluation = replace(evaluation, killed=True, kill_reason=reason)

        candidate = MetaCandidate(policy, evaluation, score_meta(evaluation, self.weights))
        self.history.append(candidate)
        return candidate

    def mutate(self, policy: SearchPolicy) -> List[SearchPolicy]:
        return (
            mutate_operator_portfolio(policy)
            + mutate_search_geometry(policy)
            + mutate_scale_scheduler(policy)
        )

    def run_generation(
        self,
        frontier: Sequence[SearchPolicy],
        tuning_ids: Sequence[str],
    ) -> List[SearchPolicy]:
        evaluation_ids = self._registered_ids(
            tuning_ids,
            partition=BenchmarkPartition.TUNING,
        )
        parent_scores = {
            policy.policy_id: self.evaluate(
                policy,
                evaluation_ids,
                partition=BenchmarkPartition.TUNING,
            )
            for policy in frontier
        }
        pool: List[MetaCandidate] = []

        for parent in frontier:
            parent_scored = parent_scores[parent.policy_id]
            for child in self.mutate(parent):
                scored = self.evaluate(
                    child,
                    evaluation_ids,
                    partition=BenchmarkPartition.TUNING,
                )
                if scored.evaluation.killed:
                    continue
                if parent_scored.score == float("-inf"):
                    pool.append(scored)
                    continue
                if scored.score >= parent_scored.score + self.min_meta_improvement:
                    pool.append(scored)

        pool.sort(key=lambda item: item.score, reverse=True)
        selected = pool[: self.beam_width]
        return [_mark_selection_influence(item.policy, evaluation_ids) for item in selected]

    def run(
        self,
        seeds: Sequence[SearchPolicy],
        tuning_schedule: Sequence[Sequence[str]],
    ) -> List[SearchPolicy]:
        frontier = list(seeds)
        for tuning_ids in tuning_schedule:
            if not frontier:
                break
            frontier = self.run_generation(frontier, tuning_ids)
        return frontier


def default_policy(operator_names: Iterable[str]) -> SearchPolicy:
    return SearchPolicy(operator_weights={name: 1.0 for name in operator_names})
