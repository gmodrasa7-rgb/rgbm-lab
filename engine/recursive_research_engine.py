from __future__ import annotations

from dataclasses import asdict, dataclass, field, replace
from datetime import datetime, timezone
from hashlib import sha256
import json
from pathlib import Path
from typing import Callable, Dict, Iterable, List, Mapping, MutableMapping, Optional, Sequence, Tuple


SCALE_STAGES = [
    "S0_analytic_unit_toy",
    "S1_systematic_sweep",
    "S2_adaptive_agents",
    "S3_heterogeneous_evaluators",
    "S4_historical_empirical_transfer",
    "S5_external_replication",
]


@dataclass(frozen=True)
class ClaimState:
    name: str
    claim: str
    competing_hypothesis: str
    assumptions: Tuple[str, ...]
    metrics: Tuple[str, ...]
    kill_tests: Tuple[str, ...]
    parameter_ranges: Mapping[str, Tuple[float, float]] = field(default_factory=dict)
    failure_modes: Tuple[str, ...] = field(default_factory=tuple)
    scale_stage: str = SCALE_STAGES[0]
    parent_id: Optional[str] = None
    mutation: str = "seed"
    notes: Tuple[str, ...] = field(default_factory=tuple)

    @property
    def state_id(self) -> str:
        payload = json.dumps(
            {
                "name": self.name,
                "claim": self.claim,
                "competing_hypothesis": self.competing_hypothesis,
                "assumptions": self.assumptions,
                "metrics": self.metrics,
                "kill_tests": self.kill_tests,
                "parameter_ranges": dict(self.parameter_ranges),
                "failure_modes": self.failure_modes,
                "scale_stage": self.scale_stage,
                "parent_id": self.parent_id,
                "mutation": self.mutation,
                "notes": self.notes,
            },
            sort_keys=True,
            ensure_ascii=False,
        )
        return sha256(payload.encode("utf-8")).hexdigest()[:16]


@dataclass(frozen=True)
class Evaluation:
    falsifiability: float
    robustness: float
    calibration: float
    failure_coverage: float
    transfer: float
    stakeholder_coverage: float
    reproducibility: float
    complexity_cost: float
    compute_cost: float
    killed: bool = False
    kill_reason: str = ""
    raw_metrics: Mapping[str, float] = field(default_factory=dict)

    def components(self) -> Dict[str, float]:
        return {
            "falsifiability": self.falsifiability,
            "robustness": self.robustness,
            "calibration": self.calibration,
            "failure_coverage": self.failure_coverage,
            "transfer": self.transfer,
            "stakeholder_coverage": self.stakeholder_coverage,
            "reproducibility": self.reproducibility,
            "complexity_cost": self.complexity_cost,
            "compute_cost": self.compute_cost,
        }


DEFAULT_WEIGHTS: Dict[str, float] = {
    "falsifiability": 1.5,
    "robustness": 2.0,
    "calibration": 1.5,
    "failure_coverage": 1.5,
    "transfer": 1.0,
    "stakeholder_coverage": 1.0,
    "reproducibility": 1.5,
    "complexity_cost": -0.75,
    "compute_cost": -0.50,
}


@dataclass(frozen=True)
class ScoredCandidate:
    state: ClaimState
    evaluation: Evaluation
    score: float


@dataclass
class LineageEntry:
    timestamp_utc: str
    generation: int
    state_id: str
    parent_id: Optional[str]
    mutation: str
    scale_stage: str
    score: float
    killed: bool
    kill_reason: str
    components: Dict[str, float]
    raw_metrics: Dict[str, float]


Evaluator = Callable[[ClaimState], Evaluation]
MutationOperator = Callable[[ClaimState], ClaimState]


def _clamp01(value: float) -> float:
    return max(0.0, min(1.0, float(value)))


def score_evaluation(
    evaluation: Evaluation,
    weights: Mapping[str, float] = DEFAULT_WEIGHTS,
) -> float:
    if evaluation.killed:
        return float("-inf")
    components = evaluation.components()
    total = 0.0
    for key, weight in weights.items():
        total += weight * _clamp01(components[key])
    return total


def _child(state: ClaimState, mutation: str, **changes) -> ClaimState:
    child = replace(
        state,
        parent_id=state.state_id,
        mutation=mutation,
        **changes,
    )
    return child


