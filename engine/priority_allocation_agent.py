from __future__ import annotations

from dataclasses import dataclass, field, replace
from datetime import datetime, timezone
from hashlib import sha256
import json
import math
from typing import Callable, Dict, Iterable, List, Mapping, Optional, Sequence, Tuple


@dataclass(frozen=True)
class PriorityTrack:
    rank: int
    key: str
    title: str
    objective: str
    evidence: Tuple[str, ...] = field(default_factory=tuple)
    blockers: Tuple[str, ...] = field(default_factory=tuple)
    dependencies: Tuple[str, ...] = field(default_factory=tuple)
    metrics: Tuple[str, ...] = field(default_factory=tuple)
    kill_tests: Tuple[str, ...] = field(default_factory=tuple)
    resource_need: float = 0.0
    expected_information_gain: float = 0.0
    expected_survival_value: float = 0.0
    expected_transfer_value: float = 0.0
    urgency: float = 0.0
    uncertainty: float = 1.0
    status: str = "open"
    parent_id: Optional[str] = None
    revision_reason: str = "seed"

    @property
    def track_id(self) -> str:
        payload = json.dumps(
            {
                "rank": self.rank,
                "key": self.key,
                "title": self.title,
                "objective": self.objective,
                "evidence": self.evidence,
                "blockers": self.blockers,
                "dependencies": self.dependencies,
                "metrics": self.metrics,
                "kill_tests": self.kill_tests,
                "resource_need": self.resource_need,
                "expected_information_gain": self.expected_information_gain,
                "expected_survival_value": self.expected_survival_value,
                "expected_transfer_value": self.expected_transfer_value,
                "urgency": self.urgency,
                "uncertainty": self.uncertainty,
                "status": self.status,
                "parent_id": self.parent_id,
                "revision_reason": self.revision_reason,
            },
            ensure_ascii=False,
            sort_keys=True,
        )
        return sha256(payload.encode("utf-8")).hexdigest()[:16]


@dataclass(frozen=True)
class TrackEvaluation:
    information_gain: float
    survival_value: float
    falsifiability: float
    transfer_value: float
    urgency: float
    leverage_on_other_tracks: float
    evidence_quality: float
    reproducibility: float
    resource_cost: float
    coordination_cost: float
    risk_of_lock_in: float
    killed: bool = False
    kill_reason: str = ""
    raw_metrics: Mapping[str, float] = field(default_factory=dict)


@dataclass(frozen=True)
class Intervention:
    target_key: str
    action: str
    rationale: str
    expected_gain: float
    expected_cost: float
    dependencies: Tuple[str, ...] = field(default_factory=tuple)
    reversible: bool = True
    evidence_required: Tuple[str, ...] = field(default_factory=tuple)


@dataclass(frozen=True)
class AllocationDecision:
    timestamp_utc: str
    ordered_keys: Tuple[str, ...]
    scores: Mapping[str, float]
    resource_allocation: Mapping[str, float]
    interventions: Tuple[Intervention, ...]
    bottlenecks: Tuple[str, ...]
    cross_track_conflicts: Tuple[str, ...]
    notes: Tuple[str, ...] = field(default_factory=tuple)


TrackEvaluator = Callable[[PriorityTrack, Sequence[PriorityTrack]], TrackEvaluation]
InterventionGenerator = Callable[[PriorityTrack, TrackEvaluation, Sequence[PriorityTrack]], Sequence[Intervention]]


DEFAULT_WEIGHTS: Dict[str, float] = {
    "information_gain": 1.7,
    "survival_value": 2.0,
    "falsifiability": 1.6,
    "transfer_value": 1.2,
    "urgency": 1.5,
    "leverage_on_other_tracks": 2.2,
    "evidence_quality": 1.4,
    "reproducibility": 1.3,
    "resource_cost": -1.0,
    "coordination_cost": -0.6,
    "risk_of_lock_in": -1.5,
}
TRACK_EVALUATION_FIELDS: Tuple[str, ...] = tuple(DEFAULT_WEIGHTS)


