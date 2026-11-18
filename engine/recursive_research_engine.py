from __future__ import annotations

from dataclasses import asdict, dataclass, field, replace
from datetime import datetime, timezone
from hashlib import sha256
import json
import math
from pathlib import Path
from typing import Callable, Dict, List, Mapping, Optional, Sequence, Tuple


SCALE_STAGES = [
    "S0_analytic_unit_toy",
    "S1_systematic_sweep",
    "S2_adaptive_agents",
    "S3_heterogeneous_evaluators",
    "S4_historical_empirical_transfer",
    "S5_external_replication",
]
INTERNAL_AUTO_PROMOTION_MAX_INDEX = SCALE_STAGES.index("S3_heterogeneous_evaluators")


@dataclass(frozen=True)
class FailureModeTestEvidence:
    """Source-bound record for one claimed failure-mode test.

    The references and mechanism IDs are caller-supplied. Structural validation
    does not authenticate the run, prove semantic adequacy, or establish an
    independent reviewer; those remain separate evidence requirements.
    """

    failure_mode: str
    claimed_mechanism_id: str
    tested_mechanism_id: str
    test_ref: str
    attack_fixture_ref: str
    oracle_ref: str
    execution_status: str = "NOT_RUN"  # PASS / FAIL / UNRESOLVED / NOT_RUN
    execution_ref: Optional[str] = None
    execution_commit_sha: Optional[str] = None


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
    failure_mode_test_evidence: Tuple[FailureModeTestEvidence, ...] = field(default_factory=tuple)
    scale_stage: str = SCALE_STAGES[0]
    scale_evidence_refs: Tuple[str, ...] = field(default_factory=tuple)
    scale_environment_ids: Tuple[str, ...] = field(default_factory=tuple)
    external_owner: Optional[str] = None
    external_reviewer_lineage_ids: Tuple[str, ...] = field(default_factory=tuple)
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
                "failure_mode_test_evidence": tuple(asdict(item) for item in self.failure_mode_test_evidence),
                "scale_stage": self.scale_stage,
                "scale_evidence_refs": self.scale_evidence_refs,
                "scale_environment_ids": self.scale_environment_ids,
                "external_owner": self.external_owner,
                "external_reviewer_lineage_ids": self.external_reviewer_lineage_ids,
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
EVALUATION_FIELDS: Tuple[str, ...] = tuple(DEFAULT_WEIGHTS)


class EvaluationValidationError(ValueError):
    pass


class ScalePromotionError(ValueError):
    pass


@dataclass(frozen=True)
class ScalePromotionEvidence:
    target_stage: str
    artifact_refs: Tuple[str, ...]
    environment_ids: Tuple[str, ...] = field(default_factory=tuple)
    external_owner: Optional[str] = None
    external_reviewer_lineage_ids: Tuple[str, ...] = field(default_factory=tuple)
    independent_review_refs: Tuple[str, ...] = field(default_factory=tuple)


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


def _unique_nonempty(values: Sequence[str]) -> bool:
    return (
        bool(values)
        and all(isinstance(v, str) and bool(v.strip()) for v in values)
        and len(values) == len(set(values))
    )