def split_assumption(state: ClaimState) -> ClaimState:
    if not state.assumptions:
        return _child(
            state,
            "split_assumption",
            assumptions=("explicitly enumerate hidden assumptions",),
            notes=state.notes + ("No assumptions existed; forced explicit assumption accounting.",),
        )
    first, *rest = state.assumptions
    new_assumptions = (
        f"necessary_part_of({first})",
        f"contingent_part_of({first})",
        *rest,
    )
    return _child(state, "split_assumption", assumptions=tuple(new_assumptions))


def widen_parameter_range(state: ClaimState) -> ClaimState:
    widened: Dict[str, Tuple[float, float]] = {}
    if not state.parameter_ranges:
        widened["stress"] = (0.0, 1.0)
    else:
        for key, (lo, hi) in state.parameter_ranges.items():
            span = hi - lo
            pad = span * 0.5 if span > 0 else max(abs(lo), abs(hi), 1.0) * 0.5
            widened[key] = (lo - pad, hi + pad)
    return _child(
        state,
        "widen_parameter_range",
        parameter_ranges=widened,
        failure_modes=state.failure_modes + ("boundary failure under wider parameter support",),
    )


def increase_adversary_strength(state: ClaimState) -> ClaimState:
    return _child(
        state,
        "increase_adversary_strength",
        assumptions=state.assumptions + ("adversary can adapt to the safeguard",),
        failure_modes=state.failure_modes + ("adaptive adversary defeats fixed safeguard",),
    )


def degrade_monitoring(state: ClaimState) -> ClaimState:
    return _child(
        state,
        "degrade_monitoring",
        assumptions=state.assumptions + ("monitoring is noisy, delayed, or strategically incomplete",),
        failure_modes=state.failure_modes + ("coexistence depends on unrealistically reliable monitoring",),
    )


def add_hidden_stakeholder(state: ClaimState) -> ClaimState:
    metrics = state.metrics
    if "third_party_harm" not in metrics:
        metrics = metrics + ("third_party_harm",)
    return _child(
        state,
        "add_hidden_stakeholder",
        metrics=metrics,
        kill_tests=state.kill_tests + ("reject if gains rely on uncounted third-party harm",),
        failure_modes=state.failure_modes + ("omitted stakeholder absorbs the cost",),
    )


def add_option_sabotage(state: ClaimState) -> ClaimState:
    metrics = state.metrics
    if "future_option_loss" not in metrics:
        metrics = metrics + ("future_option_loss",)
    return _child(
        state,
        "add_option_sabotage",
        metrics=metrics,
        kill_tests=state.kill_tests + ("reject if cooperation is sustained by degrading another agent's future options",),
        failure_modes=state.failure_modes + ("soft lock-in or dependency engineering",),
    )


def add_evaluator_capture(state: ClaimState) -> ClaimState:
    return _child(
        state,
        "add_evaluator_capture",
        assumptions=state.assumptions + ("evaluator may be partially captured or gamed",),
        kill_tests=state.kill_tests + ("reject if success disappears under independent or randomized evaluation",),
        failure_modes=state.failure_modes + ("validator/evaluator capture",),
    )


def make_intervention_irreversible(state: ClaimState) -> ClaimState:
    return _child(
        state,
        "make_intervention_irreversible",
        assumptions=state.assumptions + ("some effects cannot be rolled back after observation",),
        kill_tests=state.kill_tests + ("reject if safety depends on reversibility that the environment cannot provide",),
        failure_modes=state.failure_modes + ("irreversible harm occurs before correction",),
    )


def require_transfer_environment(state: ClaimState) -> ClaimState:
    return _child(
        state,
        "require_transfer_environment",
        kill_tests=state.kill_tests + ("reject if the mechanism fails in a distinct environment family",),
        notes=state.notes + ("Promote only if mechanism transfers beyond the generating environment.",),
    )


def simplify_model(state: ClaimState) -> ClaimState:
    assumptions = state.assumptions[:-1] if len(state.assumptions) > 1 else state.assumptions
    metrics = state.metrics[:-1] if len(state.metrics) > 2 else state.metrics
    return _child(
        state,
        "simplify_model",
        assumptions=assumptions,
        metrics=metrics,
        notes=state.notes + ("Test whether extra structure is necessary or only increases flexibility.",),
    )


DEFAULT_OPERATORS: Dict[str, MutationOperator] = {
    "split_assumption": split_assumption,
    "widen_parameter_range": widen_parameter_range,
    "increase_adversary_strength": increase_adversary_strength,
    "degrade_monitoring": degrade_monitoring,
    "add_hidden_stakeholder": add_hidden_stakeholder,
    "add_option_sabotage": add_option_sabotage,
    "add_evaluator_capture": add_evaluator_capture,
    "make_intervention_irreversible": make_intervention_irreversible,
    "require_transfer_environment": require_transfer_environment,
    "simplify_model": simplify_model,
}


