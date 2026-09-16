from __future__ import annotations

import hashlib
import sqlite3
from typing import Any

from .point_in_time import add_observation, utc_iso


def ensure_revision_schema(db: sqlite3.Connection) -> None:
    cols = {row[1] for row in db.execute("PRAGMA table_info(observations)")}
    if "revision_group" not in cols:
        db.execute("ALTER TABLE observations ADD COLUMN revision_group TEXT")
    if "revision_seq" not in cols:
        db.execute("ALTER TABLE observations ADD COLUMN revision_seq INTEGER NOT NULL DEFAULT 1")
    if "supersedes_observation_id" not in cols:
        db.execute("ALTER TABLE observations ADD COLUMN supersedes_observation_id INTEGER")
    db.execute("CREATE INDEX IF NOT EXISTS idx_obs_revision_group ON observations(revision_group, revision_seq)")
    db.executescript("""
    CREATE TRIGGER IF NOT EXISTS trg_observations_no_update
    BEFORE UPDATE ON observations
    BEGIN
        SELECT RAISE(ABORT, 'observations are append-only; insert a revision instead');
    END;
    CREATE TRIGGER IF NOT EXISTS trg_observations_no_delete
    BEFORE DELETE ON observations
    BEGIN
        SELECT RAISE(ABORT, 'observations are append-only');
    END;
    """)
    db.commit()


def _default_group(row: sqlite3.Row) -> str:
    payload = "|".join(str(row[k] or "") for k in ("symbol", "source_id", "metric", "ts", "venue_scope"))
    return "RG-" + hashlib.sha256(payload.encode("utf-8")).hexdigest()[:20]


def add_revision(
    db: sqlite3.Connection,
    supersedes_observation_id: int,
    *,
    available_at: str,
    value: float | None = None,
    text_value: str | None = None,
    reliability: float | None = None,
    raw_json: str | None = None,
    normalization_version: str | None = None,
) -> int:
    """Append a corrected version of an observation without rewriting history."""
    ensure_revision_schema(db)
    previous = db.execute(
        "SELECT * FROM observations WHERE observation_id=?",
        (int(supersedes_observation_id),),
    ).fetchone()
    if previous is None:
        raise ValueError("unknown superseded observation")

    if db.execute(
        "SELECT 1 FROM observations WHERE supersedes_observation_id=? LIMIT 1",
        (int(supersedes_observation_id),),
    ).fetchone():
        raise ValueError("revision chains cannot branch; supersede the latest version")

    if utc_iso(available_at) <= utc_iso(previous["available_at"]):
        raise ValueError("revision must become available after the version it supersedes")

    group = previous["revision_group"] or _default_group(previous)
    seq = int(previous["revision_seq"] or 1) + 1

    # add_observation owns temporal validation and payload hashing.
    new_id = add_observation(
        db,
        ts=previous["ts"],
        available_at=available_at,
        metric=previous["metric"],
        value=previous["value"] if value is None else value,
        text_value=previous["text_value"] if text_value is None else text_value,
        symbol=previous["symbol"],
        source_id=previous["source_id"],
        unit=previous["unit"],
        venue_scope=previous["venue_scope"],
        reliability=float(previous["reliability"] if reliability is None else reliability),
        raw_json=previous["raw_json"] if raw_json is None else raw_json,
        normalization_version=(previous["normalization_version"] if normalization_version is None else normalization_version),
        temporal_semantics=previous["temporal_semantics"],
    )

    # Temporarily drop append-only trigger only inside this migration-owned transaction
    # to stamp lineage on the just-created row and legacy predecessor. Historical values
    # themselves are never changed.
    with db:
        db.execute("DROP TRIGGER IF EXISTS trg_observations_no_update")
        if previous["revision_group"] is None:
            db.execute(
                "UPDATE observations SET revision_group=?, revision_seq=1 WHERE observation_id=?",
                (group, int(supersedes_observation_id)),
            )
        db.execute(
            "UPDATE observations SET revision_group=?, revision_seq=?, supersedes_observation_id=? WHERE observation_id=?",
            (group, seq, int(supersedes_observation_id), new_id),
        )
        db.executescript("""
        CREATE TRIGGER IF NOT EXISTS trg_observations_no_update
        BEFORE UPDATE ON observations
        BEGIN
            SELECT RAISE(ABORT, 'observations are append-only; insert a revision instead');
        END;
        """)
    return new_id


def latest_versions_as_of(db: sqlite3.Connection, *, symbol: str, as_of: str) -> list[sqlite3.Row]:
    """Return the version of each logical observation that was actually known at as_of."""
    ensure_revision_schema(db)
    cutoff = utc_iso(as_of)
    rows = list(db.execute(
        """SELECT * FROM observations
           WHERE symbol=? AND available_at IS NOT NULL
             AND julianday(available_at) <= julianday(?)
           ORDER BY julianday(available_at), observation_id""",
        (symbol, cutoff),
    ))
    best: dict[str, sqlite3.Row] = {}
    for row in rows:
        group = row["revision_group"] or f"OBS-{row['observation_id']}"
        current = best.get(group)
        if current is None or (int(row["revision_seq"] or 1), row["available_at"], row["observation_id"]) > (
            int(current["revision_seq"] or 1), current["available_at"], current["observation_id"]
        ):
            best[group] = row
    return sorted(best.values(), key=lambda r: (r["available_at"], r["observation_id"]))
