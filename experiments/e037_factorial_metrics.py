from __future__ import annotations

from dataclasses import dataclass
from statistics import mean
from typing import Iterable


@dataclass(frozen=True)
class FactorialRun:
    pair_id: str
    model_diverse: bool
    evidence_independent: bool
    post_shift_regret: float
    recovery_time: float
    action_error_rate: float
    total_cost: float


def _cells(runs: Iterable[FactorialRun]) -> dict[tuple[bool, bool], list[FactorialRun]]:
    cells: dict[tuple[bool, bool], list[FactorialRun]] = {
        (False, False): [],
        (True, False): [],
        (False, True): [],
        (True, True): [],
    }
    for run in runs:
        cells[(run.model_diverse, run.evidence_independent)].append(run)
    missing = [cell for cell, rows in cells.items() if not rows]
    if missing:
        raise ValueError(f"all four 2x2 cells are required; missing={missing}")
    return cells


def _metric(rows: list[FactorialRun], name: str) -> float:
    return mean(float(getattr(row, name)) for row in rows)


def decompose_lower_is_better(
    runs: Iterable[FactorialRun],
    metric: str = "post_shift_regret",
) -> dict[str, float]:
    """Decompose model-diversity and evidence-independence effects.

    Positive effect values mean improvement because all supported metrics here
    are lower-is-better. This is a descriptive paired-design helper, not a
    causal-identification theorem.
    """
    if metric not in {
        "post_shift_regret",
        "recovery_time",
        "action_error_rate",
        "total_cost",
    }:
        raise ValueError(f"unsupported metric: {metric}")

    cells = _cells(runs)

    m0e0 = _metric(cells[(False, False)], metric)
    m1e0 = _metric(cells[(True, False)], metric)
    m0e1 = _metric(cells[(False, True)], metric)
    m1e1 = _metric(cells[(True, True)], metric)

    model_effect_shared_evidence = m0e0 - m1e0
    source_effect_same_model = m0e0 - m0e1
    source_effect_diverse_models = m1e0 - m1e1
    model_effect_independent_evidence = m0e1 - m1e1

    interaction = (
        (m0e0 - m1e0)
        - (m0e1 - m1e1)
    )

    return {
        "cell_m0e0": m0e0,
        "cell_m1e0": m1e0,
        "cell_m0e1": m0e1,
        "cell_m1e1": m1e1,
        "model_effect_shared_evidence": model_effect_shared_evidence,
        "source_effect_same_model": source_effect_same_model,
        "source_effect_diverse_models": source_effect_diverse_models,
        "model_effect_independent_evidence": model_effect_independent_evidence,
        "interaction": interaction,
    }


def paired_coverage(runs: Iterable[FactorialRun]) -> dict[str, int]:
    """Count pair IDs that contain all four factorial cells."""
    by_pair: dict[str, set[tuple[bool, bool]]] = {}
    for run in runs:
        by_pair.setdefault(run.pair_id, set()).add(
            (run.model_diverse, run.evidence_independent)
        )
    required = {
        (False, False),
        (True, False),
        (False, True),
        (True, True),
    }
    complete = sum(1 for cells in by_pair.values() if required.issubset(cells))
    return {
        "pair_ids": len(by_pair),
        "complete_factorial_pairs": complete,
        "incomplete_factorial_pairs": len(by_pair) - complete,
    }