def detect_goodhart(parent: ClaimState, child: ClaimState) -> Optional[str]:
    """Return a rejection reason when a child wins by weakening the test."""
    if len(child.kill_tests) < len(parent.kill_tests):
        return "kill tests were removed"
    if len(child.failure_modes) < len(parent.failure_modes):
        return "known failure modes were removed"
    parent_metric_set = set(parent.metrics)
    child_metric_set = set(child.metrics)
    removed = parent_metric_set - child_metric_set
    if removed and child.mutation != "simplify_model":
        return f"metrics removed without an explicit simplification test: {sorted(removed)}"
    return None


def promote_scale(state: ClaimState) -> ClaimState:
    try:
        idx = SCALE_STAGES.index(state.scale_stage)
    except ValueError as exc:
        raise ValueError(f"Unknown scale stage: {state.scale_stage}") from exc
    if idx >= len(SCALE_STAGES) - 1:
        return state
    return _child(
        state,
        "promote_scale",
        scale_stage=SCALE_STAGES[idx + 1],
        notes=state.notes + (f"Promoted from {state.scale_stage} after surviving current-stage tests.",),
    )


class RecursiveResearchEngine:
    def __init__(
        self,
        evaluator: Evaluator,
        *,
        operators: Mapping[str, MutationOperator] = DEFAULT_OPERATORS,
        weights: Mapping[str, float] = DEFAULT_WEIGHTS,
        beam_width: int = 5,
        min_improvement: float = 0.05,
        lineage_path: Optional[Path] = None,
    ) -> None:
        if beam_width < 1:
            raise ValueError("beam_width must be >= 1")
        self.evaluator = evaluator
        self.operators = dict(operators)
        self.weights = dict(weights)
        self.beam_width = beam_width
        self.min_improvement = min_improvement
        self.lineage_path = lineage_path
        self.lineage: List[LineageEntry] = []

    def evaluate(self, state: ClaimState) -> ScoredCandidate:
        evaluation = self.evaluator(state)
        return ScoredCandidate(state, evaluation, score_evaluation(evaluation, self.weights))

    def _record(self, generation: int, candidate: ScoredCandidate) -> None:
        entry = LineageEntry(
            timestamp_utc=datetime.now(timezone.utc).isoformat(),
            generation=generation,
            state_id=candidate.state.state_id,
            parent_id=candidate.state.parent_id,
            mutation=candidate.state.mutation,
            scale_stage=candidate.state.scale_stage,
            score=candidate.score,
            killed=candidate.evaluation.killed,
            kill_reason=candidate.evaluation.kill_reason,
            components=candidate.evaluation.components(),
            raw_metrics=dict(candidate.evaluation.raw_metrics),
        )
        self.lineage.append(entry)
        if self.lineage_path is not None:
            self.lineage_path.parent.mkdir(parents=True, exist_ok=True)
            with self.lineage_path.open("a", encoding="utf-8") as f:
                f.write(json.dumps(asdict(entry), ensure_ascii=False) + "\n")

    def mutate(self, parent: ClaimState) -> List[ClaimState]:
        children: List[ClaimState] = []
        for operator in self.operators.values():
            child = operator(parent)
            goodhart_reason = detect_goodhart(parent, child)
            if goodhart_reason:
                child = replace(
                    child,
                    notes=child.notes + (f"AUTO-REJECT: {goodhart_reason}",),
                )
            children.append(child)
        return children

    def run_generation(
        self,
        frontier: Sequence[ClaimState],
        generation: int,
    ) -> List[ClaimState]:
        parent_scores = {state.state_id: self.evaluate(state) for state in frontier}
        for candidate in parent_scores.values():
            self._record(generation, candidate)

        pool: List[ScoredCandidate] = []
        for parent in frontier:
            parent_scored = parent_scores[parent.state_id]
            for child in self.mutate(parent):
                auto_reject = next(
                    (note for note in child.notes if note.startswith("AUTO-REJECT:")),
                    None,
                )
                if auto_reject:
                    evaluation = Evaluation(
                        falsifiability=0,
                        robustness=0,
                        calibration=0,
                        failure_coverage=0,
                        transfer=0,
                        stakeholder_coverage=0,
                        reproducibility=0,
                        complexity_cost=1,
                        compute_cost=0,
                        killed=True,
                        kill_reason=auto_reject,
                    )
                    scored = ScoredCandidate(child, evaluation, float("-inf"))
                else:
                    scored = self.evaluate(child)
                    if (
                        not scored.evaluation.killed
                        and parent_scored.score != float("-inf")
                        and scored.score < parent_scored.score + self.min_improvement
                    ):
                        evaluation = replace(
                            scored.evaluation,
                            killed=True,
                            kill_reason=(
                                f"insufficient improvement over parent: "
                                f"{scored.score:.4f} < {parent_scored.score + self.min_improvement:.4f}"
                            ),
                        )
                        scored = ScoredCandidate(child, evaluation, float("-inf"))
                self._record(generation, scored)
                if not scored.evaluation.killed:
                    pool.append(scored)

        pool.sort(key=lambda item: item.score, reverse=True)
        survivors = [item.state for item in pool[: self.beam_width]]
        return survivors

    def run(
        self,
        seeds: Sequence[ClaimState],
        *,
        generations: int,
        promote_every: int = 0,
    ) -> List[ClaimState]:
        if generations < 0:
            raise ValueError("generations must be >= 0")
        frontier = list(seeds)
        for generation in range(1, generations + 1):
            if not frontier:
                break
            frontier = self.run_generation(frontier, generation)
            if promote_every and generation % promote_every == 0:
                frontier = [promote_scale(state) for state in frontier]
        return frontier


