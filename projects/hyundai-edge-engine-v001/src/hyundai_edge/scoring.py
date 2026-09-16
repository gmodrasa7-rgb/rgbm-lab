from __future__ import annotations

import hashlib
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
    CREATE TABLE IF NOT EXISTS deterministic_outcome_evidence (
        prediction_id TEXT NOT NULL,
        observation_id INTEGER NOT NULL,
        PRIMARY KEY(prediction_id, observation_id),
        FOREIGN KEY(prediction_id) REFERENCES predictions(prediction_id),
        FOREIGN KEY(observation_id) REFERENCES observations(observation_id)
    );
    CREATE TABLE IF NOT EXISTS deterministic_outcome_evidence_sets (
        prediction_id TEXT PRIMARY KEY,
        observation_ids_json TEXT NOT NULL,
        sha256 TEXT NOT NULL,
        metric TEXT NOT NULL,
        venue_scope TEXT,
        evaluation_as_of TEXT,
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
    CREATE TRIGGER IF NOT EXISTS trg_det_evidence_no_update
    BEFORE UPDATE ON deterministic_outcome_evidence
    BEGIN
        SELECT RAISE(ABORT, 'outcome evidence is append-only');
    END;
    CREATE TRIGGER IF NOT EXISTS trg_det_evidence_no_delete
    BEFORE DELETE ON deterministic_outcome_evidence
    BEGIN
        SELECT RAISE(ABORT, 'outcome evidence is append-only');
    END;
    CREATE TRIGGER IF NOT EXISTS trg_det_evidence_set_no_update
    BEFORE UPDATE ON deterministic_outcome_evidence_sets
    BEGIN
        SELECT RAISE(ABORT, 'outcome evidence set is immutable');
    END;
    CREATE TRIGGER IF NOT EXISTS trg_det_evidence_set_no_delete
    BEFORE DELETE ON deterministic_outcome_evidence_sets
    BEGIN
        SELECT RAISE(ABORT, 'outcome evidence set is immutable');
    END;
    CREATE TRIGGER IF NOT EXISTS trg_det_evidence_sealed
    BEFORE INSERT ON deterministic_outcome_evidence
    WHEN EXISTS(SELECT 1 FROM deterministic_outcome_evidence_sets WHERE prediction_id=NEW.prediction_id)
    BEGIN
        SELECT RAISE(ABORT, 'outcome evidence set is sealed');
    END;
    """)
    columns = {row[1] for row in db.execute("PRAGMA table_info(deterministic_outcome_evidence_sets)")}
    if "evaluation_as_of" not in columns:
        db.execute("ALTER TABLE deterministic_outcome_evidence_sets ADD COLUMN evaluation_as_of TEXT")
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
        required_move = float(low) - reference if low is not None and float(low) > reference else fallback
        return _clamp01((close - reference) / required_move)
    if direction == "down":
        required_move = reference - float(high) if high is not None and float(high) < reference else fallback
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


def _insert_outcome(db: sqlite3.Connection, prediction_id: str, points: list[RealizedPoint], score: DeterministicScore) -> None:
    payload = json.dumps([{"ts": p.ts, "price": float(p.price)} for p in points], separators=(",", ":"))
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


def store_deterministic_outcome(db: sqlite3.Connection, prediction_id: str, points: Iterable[RealizedPoint]) -> DeterministicScore:
    """Store an outcome from caller-supplied points. Prefer the sealed-observation variant."""
    ensure_scoring_schema(db)
    materialized = list(points)
    score = score_prediction(db, prediction_id, materialized)
    with db:
        _insert_outcome(db, prediction_id, materialized, score)
    return score


def store_deterministic_outcome_from_observations(
    db: sqlite3.Connection,
    prediction_id: str,
    observation_ids: Iterable[int],
    *,
    metric: str = "price",
    strict_same_venue: bool = True,
    evaluation_as_of: str | None = None,
) -> DeterministicScore:
    """Evaluate and atomically seal the exact observations used as realized truth.

    Final scoring is only allowed after the forecast horizon and only from data that
    was actually available by the declared evaluation cutoff.
    """
    ensure_scoring_schema(db)
    ids = sorted(set(int(x) for x in observation_ids))
    if not ids:
        raise ValueError("outcome observation_ids must be non-empty")
    placeholders = ",".join("?" for _ in ids)
    rows = list(db.execute(
        f"SELECT * FROM observations WHERE observation_id IN ({placeholders}) ORDER BY julianday(ts), observation_id",
        ids,
    ))
    if len(rows) != len(ids):
        found = {int(r["observation_id"]) for r in rows}
        raise ValueError(f"unknown outcome observations: {sorted(set(ids) - found)}")

    prediction = db.execute(
        "SELECT symbol, created_at, horizon_end FROM predictions WHERE prediction_id=?",
        (prediction_id,),
    ).fetchone()
    if prediction is None:
        raise ValueError("unknown prediction")

    cutoff = parse_aware(evaluation_as_of) if evaluation_as_of else datetime.now(timezone.utc)
    horizon_end = parse_aware(prediction["horizon_end"])
    created_at = parse_aware(prediction["created_at"])
    if cutoff < horizon_end:
        raise ValueError("final deterministic outcome cannot be evaluated before horizon_end")
    for row in rows:
        if row["available_at"] is None or parse_aware(row["available_at"]) > cutoff:
            raise ValueError("outcome observation was not yet available at evaluation_as_of")
        event_time = parse_aware(row["ts"])
        if not (created_at <= event_time <= horizon_end):
            raise ValueError("outcome observation lies outside the forecast horizon")

    if any(row["symbol"] != prediction["symbol"] for row in rows):
        raise ValueError("outcome observations must match prediction symbol")
    if any(row["metric"] != metric for row in rows):
        raise ValueError("outcome observations must use the requested metric")
    if any(row["temporal_semantics"] != "realized" for row in rows):
        raise ValueError("outcome price path must use realized observations")
    if any(row["value"] is None for row in rows):
        raise ValueError("outcome observations require numeric values")
    if any(not row["payload_sha256"] for row in rows):
        raise ValueError("outcome observations require content hashes")

    venues = {row["venue_scope"] for row in rows}
    if strict_same_venue and len(venues) > 1:
        raise ValueError(f"mixed venue/feed outcome path is forbidden: {sorted(str(v) for v in venues)}")

    points = [RealizedPoint(row["ts"], float(row["value"])) for row in rows]
    score = score_prediction(db, prediction_id, points)
    seal_items = [(int(row["observation_id"]), row["payload_sha256"]) for row in rows]
    seal_payload = json.dumps(seal_items, separators=(",", ":"))
    evidence_hash = hashlib.sha256(seal_payload.encode("utf-8")).hexdigest()
    venue = next(iter(venues)) if len(venues) == 1 else None

    with db:
        _insert_outcome(db, prediction_id, points, score)
        for observation_id in ids:
            db.execute(
                "INSERT INTO deterministic_outcome_evidence(prediction_id, observation_id) VALUES (?, ?)",
                (prediction_id, observation_id),
            )
        db.execute(
            """INSERT INTO deterministic_outcome_evidence_sets(
                prediction_id, observation_ids_json, sha256, metric, venue_scope, evaluation_as_of
            ) VALUES (?, ?, ?, ?, ?, ?)""",
            (
                prediction_id, json.dumps(ids, separators=(",", ":")), evidence_hash,
                metric, venue, cutoff.isoformat(),
            ),
        )
    return score


def verify_deterministic_outcome_evidence(db: sqlite3.Connection, prediction_id: str) -> bool:
    sealed = db.execute(
        "SELECT observation_ids_json, sha256 FROM deterministic_outcome_evidence_sets WHERE prediction_id=?",
        (prediction_id,),
    ).fetchone()
    if sealed is None:
        return False
    rows = list(db.execute(
        """SELECT o.observation_id, o.payload_sha256
           FROM deterministic_outcome_evidence e
           JOIN observations o USING(observation_id)
           WHERE e.prediction_id=? ORDER BY o.observation_id""",
        (prediction_id,),
    ))
    ids = [int(row["observation_id"]) for row in rows]
    payload = json.dumps([(int(row["observation_id"]), row["payload_sha256"]) for row in rows], separators=(",", ":"))
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()
    return sealed["observation_ids_json"] == json.dumps(ids, separators=(",", ":")) and sealed["sha256"] == digest
