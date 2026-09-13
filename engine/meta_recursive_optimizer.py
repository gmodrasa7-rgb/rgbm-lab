from __future__ import annotations

from dataclasses import dataclass, field, replace
from hashlib import sha256
import json
from typing import Callable, Dict, Iterable, List, Mapping, Optional, Sequence, Tuple


@dataclass(frozen=True)
class SearchPolicy:
    """Versioned research-search policy.

    This policy is itself a falsifiable candidate. It controls how aggressively the
    lower-level recursive engine explores, which falsification operators it favors,
    and when it promotes a claim to a more expensive scale stage.

    ``tuned_on_ids`` records benchmark/scenario identifiers used to tune this policy
    or its declared parent lineage. Held-out evaluation must not reuse them.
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


def _clamp01(x: float) -> float:
    return max(0.0, min(1.0, float(x)))


def score_meta(e: MetaEvaluation, weights: Mapping[str, float] = META_WEIGHTS) -> float:
    if e.killed:
        return float("-inf")
    values = {
        "heldout_robustness": e.heldout_robustness,
        "counterexample_discovery": e.counterexample_discovery,
        "calibration": e.calibration,
        "transfer": e.transfer,
        "lineage_diversity": e.lineage_diversity,
        "reproducibility": e.reproducibility,
        "complexity_cost": e.complexity_cost,
        "compute_cost": e.compute_cost,
        "leakage_penalty": e.leakage_penalty,
    }
    return sum(weights[k] * _clamp01(values[k]) for k in weights)


def _child(policy: SearchPolicy, mutation: str, **changes) -> SearchPolicy:
    return replace(
        policy,
        parent_id=policy.policy_id,
        mutation=mutation,
        **changes,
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
    candidates = [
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
    return candidates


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
    """Reference meta-level failure rules.

    A search policy should be killed even if its aggregate score is high when it
    leaks evaluation data, loses reproducibility, or spends more complexity/compute
    without producing held-out robustness or counterexamples.
    """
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

    The optimizer enforces two non-negotiable evaluation rules itself instead of
    merely documenting them for callers:
    1. benchmark identifiers used for tuning may not reappear in held-out scoring;
    2. meta-level kill conditions are causally coupled to candidate acceptance.

    Callers should still rotate truly external held-out suites across generations.
    """

    def __init__(
        self,
        evaluator: PolicyEvaluator,
        *,
        beam_width: int = 4,
        min_meta_improvement: float = 0.03,
        weights: Mapping[str, float] = META_WEIGHTS,
    ) -> None:
        self.evaluator = evaluator
        self.beam_width = beam_width
        self.min_meta_improvement = min_meta_improvement
        self.weights = dict(weights)
        self.history: List[MetaCandidate] = []

    def evaluate(self, policy: SearchPolicy, heldout_ids: Sequence[str]) -> MetaCandidate:
        heldout_set = {str(x) for x in heldout_ids}
        tuned_set = {str(x) for x in policy.tuned_on_ids}
        overlap = sorted(heldout_set & tuned_set)

        evaluation = self.evaluator(policy, heldout_ids)
        if overlap:
            evaluation = replace(
                evaluation,
                leakage_penalty=max(1.0, float(evaluation.leakage_penalty)),
                killed=True,
                kill_reason=f"held-out benchmark leakage: {overlap}",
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
        heldout_ids: Sequence[str],
    ) -> List[SearchPolicy]:
        parent_scores = {
            policy.policy_id: self.evaluate(policy, heldout_ids) for policy in frontier
        }
        pool: List[MetaCandidate] = []

        for parent in frontier:
            parent_scored = parent_scores[parent.policy_id]
            for child in self.mutate(parent):
                scored = self.evaluate(child, heldout_ids)
                if scored.evaluation.killed:
                    continue
                if parent_scored.score == float("-inf"):
                    pool.append(scored)
                    continue
                if scored.score >= parent_scored.score + self.min_meta_improvement:
                    pool.append(scored)

        pool.sort(key=lambda item: item.score, reverse=True)
        return [item.policy for item in pool[: self.beam_width]]

    def run(
        self,
        seeds: Sequence[SearchPolicy],
        heldout_schedule: Sequence[Sequence[str]],
    ) -> List[SearchPolicy]:
        frontier = list(seeds)
        for heldout_ids in heldout_schedule:
            if not frontier:
                break
            frontier = self.run_generation(frontier, heldout_ids)
        return frontier


def default_policy(operator_names: Iterable[str]) -> SearchPolicy:
    return SearchPolicy(operator_weights={name: 1.0 for name in operator_names})
