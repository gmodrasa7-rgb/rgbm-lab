from __future__ import annotations

import json
import sqlite3
import uuid
from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Any


@dataclass(frozen=True)
class PredictionSpec:
    horizon_end: str
    dominant_path: str
    confidence: float
    invalidation: dict[str, Any]
    evidence_snapshot: dict[str, Any]
    target_low: float | None = None
    target_high: float | None = None
    alternatives: tuple[str, ...] = ()
    symbol: str = "005380"
    model_version: str = "v0.01"


def _utcnow() -> str:
    return datetime.now(timezone.utc).isoformat()


def add_prediction(db: sqlite3.Connection, spec: PredictionSpec, *, prediction_id: str | None = None) -> str:
    if not 0 <= spec.confidence <= 1:
        raise ValueError("confidence must be in [0, 1]")
    pid = prediction_id or f"P-{uuid.uuid4().hex[:12]}"
    db.execute(
        """INSERT INTO predictions(
            prediction_id, created_at, symbol, horizon_end, dominant_path,
            alternative_paths_json, target_low, target_high, confidence,
            invalidation_json, evidence_snapshot_json, model_version, locked
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, 1)""",
        (
            pid, _utcnow(), spec.symbol, spec.horizon_end, spec.dominant_path,
            json.dumps(spec.alternatives, ensure_ascii=False), spec.target_low, spec.target_high,
            spec.confidence, json.dumps(spec.invalidation, ensure_ascii=False, sort_keys=True),
            json.dumps(spec.evidence_snapshot, ensure_ascii=False, sort_keys=True), spec.model_version,
        ),
    )
    db.commit()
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
    # No narrative rescue: the original prediction row stays unchanged.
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
    db.commit()


def calibration_rows(db: sqlite3.Connection) -> list[sqlite3.Row]:
    return list(db.execute(
        """SELECT p.prediction_id, p.confidence, o.direction_score, o.range_score,
                  o.timing_score, o.error_class
           FROM predictions p JOIN prediction_outcomes o USING(prediction_id)
           ORDER BY p.created_at"""
    ))
