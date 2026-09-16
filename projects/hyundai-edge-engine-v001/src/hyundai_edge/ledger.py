from __future__ import annotations

import json
import sqlite3
import uuid
from dataclasses import dataclass
from datetime import datetime, timezone
from math import isfinite
from typing import Any, Iterable

from .point_in_time import build_evidence_set


@dataclass(frozen=True)
class PredictionSpec:
    horizon_end: str
    dominant_path: str
    confidence: float
    invalidation: dict[str, Any]
    evidence_snapshot: dict[str, Any]
    target_low: float | None = None
    target_high: float | None = None
    reference_price: float | None = None
    expected_direction: str | None = None
    scoring_version: str = "deterministic-v1"
    alternatives: tuple[str, ...] = ()
    symbol: str = "005380"
    model_version: str = "v0.01-r4"


def _utcnow() -> str:
    return datetime.now(timezone.utc).isoformat()


def _validate_spec(spec: PredictionSpec) -> None:
    if not 0 <= spec.confidence <= 1:
        raise ValueError("confidence must be in [0, 1]")
    if not spec.dominant_path.strip():
        raise ValueError("dominant_path must be non-empty")
    if not spec.invalidation:
        raise ValueError("invalidation must be fixed before outcome")
    if not spec.evidence_snapshot:
        raise ValueError("evidence_snapshot must be non-empty")
    if spec.target_low is not None and spec.target_high is not None and spec.target_low > spec.target_high:
        raise ValueError("target_low must be <= target_high")
    if spec.reference_price is not None and (not isfinite(float(spec.reference_price)) or spec.reference_price <= 0):
        raise ValueError("reference_price must be finite and positive")
    if spec.expected_direction not in (None, "up", "down", "range"):
        raise ValueError("expected_direction must be up/down/range")
    if (spec.reference_price is None) != (spec.expected_direction is None):
        raise ValueError("reference_price and expected_direction must be supplied together")
    try:
        dt = datetime.fromisoformat(spec.horizon_end.replace("Z", "+00:00"))
    except ValueError as exc:
        raise ValueError("horizon_end must be ISO-8601") from exc
    if dt.tzinfo is None:
        raise ValueError("horizon_end must include timezone offset")


def add_prediction(
    db: sqlite3.Connection,
    spec: PredictionSpec,
    *,
    prediction_id: str | None = None,
    observation_ids: Iterable[int] = (),
) -> str:
    """Create a forecast and seal the exact point-in-time evidence set atomically."""
    _validate_spec(spec)
    pid = prediction_id or f"P-{uuid.uuid4().hex[:12]}"
    created_at = _utcnow()
    ids, evidence_hash = build_evidence_set(db, observation_ids, as_of=created_at)

    snapshot = dict(spec.evidence_snapshot)
    snapshot["_observation_ids"] = ids
    snapshot["_observation_sha256"] = evidence_hash
    snapshot["_as_of"] = created_at
    if spec.reference_price is not None:
        snapshot["_scoring_contract"] = {
            "reference_price": float(spec.reference_price),
            "expected_direction": spec.expected_direction,
            "target_low": spec.target_low,
            "target_high": spec.target_high,
            "scoring_version": spec.scoring_version,
        }

    with db:
        db.execute(
            """INSERT INTO predictions(
                prediction_id, created_at, symbol, horizon_end, dominant_path,
                alternative_paths_json, target_low, target_high, confidence,
                invalidation_json, evidence_snapshot_json, model_version, locked
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, 1)""",
            (
                pid, created_at, spec.symbol, spec.horizon_end, spec.dominant_path,
                json.dumps(spec.alternatives, ensure_ascii=False), spec.target_low, spec.target_high,
                spec.confidence, json.dumps(spec.invalidation, ensure_ascii=False, sort_keys=True),
                json.dumps(snapshot, ensure_ascii=False, sort_keys=True), spec.model_version,
            ),
        )
        for observation_id in ids:
            db.execute(
                "INSERT INTO prediction_evidence(prediction_id, observation_id) VALUES (?, ?)",
                (pid, observation_id),
            )
        db.execute(
            "INSERT INTO prediction_evidence_sets(prediction_id, observation_ids_json, sha256) VALUES (?, ?, ?)",
            (pid, json.dumps(ids, separators=(",", ":")), evidence_hash),
        )
    return pid


def evaluate_prediction(
    db: sqlite3.Connection,
    prediction_id: str,
    *,
    actual_path: str,
    actual_low: float | None,
    actual_high: float | None,
    direction_score: float,
    range_score: float,
    timing_score: float,
    invalidation_triggered: bool,
    error_class: str | None,
    postmortem: str,
) -> None:
    """Legacy/manual scorer. Prefer deterministic scoring for new experiments."""
    for name, value in (("direction_score", direction_score), ("range_score", range_score), ("timing_score", timing_score)):
        if not 0 <= value <= 1:
            raise ValueError(f"{name} must be in [0, 1]")
    if not actual_path.strip():
        raise ValueError("actual_path must be non-empty")
    if not postmortem.strip():
        raise ValueError("postmortem must be non-empty")
    if actual_low is not None and actual_high is not None and actual_low > actual_high:
        raise ValueError("actual_low must be <= actual_high")

    with db:
        db.execute(
            """INSERT INTO prediction_outcomes(
                prediction_id, evaluated_at, actual_path, actual_low, actual_high,
                direction_score, range_score, timing_score, invalidation_triggered,
                error_class, postmortem
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)""",
            (
                prediction_id, _utcnow(), actual_path, actual_low, actual_high,
                direction_score, range_score, timing_score, int(invalidation_triggered),
                error_class, postmortem,
            ),
        )


def add_outcome_correction(
    db: sqlite3.Connection,
    outcome_id: int,
    *,
    correction: dict[str, Any],
    reason: str,
) -> int:
    """Append a correction without rewriting the original outcome."""
    if not correction:
        raise ValueError("correction must be non-empty")
    if not reason.strip():
        raise ValueError("reason must be non-empty")
    with db:
        cur = db.execute(
            "INSERT INTO outcome_corrections(outcome_id, created_at, correction_json, reason) VALUES (?, ?, ?, ?)",
            (outcome_id, _utcnow(), json.dumps(correction, ensure_ascii=False, sort_keys=True), reason),
        )
    return int(cur.lastrowid)


def calibration_rows(db: sqlite3.Connection) -> list[sqlite3.Row]:
    return list(db.execute(
        """SELECT p.prediction_id, p.confidence, o.direction_score, o.range_score,
                  o.timing_score, o.error_class
           FROM predictions p JOIN prediction_outcomes o USING(prediction_id)
           ORDER BY p.created_at"""
    ))
