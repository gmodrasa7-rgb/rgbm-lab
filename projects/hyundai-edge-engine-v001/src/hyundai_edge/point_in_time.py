from __future__ import annotations

import hashlib
import json
import sqlite3
from datetime import datetime, timezone
from math import isfinite
from typing import Iterable


def parse_aware(value: str) -> datetime:
    try:
        dt = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError as exc:
        raise ValueError(f"invalid ISO-8601 timestamp: {value}") from exc
    if dt.tzinfo is None:
        raise ValueError("timestamp must include timezone offset")
    return dt.astimezone(timezone.utc)


def utc_iso(value: str) -> str:
    return parse_aware(value).isoformat()


def add_observation(
    db: sqlite3.Connection,
    *,
    ts: str,
    available_at: str,
    metric: str,
    value: float | None = None,
    text_value: str | None = None,
    symbol: str = "005380",
    source_id: int | None = None,
    unit: str | None = None,
    venue_scope: str | None = None,
    reliability: float = 0.5,
    raw_json: str | None = None,
    normalization_version: str | None = None,
) -> int:
    event_dt = parse_aware(ts)
    avail_dt = parse_aware(available_at)
    if avail_dt < event_dt:
        raise ValueError("available_at cannot precede event ts")
    if not 0 <= reliability <= 1:
        raise ValueError("reliability must be in [0,1]")
    if value is not None and not isfinite(float(value)):
        raise ValueError("observation value must be finite")

    with db:
        cur = db.execute(
            """INSERT INTO observations(
                ts, available_at, ingested_at, symbol, source_id, metric, value,
                text_value, unit, venue_scope, reliability, raw_json, normalization_version
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)""",
            (
                event_dt.isoformat(), avail_dt.isoformat(), datetime.now(timezone.utc).isoformat(),
                symbol, source_id, metric, value, text_value, unit, venue_scope,
                reliability, raw_json, normalization_version,
            ),
        )
    return int(cur.lastrowid)


def point_in_time_observations(db: sqlite3.Connection, *, symbol: str, as_of: str) -> list[sqlite3.Row]:
    cutoff = utc_iso(as_of)
    return list(db.execute(
        """SELECT * FROM observations
           WHERE symbol = ?
             AND available_at IS NOT NULL
             AND julianday(available_at) <= julianday(?)
           ORDER BY julianday(ts), observation_id""",
        (symbol, cutoff),
    ))


def build_evidence_set(
    db: sqlite3.Connection,
    observation_ids: Iterable[int],
    *,
    as_of: str,
) -> tuple[list[int], str]:
    ids = sorted(set(int(x) for x in observation_ids))
    if not ids:
        return [], hashlib.sha256(b"[]").hexdigest()

    cutoff = utc_iso(as_of)
    placeholders = ",".join("?" for _ in ids)
    rows = list(db.execute(
        f"""SELECT observation_id, available_at FROM observations
            WHERE observation_id IN ({placeholders})""",
        ids,
    ))
    found = {int(r["observation_id"]) for r in rows}
    missing = set(ids) - found
    if missing:
        raise ValueError(f"unknown observation ids: {sorted(missing)}")

    future_or_unknown: list[int] = []
    for row in rows:
        if row["available_at"] is None:
            future_or_unknown.append(int(row["observation_id"]))
            continue
        is_future = db.execute(
            "SELECT julianday(?) > julianday(?)",
            (row["available_at"], cutoff),
        ).fetchone()[0]
        if is_future:
            future_or_unknown.append(int(row["observation_id"]))
    if future_or_unknown:
        raise ValueError(f"look-ahead/unknown-availability observations are forbidden: {future_or_unknown}")

    payload = json.dumps(ids, separators=(",", ":"))
    return ids, hashlib.sha256(payload.encode("utf-8")).hexdigest()


def verify_prediction_evidence(db: sqlite3.Connection, prediction_id: str) -> bool:
    sealed = db.execute(
        "SELECT observation_ids_json, sha256 FROM prediction_evidence_sets WHERE prediction_id=?",
        (prediction_id,),
    ).fetchone()
    if sealed is None:
        return False

    ids = [int(row[0]) for row in db.execute(
        "SELECT observation_id FROM prediction_evidence WHERE prediction_id=? ORDER BY observation_id",
        (prediction_id,),
    )]
    payload = json.dumps(ids, separators=(",", ":"))
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()
    return payload == sealed["observation_ids_json"] and digest == sealed["sha256"]
