from __future__ import annotations

import hashlib
import sqlite3

from .point_in_time import add_observation, utc_iso


def ensure_revision_schema(db: sqlite3.Connection) -> None:
    """Create an append-only side table for observation revision lineage."""
    db.executescript("""
    CREATE TABLE IF NOT EXISTS observation_revisions (
        observation_id INTEGER PRIMARY KEY,
        revision_group TEXT NOT NULL,
        revision_seq INTEGER NOT NULL,
        supersedes_observation_id INTEGER,
        FOREIGN KEY(observation_id) REFERENCES observations(observation_id),
        FOREIGN KEY(supersedes_observation_id) REFERENCES observations(observation_id),
        UNIQUE(revision_group, revision_seq),
        UNIQUE(supersedes_observation_id)
    );
    CREATE INDEX IF NOT EXISTS idx_revision_group_seq
      ON observation_revisions(revision_group, revision_seq);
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
    CREATE TRIGGER IF NOT EXISTS trg_revision_links_no_update
    BEFORE UPDATE ON observation_revisions
    BEGIN
        SELECT RAISE(ABORT, 'revision lineage is append-only');
    END;
    CREATE TRIGGER IF NOT EXISTS trg_revision_links_no_delete
    BEFORE DELETE ON observation_revisions
    BEGIN
        SELECT RAISE(ABORT, 'revision lineage is append-only');
    END;
    """)
    db.commit()


def _group_for(row: sqlite3.Row) -> str:
    payload = "|".join(str(row[k] or "") for k in ("symbol", "source_id", "metric", "ts", "venue_scope"))
    return "RG-" + hashlib.sha256(payload.encode("utf-8")).hexdigest()[:20]


def _lineage(db: sqlite3.Connection, observation_id: int) -> tuple[str, int]:
    linked = db.execute(
        "SELECT revision_group, revision_seq FROM observation_revisions WHERE observation_id=?",
        (observation_id,),
    ).fetchone()
    if linked:
        return str(linked["revision_group"]), int(linked["revision_seq"])
    row = db.execute("SELECT * FROM observations WHERE observation_id=?", (observation_id,)).fetchone()
    if row is None:
        raise ValueError("unknown observation")
    return _group_for(row), 1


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
    """Append a corrected value while preserving the exact historical version."""
    ensure_revision_schema(db)
    previous = db.execute(
        "SELECT * FROM observations WHERE observation_id=?",
        (int(supersedes_observation_id),),
    ).fetchone()
    if previous is None:
        raise ValueError("unknown superseded observation")
    if db.execute(
        "SELECT 1 FROM observation_revisions WHERE supersedes_observation_id=?",
        (int(supersedes_observation_id),),
    ).fetchone():
        raise ValueError("revision chains cannot branch; supersede the latest version")
    if utc_iso(available_at) <= utc_iso(previous["available_at"]):
        raise ValueError("revision must become available after the version it supersedes")

    group, seq = _lineage(db, int(supersedes_observation_id))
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
        normalization_version=previous["normalization_version"] if normalization_version is None else normalization_version,
        temporal_semantics=previous["temporal_semantics"],
    )

    with db:
        # The original receives its lineage record only once; its observation payload remains untouched.
        db.execute(
            "INSERT OR IGNORE INTO observation_revisions(observation_id, revision_group, revision_seq, supersedes_observation_id) VALUES (?, ?, ?, NULL)",
            (int(supersedes_observation_id), group, seq),
        )
        db.execute(
            "INSERT INTO observation_revisions(observation_id, revision_group, revision_seq, supersedes_observation_id) VALUES (?, ?, ?, ?)",
            (new_id, group, seq + 1, int(supersedes_observation_id)),
        )
    return new_id


def latest_versions_as_of(db: sqlite3.Connection, *, symbol: str, as_of: str) -> list[sqlite3.Row]:
    """Return exactly the observation version that was known at a historical cutoff."""
    ensure_revision_schema(db)
    cutoff = utc_iso(as_of)
    rows = list(db.execute(
        """SELECT o.*, r.revision_group, r.revision_seq
           FROM observations o
           LEFT JOIN observation_revisions r ON r.observation_id=o.observation_id
           WHERE o.symbol=? AND o.available_at IS NOT NULL
             AND julianday(o.available_at) <= julianday(?)
           ORDER BY julianday(o.available_at), o.observation_id""",
        (symbol, cutoff),
    ))
    best: dict[str, sqlite3.Row] = {}
    for row in rows:
        group = row["revision_group"] or f"OBS-{row['observation_id']}"
        current = best.get(group)
        seq = int(row["revision_seq"] or 1)
        if current is None or (seq, row["available_at"], row["observation_id"]) > (
            int(current["revision_seq"] or 1), current["available_at"], current["observation_id"]
        ):
            best[group] = row
    return sorted(best.values(), key=lambda r: (r["available_at"], r["observation_id"]))
