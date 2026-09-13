from __future__ import annotations

from dataclasses import dataclass, field, replace, asdict
from datetime import datetime, timezone
from hashlib import sha256
import json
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
class PortfolioDecision:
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


def _clamp01(x: float) -> float:
    return max(0.0, min(1.0, float(x)))


def score_track(e: TrackEvaluation, weights: Mapping[str, float] = DEFAULT_WEIGHTS) -> float:
    if e.killed:
        return float("-inf")
    values = {
        "information_gain": e.information_gain,
        "survival_value": e.survival_value,
        "falsifiability": e.falsifiability,
        "transfer_value": e.transfer_value,
        "urgency": e.urgency,
        "leverage_on_other_tracks": e.leverage_on_other_tracks,
        "evidence_quality": e.evidence_quality,
        "reproducibility": e.reproducibility,
        "resource_cost": e.resource_cost,
        "coordination_cost": e.coordination_cost,
        "risk_of_lock_in": e.risk_of_lock_in,
    }
    return sum(weights[k] * _clamp01(values[k]) for k in weights)


def dependency_depth(track: PriorityTrack, by_key: Mapping[str, PriorityTrack], seen: Optional[set[str]] = None) -> int:
    seen = set() if seen is None else set(seen)
    if track.key in seen:
        return 0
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


def normalize_allocations(raw: Mapping[str, float], total_budget: float) -> Dict[str, float]:
    positive = {k: max(0.0, float(v)) for k, v in raw.items()}
    denom = sum(positive.values())
    if denom <= 0:
        n = len(positive)
        return {k: (total_budget / n if n else 0.0) for k in positive}
    return {k: total_budget * v / denom for k, v in positive.items()}


class PriorityImprovementAgent:
    """Meta-agent that improves the entire Project Intersection priority portfolio.

    Priority 3 is intentionally different from the other tracks. It is not only a
    topic to complete; it is an orchestration layer that repeatedly evaluates and
    improves priorities 1..10, including itself.

    The agent does not treat the current ranking as fixed. Every cycle it may:
    - re-rank tracks;
    - reallocate scarce research/compute/attention budget;
    - identify cross-track bottlenecks and dependency cycles;
    - propose reversible interventions for weak tracks;
    - demand stronger evidence or kill tests;
    - lower or pause tracks whose expected information value has fallen;
    - promote new tracks when repeated residuals reveal a missing problem;
    - submit its own search/evaluation policy to meta-optimization.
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
        if not 0.0 <= reserve_fraction < 1.0:
            raise ValueError("reserve_fraction must be in [0, 1)")
        self.evaluator = evaluator
        self.intervention_generator = intervention_generator
        self.weights = dict(weights)
        self.reserve_fraction = reserve_fraction
        self.min_track_allocation = max(0.0, min_track_allocation)
        self.history: List[PortfolioDecision] = []

    def evaluate_all(self, tracks: Sequence[PriorityTrack]) -> Dict[str, TrackEvaluation]:
        return {track.key: self.evaluator(track, tracks) for track in tracks}

    def rank(self, tracks: Sequence[PriorityTrack], evaluations: Mapping[str, TrackEvaluation]) -> List[PriorityTrack]:
        scored = [(score_track(evaluations[t.key], self.weights), t) for t in tracks]
        scored.sort(key=lambda pair: pair[0], reverse=True)
        return [t for _, t in scored]

    def find_bottlenecks(self, tracks: Sequence[PriorityTrack], evaluations: Mapping[str, TrackEvaluation]) -> List[str]:
        by_key = {t.key: t for t in tracks}
        bottlenecks: List[str] = []
        for track in tracks:
            e = evaluations[track.key]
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
        active_budget = max(0.0, total_budget * (1.0 - self.reserve_fraction))
        raw: Dict[str, float] = {}
        for track in ordered:
            e = evaluations[track.key]
            if e.killed or track.status in {"paused", "killed"}:
                raw[track.key] = 0.0
                continue
            score = max(0.0, score_track(e, self.weights))
            dependency_bonus = 1.0 + 0.10 * max(0, len(track.dependencies))
            leverage_bonus = 1.0 + e.leverage_on_other_tracks
            raw[track.key] = max(self.min_track_allocation, score * dependency_bonus * leverage_bonus)
        allocation = normalize_allocations(raw, active_budget)
        allocation["__reserve__"] = max(0.0, total_budget - sum(allocation.values()))
        return allocation

    def propose_interventions(self, ordered: Sequence[PriorityTrack], evaluations: Mapping[str, TrackEvaluation]) -> List[Intervention]:
        interventions: List[Intervention] = []
        for track in ordered:
            if evaluations[track.key].killed:
                continue
            interventions.extend(self.intervention_generator(track, evaluations[track.key], ordered))
        interventions.sort(
            key=lambda x: (x.expected_gain - x.expected_cost, x.reversible),
            reverse=True,
        )
        return interventions

    def cycle(self, tracks: Sequence[PriorityTrack], *, total_budget: float = 1.0) -> PortfolioDecision:
        evaluations = self.evaluate_all(tracks)
        ordered = self.rank(tracks, evaluations)
        scores = {t.key: score_track(evaluations[t.key], self.weights) for t in tracks}
        allocations = self.allocate(ordered, evaluations, total_budget)
        interventions = tuple(self.propose_interventions(ordered, evaluations))
        bottlenecks = tuple(self.find_bottlenecks(tracks, evaluations))
        conflicts = tuple(self.find_conflicts(tracks, evaluations))

        decision = PortfolioDecision(
            timestamp_utc=datetime.now(timezone.utc).isoformat(),
            ordered_keys=tuple(t.key for t in ordered),
            scores=scores,
            resource_allocation=allocations,
            interventions=interventions,
            bottlenecks=bottlenecks,
            cross_track_conflicts=conflicts,
            notes=(
                "Ranking is provisional and must be recomputed after material evidence changes.",
                "Priority 3/recursive_agent must be judged by measurable leverage on other priorities, not by self-reported sophistication.",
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
    """Reference portfolio. Rank numbers are starting hypotheses, not constants."""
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
            "Portfolio-wide recursive improvement agent",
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