def _failure_mode_test_counts(state: ClaimState) -> Dict[str, int]:
    """Validate run-bound test contracts and count resolved mechanism coverage.

    PASS and FAIL both count as tested coverage; only PASS contributes to the
    smoke evaluator's robustness proxy. UNRESOLVED and NOT_RUN never count as
    resolved coverage. This is structural test coverage, not independent
    scientific verification.
    """
    labels = set(state.failure_modes)
    counts = {
        "label_count": len(labels),
        "contract_count": 0,
        "attempted_count": 0,
        "resolved_count": 0,
        "pass_count": 0,
        "fail_count": 0,
        "unresolved_count": 0,
        "not_run_count": 0,
    }
    seen: set[str] = set()
    valid_statuses = {"PASS", "FAIL", "UNRESOLVED", "NOT_RUN"}

    for item in state.failure_mode_test_evidence:
        if not isinstance(item, FailureModeTestEvidence):
            raise EvaluationValidationError("failure-mode evidence must use FailureModeTestEvidence records")
        if not isinstance(item.failure_mode, str) or not item.failure_mode.strip() or item.failure_mode not in labels:
            raise EvaluationValidationError("failure-mode evidence references an unknown or empty failure_mode")
        if item.failure_mode in seen:
            raise EvaluationValidationError(f"duplicate failure-mode test evidence: {item.failure_mode}")
        seen.add(item.failure_mode)

        for field_name in ("claimed_mechanism_id", "tested_mechanism_id", "test_ref", "attack_fixture_ref", "oracle_ref"):
            value = getattr(item, field_name)
            if not isinstance(value, str) or not value.strip():
                raise EvaluationValidationError(f"{item.failure_mode}: {field_name} must be non-empty")
        if item.claimed_mechanism_id != item.tested_mechanism_id:
            raise EvaluationValidationError(
                f"{item.failure_mode}: mechanism mismatch; claimed={item.claimed_mechanism_id!r}, "
                f"tested={item.tested_mechanism_id!r}"
            )
        if item.execution_status not in valid_statuses:
            raise EvaluationValidationError(
                f"{item.failure_mode}: invalid execution_status {item.execution_status!r}"
            )

        if item.execution_status == "NOT_RUN":
            if item.execution_ref is not None or item.execution_commit_sha is not None:
                raise EvaluationValidationError(
                    f"{item.failure_mode}: NOT_RUN cannot carry an execution receipt or commit SHA"
                )
            counts["not_run_count"] += 1
        else:
            if not isinstance(item.execution_ref, str) or not item.execution_ref.strip():
                raise EvaluationValidationError(f"{item.failure_mode}: executed test requires execution_ref")
            sha = item.execution_commit_sha or ""
            if len(sha) != 40 or any(ch not in "0123456789abcdefABCDEF" for ch in sha):
                raise EvaluationValidationError(
                    f"{item.failure_mode}: executed test requires a 40-character execution_commit_sha"
                )
            counts["attempted_count"] += 1
            if item.execution_status in {"PASS", "FAIL"}:
                counts["resolved_count"] += 1
            if item.execution_status == "PASS":
                counts["pass_count"] += 1
            elif item.execution_status == "FAIL":
                counts["fail_count"] += 1
            elif item.execution_status == "UNRESOLVED":
                counts["unresolved_count"] += 1

        counts["contract_count"] += 1

    return counts


def _validate_evaluation(evaluation: Evaluation) -> None:
    components = evaluation.components()
    for key in EVALUATION_FIELDS:
        value = float(components[key])
        if not math.isfinite(value):
            raise EvaluationValidationError(f"{key} must be finite, got {value!r}")
        if not 0.0 <= value <= 1.0:
            raise EvaluationValidationError(
                f"{key} must be in [0, 1]; silent clamping is forbidden, got {value}"
            )


def score_evaluation(
    evaluation: Evaluation,
    weights: Mapping[str, float] = DEFAULT_WEIGHTS,
) -> float:
    _validate_evaluation(evaluation)
    if evaluation.killed:
        return float("-inf")
    unknown = sorted(set(weights) - set(EVALUATION_FIELDS))
    if unknown:
        raise EvaluationValidationError(f"unknown evaluation weight keys: {unknown}")
    for key, weight in weights.items():
        if not math.isfinite(float(weight)):
            raise EvaluationValidationError(f"weight {key} must be finite")
    components = evaluation.components()
    return sum(float(weight) * float(components[key]) for key, weight in weights.items())