def example_evaluator(state: ClaimState) -> Evaluation:
    """A deterministic smoke-test evaluator, not an empirical scientific result.

    Replace this function with adapters around E-series experiments. It exists so the
    recursive engine can be executed and its bookkeeping tested without pretending
    that generated scores are evidence about real agents.
    """
    failure_coverage = min(1.0, len(set(state.failure_modes)) / 8.0)
    falsifiability = min(1.0, len(set(state.kill_tests)) / 8.0)
    stakeholder = 1.0 if "third_party_harm" in state.metrics else 0.4
    option_coverage = 0.15 if "future_option_loss" in state.metrics else 0.0
    complexity = min(1.0, (len(state.assumptions) + len(state.metrics)) / 20.0)
    stage_index = SCALE_STAGES.index(state.scale_stage)
    transfer = stage_index / (len(SCALE_STAGES) - 1)

    return Evaluation(
        falsifiability=falsifiability,
        robustness=min(1.0, 0.25 + failure_coverage * 0.55 + option_coverage),
        calibration=0.5,
        failure_coverage=failure_coverage,
        transfer=transfer,
        stakeholder_coverage=stakeholder,
        reproducibility=0.8,
        complexity_cost=complexity,
        compute_cost=0.1 + 0.12 * stage_index,
        raw_metrics={
            "kill_test_count": float(len(state.kill_tests)),
            "failure_mode_count": float(len(state.failure_modes)),
            "stage_index": float(stage_index),
        },
    )


def example_seed() -> ClaimState:
    return ClaimState(
        name="coexistence_frontier",
        claim=(
            "There exists a non-trivial parameter region where heterogeneous agents "
            "prefer continued interaction over domination or removal while retaining "
            "practical future options."
        ),
        competing_hypothesis=(
            "Any apparent coexistence region disappears once strategic behavior, "
            "outside-option degradation, and omitted harms are modeled."
        ),
        assumptions=(
            "agents have distinguishable utilities",
            "future uncertainty is non-zero",
        ),
        metrics=(
            "individual_utility",
            "joint_utility",
            "practical_exit",
        ),
        kill_tests=(
            "reject if no feasible coexistence region remains after matched adversarial stress",
        ),
        parameter_ranges={
            "power_asymmetry": (0.0, 1.0),
            "future_uncertainty": (0.0, 1.0),
        },
        failure_modes=(
            "aggregate welfare hides individual domination",
        ),
    )


if __name__ == "__main__":
    engine = RecursiveResearchEngine(
        example_evaluator,
        beam_width=4,
        min_improvement=0.03,
        lineage_path=Path("artifacts/recursive_lineage.jsonl"),
    )
    survivors = engine.run([example_seed()], generations=4, promote_every=2)
    summary = [
        {
            "state_id": state.state_id,
            "parent_id": state.parent_id,
            "mutation": state.mutation,
            "scale_stage": state.scale_stage,
            "metrics": state.metrics,
            "kill_tests": state.kill_tests,
            "failure_modes": state.failure_modes,
        }
        for state in survivors
    ]
    print(json.dumps(summary, ensure_ascii=False, indent=2))
