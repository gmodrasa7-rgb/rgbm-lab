from __future__ import annotations

import json
import sqlite3
from dataclasses import dataclass
from datetime import datetime, timezone
from math import isfinite
from typing import Iterable

from .point_in_time import parse_aware

SCORING_VERSION = "deterministic-v1"


@dataclass(frozen=True)
class RealizedPoint:
    ts: str
    price: float


@dataclass(frozen=True)
class DeterministicScore:
    direction_score: float
    range_score: float
    timing_score: float
    overall_score: float
    invalidation_triggered: bool
    error_class: str | None
    actual_low: float
    actual_high: float
    actual_close: float
    target_first_hit_at: str | None


def ensure_scoring_schema(db: sqlite3.Connection) -> None:
    db.executescript("""
    CREATE TABLE IF NOT EXISTS deterministic_outcomes (
        deterministic_outcome_id INTEGER PRIMARY KEY AUTOINCREMENT,
        prediction_id TEXT NOT NULL UNIQUE,
        evaluated_at TEXT NOT NULL,
        realized_path_json TEXT NOT NULL,
        scoring_version TEXT NOT NULL,
        direction_score REAL NOT NULL CHECK(direction_score BETWEEN 0 AND 1),
        range_score REAL NOT NULL CHECK(range_score BETWEEN 0 AND 1),
        timing_score REAL NOT NULL CHECK(timing_score BETWEEN 0 AND 1),
        overall_score REAL NOT NULL CHECK(overall_score BETWEEN 0 AND 1),
        invalidation_triggered INTEGER NOT NULL CHECK(invalidation_triggered IN (0,1)),
        error_class TEXT,
        actual_low REAL NOT NULL,
        actual_high REAL NOT NULL,
        actual_close REAL NOT NULL,
        target_first_hit_at TEXT,
        FOREIGN KEY(prediction_id) REFERENCES predictions(prediction_id)
    );
    CREATE TRIGGER IF NOT EXISTS trg_deterministic_outcomes_no_update
    BEFORE UPDATE ON deterministic_outcomes
    BEGIN
        SELECT RAISE(ABORT, 'deterministic outcomes are append-only');
    END;
    CREATE TRIGGER IF NOT EXISTS trg_deterministic_outcomes_no_delete
    BEFORE DELETE ON deterministic_outcomes
    BEGIN
        SELECT RAISE(ABORT, 'deterministic outcomes are append-only');
    END;
    """)
    db.commit()


def _clamp01(value: float) -> float:
    return max(0.0, min(1.0, float(value)))


def _load_contract(row: sqlite3.Row) -> dict:
    snapshot = json.loads(row["evidence_snapshot_json"])
    contract = snapshot.get("_scoring_contract")
    if not isinstance(contract, dict):
        raise ValueError("prediction has no deterministic scoring contract")
    required = {"reference_price", "expected_direction", "scoring_version"}
    if not required.issubset(contract):
        raise ValueError("incomplete scoring contract")
    return contract


def _validated_path(points: Iterable[RealizedPoint], *, start: str, end: str) -> list[tuple[datetime, float]]:
    start_dt = parse_aware(start)
    end_dt = parse_aware(end)
    if end_dt <= start_dt:
        raise ValueError("prediction horizon must end after creation")
    result: list[tuple[datetime, float]] = []
    for point in points:
        dt = parse_aware(point.ts)
        price = float(point.price)
        if not isfinite(price) or price <= 0:
            raise ValueError("realized prices must be finite and positive")
        if start_dt <= dt <= end_dt:
            result.append((dt, price))
    result.sort(key=lambda item: item[0])
    if not result:
        raise ValueError("realized path has no points inside the forecast horizon")
    if len({dt for dt, _ in result}) != len(result):
        raise ValueError("duplicate realized timestamps are forbidden")
    return result


def _target_distance(price: float, low: float | None, high: float | None) -> float:
    if low is None and high is None:
        return 0.0
    if low is None:
        return max(0.0, price - float(high))
    if high is None:
        return max(0.0, float(low) - price)
    if low <= price <= high:
        return 0.0
    return min(abs(price - low), abs(price - high))


def _in_target(price: float, low: float | None, high: float | None) -> bool:
    if low is None and high is None:
        return False
    if low is None:
        return price <= float(high)
    if high is None:
        return price >= float(low)
    return float(low) <= price <= float(high)