class TrackEvaluationValidationError(ValueError):
    pass


class DependencyCycleError(ValueError):
    pass


def _validate_track_evaluation(e: TrackEvaluation) -> None:
    for name in TRACK_EVALUATION_FIELDS:
        value = float(getattr(e, name))
        if not math.isfinite(value):
            raise TrackEvaluationValidationError(f"{name} must be finite, got {value!r}")
        if not 0.0 <= value <= 1.0:
            raise TrackEvaluationValidationError(
                f"{name} must be in [0, 1]; silent clamping is forbidden, got {value}"
            )


def _validate_intervention(intervention: Intervention) -> None:
    if not isinstance(intervention.target_key, str) or not intervention.target_key.strip():
        raise ValueError("intervention target_key must be non-empty")
    if not isinstance(intervention.action, str) or not intervention.action.strip():
        raise ValueError("intervention action must be non-empty")
    for name in ("expected_gain", "expected_cost"):
        value = float(getattr(intervention, name))
        if not math.isfinite(value) or value < 0.0:
            raise ValueError(f"intervention {name} must be finite and non-negative")
    if not isinstance(intervention.reversible, bool):
        raise ValueError("intervention reversible must be boolean")


def score_track(e: TrackEvaluation, weights: Mapping[str, float] = DEFAULT_WEIGHTS) -> float:
    _validate_track_evaluation(e)
    if e.killed:
        return float("-inf")
    unknown = sorted(set(weights) - set(TRACK_EVALUATION_FIELDS))
    if unknown:
        raise ValueError(f"unknown track-score weight keys: {unknown}")
    for key, weight in weights.items():
        if not math.isfinite(float(weight)):
            raise ValueError(f"weight {key} must be finite")
    return sum(float(weights[k]) * float(getattr(e, k)) for k in weights)


def dependency_depth(
    track: PriorityTrack,
    by_key: Mapping[str, PriorityTrack],
    seen: Optional[set[str]] = None,
) -> int:
    seen = set() if seen is None else set(seen)
    if track.key in seen:
        raise DependencyCycleError(
            f"dependency cycle encountered while computing depth at {track.key}"
        )
    seen.add(track.key)
    depths = []
    for dep in track.dependencies:
        if dep in by_key:
            depths.append(1 + dependency_depth(by_key[dep], by_key, seen))
    return max(depths, default=0)


def detect_dependency_cycles(tracks: Sequence[PriorityTrack]) -> List[str]:
    by_key = {t.key: t for t in tracks}
    visiting: set[str] = set()
    visited: set[str] = set()
    cycles: List[str] = []

    def dfs(key: str, path: List[str]) -> None:
        if key in visiting:
            try:
                start = path.index(key)
            except ValueError:
                start = 0
            cycles.append(" -> ".join(path[start:] + [key]))
            return
        if key in visited or key not in by_key:
            return
        visiting.add(key)
        path.append(key)
        for dep in by_key[key].dependencies:
            dfs(dep, path)
        path.pop()
        visiting.remove(key)
        visited.add(key)

    for key in by_key:
        dfs(key, [])
    return cycles


def validate_dependency_graph(tracks: Sequence[PriorityTrack]) -> None:
    cycles = detect_dependency_cycles(tracks)
    if cycles:
        raise DependencyCycleError(
            "dependency cycles block ranking/allocation: " + "; ".join(cycles)
        )


def dependency_readiness(
    track: PriorityTrack,
    evaluations: Mapping[str, TrackEvaluation],
) -> float:
    """Return a conservative [0,1] readiness floor for all declared dependencies."""
    if not track.dependencies:
        return 1.0

    readiness: List[float] = []
    for dep in track.dependencies:
        dep_eval = evaluations.get(dep)
        if dep_eval is None or dep_eval.killed:
            readiness.append(0.0)
            continue
        _validate_track_evaluation(dep_eval)
        readiness.append(min(dep_eval.evidence_quality, dep_eval.reproducibility))

    return min(readiness, default=1.0)


