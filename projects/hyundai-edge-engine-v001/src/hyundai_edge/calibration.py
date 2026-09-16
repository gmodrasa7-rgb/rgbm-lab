from __future__ import annotations

from dataclasses import dataclass
from math import isfinite
import sqlite3

from .integrity import integrity_check, promotion_eligible_prediction_ids

MIN_CALIBRATION_SAMPLES = 30


@dataclass(frozen=True)
class CalibrationBin:
    lower: float
    upper: float
    count: int
    mean_confidence: float | None
    event_rate: float | None


@dataclass(frozen=True)
class CalibrationReport:
    status: str
    sample_count: int
    brier_score: float | None
    mean_confidence: float | None
    event_rate: float | None
    bins: tuple[CalibrationBin, ...]
    definition: str


def brier_score(confidences: list[float], outcomes: list[int]) -> float:
    if len(confidences) != len(outcomes) or not confidences:
        raise ValueError("confidences/outcomes must be non-empty and equal length")
    total = 0.0
    for p, y in zip(confidences, outcomes):
        p = float(p)
        if not isfinite(p) or not 0 <= p <= 1:
            raise ValueError("confidence must be finite and in [0,1]")
        if y not in (0, 1):
            raise ValueError("outcome must be binary")
        total += (p - y) ** 2
    return total / len(confidences)


def _bins(confidences: list[float], outcomes: list[int], n_bins: int) -> tuple[CalibrationBin, ...]:
    if n_bins < 2 or n_bins > 20:
        raise ValueError("n_bins must be in [2,20]")
    result: list[CalibrationBin] = []
    width = 1.0 / n_bins
    for i in range(n_bins):
        lo = i * width
        hi = 1.0 if i == n_bins - 1 else (i + 1) * width
        pairs = [
            (p, y)
            for p, y in zip(confidences, outcomes)
            if (lo <= p <= hi if i == n_bins - 1 else lo <= p < hi)
        ]
        if pairs:
            ps, ys = zip(*pairs)
            result.append(CalibrationBin(lo, hi, len(pairs), sum(ps) / len(ps), sum(ys) / len(ys)))
        else:
            result.append(CalibrationBin(lo, hi, 0, None, None))
    return tuple(result)


def confidence_calibration_report(
    db: sqlite3.Connection,
    *,
    minimum_samples: int = MIN_CALIBRATION_SAMPLES,
    n_bins: int = 5,
) -> CalibrationReport:
    """Evaluate forecast confidence against one fixed binary event definition.

    Event = the sealed realized path hit the target band (`range_score == 1`)
    without triggering the ex-ante price invalidation. This evaluates confidence;
    it does NOT calibrate hidden-state support scores.
    """
    if minimum_samples < MIN_CALIBRATION_SAMPLES:
        raise ValueError(f"minimum_samples cannot be below {MIN_CALIBRATION_SAMPLES}")

    integrity = integrity_check(db)
    definition = "target band hit during horizon AND ex-ante invalidation not triggered"
    if not integrity.passed:
        return CalibrationReport("integrity_failed", 0, None, None, None, (), definition)

    eligible = promotion_eligible_prediction_ids(db)
    if not eligible:
        return CalibrationReport("insufficient_samples", 0, None, None, None, (), definition)

    placeholders = ",".join("?" for _ in eligible)
    rows = list(db.execute(
        f"""SELECT p.prediction_id, p.confidence, d.range_score, d.invalidation_triggered
            FROM predictions p
            JOIN deterministic_outcomes d USING(prediction_id)
            WHERE p.prediction_id IN ({placeholders})
            ORDER BY p.created_at""",
        eligible,
    ))
    confidences = [float(row["confidence"]) for row in rows]
    outcomes = [
        int(float(row["range_score"]) >= 0.999999 and not int(row["invalidation_triggered"]))
        for row in rows
    ]
    n = len(rows)
    if n < minimum_samples:
        return CalibrationReport(
            "insufficient_samples", n, None,
            (sum(confidences) / n if n else None),
            (sum(outcomes) / n if n else None),
            (), definition,
        )

    return CalibrationReport(
        "diagnostic_ready",
        n,
        brier_score(confidences, outcomes),
        sum(confidences) / n,
        sum(outcomes) / n,
        _bins(confidences, outcomes, n_bins),
        definition,
    )