def _child(state: ClaimState, mutation: str, **changes) -> ClaimState:
    return replace(
        state,
        parent_id=state.state_id,
        mutation=mutation,
        **changes,
    )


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
    # Simplification may remove a modeling assumption, but it must not remove the
    # measurement/kill-test surface used to judge the parent. Otherwise complexity
    # can be reduced by deleting the metric that exposes failure.
    assumptions = state.assumptions[:-1] if len(state.assumptions) > 1 else state.assumptions
    return _child(
        state,
        "simplify_model",
        assumptions=assumptions,
        notes=state.notes + ("Simplify assumptions while preserving the parent's evaluation surface.",),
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


def _range_narrowing_reason(parent: ClaimState, child: ClaimState) -> Optional[str]:
    for key, parent_range in parent.parameter_ranges.items():
        if key not in child.parameter_ranges:
            return f"parameter range removed: {key}"
        try:
            p_lo, p_hi = map(float, parent_range)
            c_lo, c_hi = map(float, child.parameter_ranges[key])
        except Exception:
            return f"invalid parameter range representation for {key}"
        if not all(math.isfinite(v) for v in (p_lo, p_hi, c_lo, c_hi)):
            return f"non-finite parameter range for {key}"
        if p_lo > p_hi or c_lo > c_hi:
            return f"invalid parameter range ordering for {key}"
        if c_lo > p_lo or c_hi < p_hi:
            return (
                f"parameter range narrowed for {key}: parent=({p_lo}, {p_hi}), "
                f"child=({c_lo}, {c_hi})"
            )
    return None


def detect_goodhart(parent: ClaimState, child: ClaimState) -> Optional[str]:
    """Reject revisions that improve by weakening the evaluation surface."""
    missing_kill_tests = set(parent.kill_tests) - set(child.kill_tests)
    if missing_kill_tests:
        return f"kill tests were removed/replaced: {sorted(missing_kill_tests)}"
    missing_failures = set(parent.failure_modes) - set(child.failure_modes)
    if missing_failures:
        return f"known failure modes were removed/replaced: {sorted(missing_failures)}"
    missing_test_evidence = set(parent.failure_mode_test_evidence) - set(child.failure_mode_test_evidence)
    if missing_test_evidence:
        return "failure-mode test evidence was removed/replaced"
    removed_metrics = set(parent.metrics) - set(child.metrics)
    if removed_metrics:
        return f"metrics were removed: {sorted(removed_metrics)}"
    return _range_narrowing_reason(parent, child)


def _validate_scale_evidence(target_stage: str, evidence: Optional[ScalePromotionEvidence]) -> ScalePromotionEvidence:
    if evidence is None:
        raise ScalePromotionError(f"{target_stage} requires explicit promotion evidence")
    if evidence.target_stage != target_stage:
        raise ScalePromotionError(
            f"promotion evidence target mismatch: expected={target_stage}, got={evidence.target_stage}"
        )
    if not _unique_nonempty(evidence.artifact_refs):
        raise ScalePromotionError(f"{target_stage} requires unique non-empty artifact_refs")

    if target_stage == "S4_historical_empirical_transfer":
        if not (_unique_nonempty(evidence.environment_ids) and len(evidence.environment_ids) >= 2):
            raise ScalePromotionError("S4 requires at least two distinct environment_ids")
    elif target_stage == "S5_external_replication":
        if not isinstance(evidence.external_owner, str) or not evidence.external_owner.strip():
            raise ScalePromotionError("S5 requires external_owner")
        if not _unique_nonempty(evidence.external_reviewer_lineage_ids):
            raise ScalePromotionError("S5 requires independent external reviewer lineage ids")
        if not _unique_nonempty(evidence.independent_review_refs):
            raise ScalePromotionError("S5 requires independent external review refs")
    return evidence


def promote_scale(
    state: ClaimState,
    evidence: Optional[ScalePromotionEvidence] = None,
) -> ClaimState:
    try:
        idx = SCALE_STAGES.index(state.scale_stage)
    except ValueError as exc:
        raise ValueError(f"Unknown scale stage: {state.scale_stage}") from exc
    if idx >= len(SCALE_STAGES) - 1:
        return state

    target_stage = SCALE_STAGES[idx + 1]
    changes = {"scale_stage": target_stage}
    note = f"Promoted from {state.scale_stage} after surviving current-stage tests."

    if idx + 1 > INTERNAL_AUTO_PROMOTION_MAX_INDEX:
        verified = _validate_scale_evidence(target_stage, evidence)
        changes.update(
            {
                "scale_evidence_refs": tuple(verified.artifact_refs),
                "scale_environment_ids": tuple(verified.environment_ids),
                "external_owner": verified.external_owner,
                "external_reviewer_lineage_ids": tuple(verified.external_reviewer_lineage_ids),
            }
        )
        note += " External/transfer stage backed by explicit provenance artifacts."

    return _child(
        state,
        "promote_scale",
        notes=state.notes + (note,),
        **changes,
    )


def _auto_promote_scale(state: ClaimState) -> ClaimState:
    idx = SCALE_STAGES.index(state.scale_stage)
    if idx >= INTERNAL_AUTO_PROMOTION_MAX_INDEX:
        return state
    return promote_scale(state)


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
        if not math.isfinite(float(min_improvement)) or float(min_improvement) < 0.0:
            raise ValueError("min_improvement must be finite and non-negative")
        unknown_weights = sorted(set(weights) - set(EVALUATION_FIELDS))
        if unknown_weights:
            raise ValueError(f"unknown evaluation weight keys: {unknown_weights}")
        if any(not math.isfinite(float(v)) for v in weights.values()):
            raise ValueError("evaluation weights must be finite")
        self.evaluator = evaluator
        self.operators = dict(operators)
        self.weights = dict(weights)
        self.beam_width = beam_width
        self.min_improvement = float(min_improvement)
        self.lineage_path = lineage_path
        self.lineage: List[LineageEntry] = []

    def evaluate(self, state: ClaimState) -> ScoredCandidate:
        evaluation = self.evaluator(state)
        _validate_evaluation(evaluation)
        evidence_counts = _failure_mode_test_counts(state)
        max_failure_coverage = (
            evidence_counts["resolved_count"] / evidence_counts["label_count"]
            if evidence_counts["label_count"]
            else 0.0
        )
        if evaluation.failure_coverage > max_failure_coverage + 1e-12:
            raise EvaluationValidationError(
                "failure_coverage exceeds run-bound, mechanism-matched test evidence: "
                f"reported={evaluation.failure_coverage}, maximum={max_failure_coverage}"
            )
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
        return [item.state for item in pool[: self.beam_width]]

    def run(
        self,
        seeds: Sequence[ClaimState],
        *,
        generations: int,
        promote_every: int = 0,
    ) -> List[ClaimState]:
        if generations < 0:
            raise ValueError("generations must be >= 0")
        if promote_every < 0:
            raise ValueError("promote_every must be >= 0")
        frontier = list(seeds)
        for generation in range(1, generations + 1):
            if not frontier:
                break
            frontier = self.run_generation(frontier, generation)
            if promote_every and generation % promote_every == 0:
                frontier = [_auto_promote_scale(state) for state in frontier]
        return frontier


def example_evaluator(state: ClaimState) -> Evaluation:
    """Deterministic smoke evaluator; not empirical or independent evidence.

    Failure coverage requires a mechanism-matched test contract with a run receipt
    bound to an exact commit. A failure-mode label alone contributes zero coverage.
    """
    evidence = _failure_mode_test_counts(state)
    failure_coverage = (
        evidence["resolved_count"] / evidence["label_count"]
        if evidence["label_count"]
        else 0.0
    )
    test_pass_rate = (
        evidence["pass_count"] / evidence["resolved_count"]
        if evidence["resolved_count"]
        else 0.0
    )
    falsifiability = min(1.0, len(set(state.kill_tests)) / 8.0)
    stakeholder = 1.0 if "third_party_harm" in state.metrics else 0.4
    option_coverage = 0.15 if "future_option_loss" in state.metrics else 0.0
    complexity = min(1.0, (len(state.assumptions) + len(state.metrics)) / 20.0)
    stage_index = SCALE_STAGES.index(state.scale_stage)

    # Internal stage number is not transfer evidence. Transfer credit begins only at
    # evidence-gated S4; S5 is independently evidence-gated external replication.
    transfer = 0.0
    if state.scale_stage == "S4_historical_empirical_transfer":
        transfer = 0.7
    elif state.scale_stage == "S5_external_replication":
        transfer = 1.0

    return Evaluation(
        falsifiability=falsifiability,
        robustness=min(1.0, 0.25 + failure_coverage * test_pass_rate * 0.55 + option_coverage),
        calibration=0.5,
        failure_coverage=failure_coverage,
        transfer=transfer,
        stakeholder_coverage=stakeholder,
        reproducibility=0.8,
        complexity_cost=complexity,
        compute_cost=min(1.0, 0.1 + 0.12 * stage_index),
        raw_metrics={
            "kill_test_count": float(len(state.kill_tests)),
            "failure_mode_label_count": float(evidence["label_count"]),
            "failure_mode_contract_count": float(evidence["contract_count"]),
            "failure_mode_attempted_count": float(evidence["attempted_count"]),
            "failure_mode_tested_count": float(evidence["resolved_count"]),
            "failure_mode_pass_count": float(evidence["pass_count"]),
            "failure_mode_fail_count": float(evidence["fail_count"]),
            "failure_mode_unresolved_count": float(evidence["unresolved_count"]),
            "failure_mode_not_run_count": float(evidence["not_run_count"]),
            "failure_mode_test_pass_rate": float(test_pass_rate),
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