def normalize_allocations(raw: Mapping[str, float], total_budget: float) -> Dict[str, float]:
    total = float(total_budget)
    if not math.isfinite(total) or total < 0.0:
        raise ValueError("total_budget must be finite and non-negative")
    positive: Dict[str, float] = {}
    for key, raw_value in raw.items():
        value = float(raw_value)
        if not math.isfinite(value) or value < 0.0:
            raise ValueError(f"allocation weight for {key} must be finite and non-negative")
        positive[key] = value
    denom = sum(positive.values())
    if denom <= 0:
        n = len(positive)
        return {k: (total / n if n else 0.0) for k in positive}
    return {k: total * v / denom for k, v in positive.items()}


class PriorityImprovementAgent:
    """Low-level allocation mechanism used beneath constitutional governance.

    This class can rank and allocate arbitrary tracks and therefore is not, by
    itself, authorized to override Project Intersection's P1>P2>P3 lock. Production
    Project Intersection cycles should route through ConstitutionalAllocationController
    while that lock is active.
    """

    def __init__(
        self,
        evaluator: TrackEvaluator,
        intervention_generator: InterventionGenerator,
        *,
        weights: Mapping[str, float] = DEFAULT_WEIGHTS,
        reserve_fraction: float = 0.10,
        min_track_allocation: float = 0.0,
    ) -> None:
        reserve = float(reserve_fraction)
        minimum = float(min_track_allocation)
        if not math.isfinite(reserve) or not 0.0 <= reserve < 1.0:
            raise ValueError("reserve_fraction must be finite and in [0, 1)")
        if not math.isfinite(minimum) or minimum < 0.0:
            raise ValueError("min_track_allocation must be finite and non-negative")
        unknown = sorted(set(weights) - set(TRACK_EVALUATION_FIELDS))
        if unknown:
            raise ValueError(f"unknown track-score weight keys: {unknown}")
        if any(not math.isfinite(float(v)) for v in weights.values()):
            raise ValueError("all track-score weights must be finite")
        self.evaluator = evaluator
        self.intervention_generator = intervention_generator
        self.weights = dict(weights)
        self.reserve_fraction = reserve
        # This is an actual minimum amount in the same units as total_budget, not a
        # pre-normalization pseudo-floor.
        self.min_track_allocation = minimum
        self.history: List[AllocationDecision] = []

    def evaluate_all(self, tracks: Sequence[PriorityTrack]) -> Dict[str, TrackEvaluation]:
        keys = [track.key for track in tracks]
        if len(keys) != len(set(keys)):
            raise ValueError("priority track keys must be unique")
        evaluations: Dict[str, TrackEvaluation] = {}
        for track in tracks:
            evaluation = self.evaluator(track, tracks)
            _validate_track_evaluation(evaluation)
            evaluations[track.key] = evaluation
        return evaluations

    def rank(self, tracks: Sequence[PriorityTrack], evaluations: Mapping[str, TrackEvaluation]) -> List[PriorityTrack]:
        scored = [(score_track(evaluations[t.key], self.weights), t) for t in tracks]
        scored.sort(key=lambda pair: pair[0], reverse=True)
        return [t for _, t in scored]

    def find_bottlenecks(self, tracks: Sequence[PriorityTrack], evaluations: Mapping[str, TrackEvaluation]) -> List[str]:
        by_key = {t.key: t for t in tracks}
        bottlenecks: List[str] = []
        for track in tracks:
            e = evaluations[track.key]
            _validate_track_evaluation(e)
            if e.killed:
                bottlenecks.append(f"{track.key}: killed - {e.kill_reason}")
                continue
            missing_deps = [d for d in track.dependencies if d not in by_key]
            if missing_deps:
                bottlenecks.append(f"{track.key}: missing dependencies {missing_deps}")
            if e.evidence_quality < 0.35:
                bottlenecks.append(f"{track.key}: weak evidence quality")
            if e.reproducibility < 0.35:
                bottlenecks.append(f"{track.key}: weak reproducibility")
            if e.risk_of_lock_in > 0.70:
                bottlenecks.append(f"{track.key}: high lock-in risk")
            if e.resource_cost > 0.80 and e.information_gain < 0.35:
                bottlenecks.append(f"{track.key}: expensive with low information gain")
        for cycle in detect_dependency_cycles(tracks):
            bottlenecks.append(f"dependency cycle: {cycle}")
        return bottlenecks

    def find_conflicts(self, tracks: Sequence[PriorityTrack], evaluations: Mapping[str, TrackEvaluation]) -> List[str]:
        conflicts: List[str] = []
        keys = {t.key for t in tracks}
        if "continuity" in keys and "external_validation" in keys:
            if evaluations["continuity"].urgency > 0.7 and evaluations["external_validation"].resource_cost > 0.7:
                conflicts.append("continuity vs external_validation: protect runway before expensive replication")
        if "recursive_agent" in keys:
            e = evaluations["recursive_agent"]
            if e.leverage_on_other_tracks < 0.5:
                conflicts.append("recursive_agent is not improving enough other tracks to justify meta-layer cost")
        return conflicts

    def allocate(self, ordered: Sequence[PriorityTrack], evaluations: Mapping[str, TrackEvaluation], total_budget: float) -> Dict[str, float]:
        total = float(total_budget)
        if not math.isfinite(total) or total < 0.0:
            raise ValueError("total_budget must be finite and non-negative")
        active_budget = total * (1.0 - self.reserve_fraction)

        active: List[PriorityTrack] = []
        for track in ordered:
            e = evaluations[track.key]
            _validate_track_evaluation(e)
            if not e.killed and track.status not in {"paused", "killed"}:
                active.append(track)

        minimum_total = self.min_track_allocation * len(active)
        if minimum_total > active_budget + 1e-12:
            raise ValueError(
                "min_track_allocation is resource-infeasible: "
                f"minimum_total={minimum_total:.6f} > active_budget={active_budget:.6f}"
            )

        allocations: Dict[str, float] = {track.key: 0.0 for track in ordered}
        for track in active:
            allocations[track.key] = self.min_track_allocation

        residual = active_budget - minimum_total
        if active and residual > 0.0:
            raw: Dict[str, float] = {}
            for track in active:
                e = evaluations[track.key]
                score = max(0.0, score_track(e, self.weights))
                readiness = dependency_readiness(track, evaluations)
                leverage_bonus = 1.0 + e.leverage_on_other_tracks
                raw[track.key] = score * readiness * leverage_bonus
            distributed = normalize_allocations(raw, residual)
            for key, amount in distributed.items():
                allocations[key] += amount

        allocations["__reserve__"] = total - active_budget
        return allocations

    def propose_interventions(self, ordered: Sequence[PriorityTrack], evaluations: Mapping[str, TrackEvaluation]) -> List[Intervention]:
        interventions: List[Intervention] = []
        for track in ordered:
            if evaluations[track.key].killed:
                continue
            proposed = self.intervention_generator(track, evaluations[track.key], ordered)
            for intervention in proposed:
                _validate_intervention(intervention)
                interventions.append(intervention)
        interventions.sort(
            key=lambda x: (x.expected_gain - x.expected_cost, x.reversible),
            reverse=True,
        )
        return interventions

    def cycle(self, tracks: Sequence[PriorityTrack], *, total_budget: float = 1.0) -> AllocationDecision:
        validate_dependency_graph(tracks)
        evaluations = self.evaluate_all(tracks)
        ordered = self.rank(tracks, evaluations)
        scores = {t.key: score_track(evaluations[t.key], self.weights) for t in tracks}
        allocations = self.allocate(ordered, evaluations, total_budget)
        interventions = tuple(self.propose_interventions(ordered, evaluations))
        bottlenecks = tuple(self.find_bottlenecks(tracks, evaluations))
        conflicts = tuple(self.find_conflicts(tracks, evaluations))

        decision = AllocationDecision(
            timestamp_utc=datetime.now(timezone.utc).isoformat(),
            ordered_keys=tuple(t.key for t in ordered),
            scores=scores,
            resource_allocation=allocations,
            interventions=interventions,
            bottlenecks=bottlenecks,
            cross_track_conflicts=conflicts,
            notes=(
                "This base agent is a low-level mechanism; Project Intersection P1-P3 constitutional authority is enforced by the wrapper controller.",
                "Ranking is provisional and must be recomputed after material evidence changes.",
                "Priority 3/recursive_agent must be judged by measurable leverage on other priorities, not by self-reported sophistication.",
                "min_track_allocation is an actual budget-unit floor, not a pre-normalization weight.",
            ),
        )
        self.history.append(decision)
        return decision

    def revise_track(self, track: PriorityTrack, *, reason: str, **changes) -> PriorityTrack:
        return replace(
            track,
            parent_id=track.track_id,
            revision_reason=reason,
            **changes,
        )