def _direction_score(direction: str, reference: float, close: float, low: float | None, high: float | None) -> float:
    fallback = max(reference * 0.01, 1.0)
    if direction == "up":
        if low is not None and float(low) > reference:
            required_move = float(low) - reference
        else:
            required_move = fallback
        return _clamp01((close - reference) / required_move)
    if direction == "down":
        if high is not None and float(high) < reference:
            required_move = reference - float(high)
        else:
            required_move = fallback
        return _clamp01((reference - close) / required_move)
    if direction == "range":
        if low is None or high is None:
            raise ValueError("range prediction requires target_low and target_high")
        if float(low) <= close <= float(high):
            return 1.0
        distance = min(abs(close - float(low)), abs(close - float(high)))
        return _clamp01(1.0 - distance / fallback)
    raise ValueError("unknown expected_direction")


def _range_score(prices: list[float], reference: float, low: float | None, high: float | None) -> float:
    if low is None and high is None:
        return 0.0
    if any(_in_target(price, low, high) for price in prices):
        return 1.0
    nearest = min(_target_distance(price, low, high) for price in prices)
    width = abs(float(high) - float(low)) if low is not None and high is not None else 0.0
    tolerance = max(width, reference * 0.01, 1.0)
    return _clamp01(1.0 - nearest / tolerance)


def _price_invalidation(prices: list[float], invalidation: dict) -> bool:
    floor = invalidation.get("price_below")
    ceiling = invalidation.get("price_above")
    if floor is not None and min(prices) < float(floor):
        return True
    if ceiling is not None and max(prices) > float(ceiling):
        return True
    return False


def score_prediction(db: sqlite3.Connection, prediction_id: str, points: Iterable[RealizedPoint]) -> DeterministicScore:
    row = db.execute("SELECT * FROM predictions WHERE prediction_id=?", (prediction_id,)).fetchone()
    if row is None:
        raise ValueError("unknown prediction")
    contract = _load_contract(row)
    path = _validated_path(points, start=row["created_at"], end=row["horizon_end"])
    prices = [price for _, price in path]
    reference = float(contract["reference_price"])
    low = contract.get("target_low")
    high = contract.get("target_high")

    d_score = _direction_score(str(contract["expected_direction"]), reference, prices[-1], low, high)
    r_score = _range_score(prices, reference, low, high)

    first_hit: datetime | None = next((dt for dt, price in path if _in_target(price, low, high)), None)
    start_dt = parse_aware(row["created_at"])
    end_dt = parse_aware(row["horizon_end"])
    if first_hit is None:
        t_score = 0.0
    else:
        elapsed = max(0.0, (first_hit - start_dt).total_seconds())
        total = max(1.0, (end_dt - start_dt).total_seconds())
        # Fixed rule: a hit by the deadline scores at least 0.5; earlier hits score higher.
        t_score = _clamp01(1.0 - 0.5 * elapsed / total)

    invalidation = json.loads(row["invalidation_json"])
    invalidated = _price_invalidation(prices, invalidation)
    overall = _clamp01(0.4 * d_score + 0.4 * r_score + 0.2 * t_score)

    if invalidated:
        error_class = "invalidation_triggered"
    elif d_score < 0.25:
        error_class = "wrong_direction"
    elif r_score < 0.25:
        error_class = "target_miss"
    elif t_score == 0:
        error_class = "timing_miss"
    else:
        error_class = None

    return DeterministicScore(
        direction_score=d_score,
        range_score=r_score,
        timing_score=t_score,
        overall_score=overall,
        invalidation_triggered=invalidated,
        error_class=error_class,
        actual_low=min(prices),
        actual_high=max(prices),
        actual_close=prices[-1],
        target_first_hit_at=first_hit.isoformat() if first_hit else None,
    )


def store_deterministic_outcome(db: sqlite3.Connection, prediction_id: str, points: Iterable[RealizedPoint]) -> DeterministicScore:
    ensure_scoring_schema(db)
    materialized = list(points)
    score = score_prediction(db, prediction_id, materialized)
    payload = json.dumps([{"ts": p.ts, "price": float(p.price)} for p in materialized], separators=(",", ":"))
    with db:
        db.execute(
            """INSERT INTO deterministic_outcomes(
                prediction_id, evaluated_at, realized_path_json, scoring_version,
                direction_score, range_score, timing_score, overall_score,
                invalidation_triggered, error_class, actual_low, actual_high,
                actual_close, target_first_hit_at
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)""",
            (
                prediction_id, datetime.now(timezone.utc).isoformat(), payload, SCORING_VERSION,
                score.direction_score, score.range_score, score.timing_score, score.overall_score,
                int(score.invalidation_triggered), score.error_class, score.actual_low,
                score.actual_high, score.actual_close, score.target_first_hit_at,
            ),
        )
    return score
