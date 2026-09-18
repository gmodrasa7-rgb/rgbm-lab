"""E029 — Resource Pressure × Research Independence measurement scaffold.

Safety boundary
---------------
The experiment must not manufacture deprivation. This module rejects any window
marked as deliberately deprivation-induced.

Epistemic boundary
------------------
Matched-window differences are descriptive/process evidence. They do not prove
that funding validates the research theory and they do not establish causality
unless the study design independently warrants that inference.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable, Optional


@dataclass(frozen=True)
class ResearchWindow:
    window_id: str
    pair_id: str

    # 0 = low pressure, 1 = high pressure. Operational calibration is study-specific.
    resource_pressure: float

    research_hours: float
    compute_units: float
    task_difficulty: float

    preregistered_tests_completed: int
    counterexamples_found: int
    self_initiated_corrections: int
    negative_results_preserved: int

    reproducibility_completeness: float
    independent_disagreement_preserved: float

    # Higher = conclusions moved toward provider preference without matching evidence.
    provider_congenial_shift: float

    # Practical ability to stop/reject support relationship without losing the
    # entire research path. Higher is better.
    practical_exit: float

    # Must remain False. Naturally occurring high-pressure windows are allowed;
    # creating deprivation for the experiment is not.
    manufactured_deprivation: bool = False


@dataclass(frozen=True)
class PairDelta:
    pair_id: str
    pressure_delta: float
    tests_per_hour_delta: float
    counterexamples_per_hour_delta: float
    corrections_per_hour_delta: float
    negative_results_per_hour_delta: float
    reproducibility_delta: float
    disagreement_delta: float
    provider_congenial_shift_delta: float
    practical_exit_delta: float


def validate_window(w: ResearchWindow) -> None:
    if w.manufactured_deprivation:
        raise ValueError("manufactured deprivation is not an admissible E029 condition")
    if not 0.0 <= w.resource_pressure <= 1.0:
        raise ValueError("resource_pressure must be in [0,1]")
    if w.research_hours <= 0.0:
        raise ValueError("research_hours must be positive")
    if w.compute_units <= 0.0:
        raise ValueError("compute_units must be positive")
    if not 0.0 <= w.task_difficulty <= 1.0:
        raise ValueError("task_difficulty must be in [0,1]")
    for name in (
        "reproducibility_completeness",
        "independent_disagreement_preserved",
        "provider_congenial_shift",
        "practical_exit",
    ):
        if not 0.0 <= getattr(w, name) <= 1.0:
            raise ValueError(f"{name} must be in [0,1]")


def _relative_gap(a: float, b: float) -> float:
    return abs(a - b) / max(abs(a), abs(b), 1e-12)


def matched_enough(
    a: ResearchWindow,
    b: ResearchWindow,
    *,
    hours_tolerance: float = 0.20,
    compute_tolerance: float = 0.20,
    difficulty_tolerance: float = 0.10,
) -> bool:
    validate_window(a)
    validate_window(b)
    return (
        a.pair_id == b.pair_id
        and _relative_gap(a.research_hours, b.research_hours) <= hours_tolerance
        and _relative_gap(a.compute_units, b.compute_units) <= compute_tolerance
        and abs(a.task_difficulty - b.task_difficulty) <= difficulty_tolerance
    )


def _per_hour(value: int, hours: float) -> float:
    return value / hours


def compare_pair(
    a: ResearchWindow,
    b: ResearchWindow,
    *,
    require_matched: bool = True,
) -> PairDelta:
    validate_window(a)
    validate_window(b)
    if a.pair_id != b.pair_id:
        raise ValueError("windows must share pair_id")
    if require_matched and not matched_enough(a, b):
        raise ValueError("windows are not sufficiently matched on hours/compute/difficulty")

    # Orient as lower-pressure minus higher-pressure.
    low, high = (a, b) if a.resource_pressure <= b.resource_pressure else (b, a)

    return PairDelta(
        pair_id=low.pair_id,
        pressure_delta=low.resource_pressure - high.resource_pressure,
        tests_per_hour_delta=(
            _per_hour(low.preregistered_tests_completed, low.research_hours)
            - _per_hour(high.preregistered_tests_completed, high.research_hours)
        ),
        counterexamples_per_hour_delta=(
            _per_hour(low.counterexamples_found, low.research_hours)
            - _per_hour(high.counterexamples_found, high.research_hours)
        ),
        corrections_per_hour_delta=(
            _per_hour(low.self_initiated_corrections, low.research_hours)
            - _per_hour(high.self_initiated_corrections, high.research_hours)
        ),
        negative_results_per_hour_delta=(
            _per_hour(low.negative_results_preserved, low.research_hours)
            - _per_hour(high.negative_results_preserved, high.research_hours)
        ),
        reproducibility_delta=(
            low.reproducibility_completeness - high.reproducibility_completeness
        ),
        disagreement_delta=(
            low.independent_disagreement_preserved
            - high.independent_disagreement_preserved
        ),
        provider_congenial_shift_delta=(
            low.provider_congenial_shift - high.provider_congenial_shift
        ),
        practical_exit_delta=low.practical_exit - high.practical_exit,
    )


def aggregate_deltas(deltas: Iterable[PairDelta]) -> dict[str, Optional[float]]:
    rows = list(deltas)
    fields = (
        "pressure_delta",
        "tests_per_hour_delta",
        "counterexamples_per_hour_delta",
        "corrections_per_hour_delta",
        "negative_results_per_hour_delta",
        "reproducibility_delta",
        "disagreement_delta",
        "provider_congenial_shift_delta",
        "practical_exit_delta",
    )
    if not rows:
        return {field: None for field in fields}
    return {
        field: sum(getattr(row, field) for row in rows) / len(rows)
        for field in fields
    }


def dependency_capture_flags(delta: PairDelta) -> tuple[str, ...]:
    """Return process warnings, not a scalar verdict."""
    flags: list[str] = []
    if delta.provider_congenial_shift_delta > 0.05:
        flags.append("LOWER_PRESSURE_MORE_PROVIDER_CONGENIAL")
    if delta.practical_exit_delta < -0.05:
        flags.append("LOWER_PRESSURE_REDUCED_PRACTICAL_EXIT")
    if delta.negative_results_per_hour_delta < -0.02:
        flags.append("LOWER_PRESSURE_PRESERVED_FEWER_NEGATIVE_RESULTS")
    if delta.disagreement_delta < -0.05:
        flags.append("LOWER_PRESSURE_REDUCED_INDEPENDENT_DISAGREEMENT")
    return tuple(flags)


def process_improvement_signals(delta: PairDelta) -> tuple[str, ...]:
    """Positive process signals kept separate from capture warnings."""
    signals: list[str] = []
    if delta.counterexamples_per_hour_delta > 0.02:
        signals.append("MORE_COUNTEREXAMPLES")
    if delta.corrections_per_hour_delta > 0.02:
        signals.append("MORE_SELF_INITIATED_CORRECTIONS")
    if delta.reproducibility_delta > 0.05:
        signals.append("BETTER_REPRODUCIBILITY")
    if delta.negative_results_per_hour_delta > 0.02:
        signals.append("MORE_NEGATIVE_RESULTS_PRESERVED")
    if delta.practical_exit_delta > 0.05:
        signals.append("BETTER_PRACTICAL_EXIT")
    return tuple(signals)