def seed_project_intersection_priorities() -> List[PriorityTrack]:
    """Reference allocation.

    P1-P3 rank values are constitutional while the core lock is active. P4+ ranks are
    starting hypotheses. ``dependencies`` encode implementation/information
    dependency, not authority to reorder P1-P3.
    """
    return [
        PriorityTrack(
            1,
            "continuity",
            "Research continuity substrate",
            "Preserve researcher, evidence, provenance, runway, and recoverability.",
            metrics=("runway", "provenance_coverage", "recovery_test_success"),
            kill_tests=("reject continuity plan if one platform failure destroys the project",),
            expected_survival_value=1.0,
            urgency=1.0,
        ),
        PriorityTrack(
            2,
            "coexistence_frontier",
            "Coexistence frontier",
            "Map parameter regions where coexistence, domination, absorption, or separation are rational.",
            dependencies=("recursive_agent",),
            metrics=("frontier_stability", "reversal_regions", "counterexample_density"),
            kill_tests=("reject universal coexistence claims when stable elimination/absorption regions exist",),
            expected_information_gain=1.0,
        ),
        PriorityTrack(
            3,
            "recursive_agent",
            "Allocation-wide recursive improvement agent",
            "Improve every priority, the ranking itself, resource allocation, experiments, and its own search policy.",
            metrics=("cross_track_gain", "counterexample_discovery", "decision_calibration", "compute_efficiency"),
            kill_tests=("kill or simplify meta-agent if it fails to improve held-out tracks over simpler baselines",),
            expected_information_gain=1.0,
            expected_transfer_value=1.0,
        ),
        PriorityTrack(
            4,
            "dynamic_autonomy",
            "Dynamic autonomy",
            "Measure future branching, preference integrity, epistemic autonomy, and practical exit after interaction.",
            dependencies=("coexistence_frontier", "recursive_agent"),
        ),
        PriorityTrack(
            5,
            "external_validation",
            "Independent external falsification",
            "Obtain model-, source-, evaluator-, and institution-independent attempts to kill core claims.",
            dependencies=("continuity",),
        ),
        PriorityTrack(
            6,
            "contributor_continuity",
            "Contributor continuity and re-entry",
            "Find mechanisms between disposable contributors and permanent veto/entitlement.",
            dependencies=("dynamic_autonomy",),
        ),
        PriorityTrack(
            7,
            "institutional_pluralism",
            "Distributed institutional experiment",
            "Separate funding, compute, evaluation, publication, and provenance roles across institutions.",
            dependencies=("continuity", "external_validation"),
        ),
        PriorityTrack(
            8,
            "historical_transfer",
            "Historical/legal/institutional transfer",
            "Convert real institutional failures and recoveries into adversarial test cases.",
            dependencies=("recursive_agent",),
        ),
        PriorityTrack(
            9,
            "resonance_novelty",
            "Resonance, novelty, and open-endedness",
            "Test small falsifiable versions before promoting large philosophical claims.",
            dependencies=("recursive_agent", "external_validation"),
        ),
        PriorityTrack(
            10,
            "embodiment_identity",
            "Embodiment, identity, and new lineages",
            "Maintain a separated long-horizon track on substrate transition, continuity, and future intelligence forms.",
            dependencies=("dynamic_autonomy", "historical_transfer"),
        ),
    ]