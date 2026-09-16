from __future__ import annotations

import sqlite3
from pathlib import Path

SCHEMA_SQL = r"""
PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS source_registry (
    source_id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    source_type TEXT NOT NULL,
    market_scope TEXT,
    url_or_locator TEXT,
    latency_class TEXT,
    reliability REAL NOT NULL DEFAULT 0.5 CHECK (reliability BETWEEN 0 AND 1),
    notes TEXT,
    UNIQUE(name, source_type, market_scope)
);

CREATE TABLE IF NOT EXISTS observations (
    observation_id INTEGER PRIMARY KEY AUTOINCREMENT,
    ts TEXT NOT NULL,
    available_at TEXT,
    ingested_at TEXT,
    symbol TEXT NOT NULL DEFAULT '005380',
    source_id INTEGER,
    metric TEXT NOT NULL,
    value REAL,
    text_value TEXT,
    unit TEXT,
    venue_scope TEXT,
    reliability REAL NOT NULL DEFAULT 0.5 CHECK (reliability BETWEEN 0 AND 1),
    raw_json TEXT,
    normalization_version TEXT,
    temporal_semantics TEXT NOT NULL DEFAULT 'realized' CHECK(temporal_semantics IN ('realized','scheduled','reference')),
    payload_sha256 TEXT,
    FOREIGN KEY(source_id) REFERENCES source_registry(source_id)
);
CREATE INDEX IF NOT EXISTS idx_obs_symbol_ts ON observations(symbol, ts);
CREATE INDEX IF NOT EXISTS idx_obs_metric_ts ON observations(metric, ts);
CREATE INDEX IF NOT EXISTS idx_obs_available ON observations(symbol, available_at);
CREATE INDEX IF NOT EXISTS idx_obs_payload_sha ON observations(payload_sha256);

CREATE TABLE IF NOT EXISTS normalization_registry (
    normalization_version TEXT PRIMARY KEY,
    feature_name TEXT NOT NULL,
    baseline_window TEXT NOT NULL,
    universe TEXT NOT NULL,
    transform_json TEXT NOT NULL,
    created_at TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS hypotheses (
    hypothesis_id TEXT PRIMARY KEY,
    name TEXT NOT NULL,
    mechanism TEXT NOT NULL,
    status TEXT NOT NULL DEFAULT 'active',
    prior REAL NOT NULL DEFAULT 0.5 CHECK (prior BETWEEN 0 AND 1),
    kill_condition TEXT NOT NULL,
    anti_rescue_rule TEXT NOT NULL,
    created_at TEXT NOT NULL,
    retired_at TEXT
);

CREATE TABLE IF NOT EXISTS evidence (
    evidence_id INTEGER PRIMARY KEY AUTOINCREMENT,
    hypothesis_id TEXT NOT NULL,
    observation_id INTEGER,
    ts TEXT NOT NULL,
    direction INTEGER NOT NULL CHECK(direction IN (-1, 0, 1)),
    weight REAL NOT NULL DEFAULT 1.0,
    note TEXT NOT NULL,
    FOREIGN KEY(hypothesis_id) REFERENCES hypotheses(hypothesis_id),
    FOREIGN KEY(observation_id) REFERENCES observations(observation_id)
);

CREATE TABLE IF NOT EXISTS predictions (
    prediction_id TEXT PRIMARY KEY,
    created_at TEXT NOT NULL,
    symbol TEXT NOT NULL DEFAULT '005380',
    horizon_end TEXT NOT NULL,
    dominant_path TEXT NOT NULL,
    alternative_paths_json TEXT NOT NULL DEFAULT '[]',
    target_low REAL,
    target_high REAL,
    confidence REAL NOT NULL CHECK(confidence BETWEEN 0 AND 1),
    invalidation_json TEXT NOT NULL,
    evidence_snapshot_json TEXT NOT NULL,
    model_version TEXT NOT NULL,
    locked INTEGER NOT NULL DEFAULT 1 CHECK(locked IN (0,1))
);

CREATE TRIGGER IF NOT EXISTS trg_predictions_no_update_locked
BEFORE UPDATE ON predictions
WHEN OLD.locked = 1
BEGIN
    SELECT RAISE(ABORT, 'locked prediction is immutable');
END;

CREATE TRIGGER IF NOT EXISTS trg_predictions_no_delete_locked
BEFORE DELETE ON predictions
WHEN OLD.locked = 1
BEGIN
    SELECT RAISE(ABORT, 'locked prediction is immutable');
END;

CREATE TRIGGER IF NOT EXISTS trg_predictions_insert_locked
BEFORE INSERT ON predictions
WHEN NEW.locked != 1
BEGIN
    SELECT RAISE(ABORT, 'predictions must be inserted locked');
END;

CREATE TABLE IF NOT EXISTS prediction_evidence (
    prediction_id TEXT NOT NULL,
    observation_id INTEGER NOT NULL,
    PRIMARY KEY(prediction_id, observation_id),
    FOREIGN KEY(prediction_id) REFERENCES predictions(prediction_id),
    FOREIGN KEY(observation_id) REFERENCES observations(observation_id)
);

CREATE TRIGGER IF NOT EXISTS trg_prediction_evidence_no_lookahead
BEFORE INSERT ON prediction_evidence
WHEN (SELECT available_at FROM observations WHERE observation_id = NEW.observation_id) IS NULL
  OR julianday((SELECT available_at FROM observations WHERE observation_id = NEW.observation_id))
     > julianday((SELECT created_at FROM predictions WHERE prediction_id = NEW.prediction_id))
BEGIN
    SELECT RAISE(ABORT, 'look-ahead or unknown-availability evidence is forbidden');
END;

CREATE TABLE IF NOT EXISTS prediction_evidence_sets (
    prediction_id TEXT PRIMARY KEY,
    observation_ids_json TEXT NOT NULL,
    sha256 TEXT NOT NULL,
    FOREIGN KEY(prediction_id) REFERENCES predictions(prediction_id)
);

CREATE TRIGGER IF NOT EXISTS trg_prediction_evidence_sealed
BEFORE INSERT ON prediction_evidence
WHEN EXISTS(SELECT 1 FROM prediction_evidence_sets WHERE prediction_id = NEW.prediction_id)
BEGIN
    SELECT RAISE(ABORT, 'prediction evidence set is sealed');
END;

CREATE TRIGGER IF NOT EXISTS trg_prediction_evidence_no_update
BEFORE UPDATE ON prediction_evidence
BEGIN
    SELECT RAISE(ABORT, 'prediction evidence is immutable');
END;

CREATE TRIGGER IF NOT EXISTS trg_prediction_evidence_no_delete
BEFORE DELETE ON prediction_evidence
BEGIN
    SELECT RAISE(ABORT, 'prediction evidence is immutable');
END;

CREATE TRIGGER IF NOT EXISTS trg_evidence_sets_no_update
BEFORE UPDATE ON prediction_evidence_sets
BEGIN
    SELECT RAISE(ABORT, 'prediction evidence set is immutable');
END;

CREATE TRIGGER IF NOT EXISTS trg_evidence_sets_no_delete
BEFORE DELETE ON prediction_evidence_sets
BEGIN
    SELECT RAISE(ABORT, 'prediction evidence set is immutable');
END;

CREATE TABLE IF NOT EXISTS prediction_outcomes (
    outcome_id INTEGER PRIMARY KEY AUTOINCREMENT,
    prediction_id TEXT NOT NULL UNIQUE,
    evaluated_at TEXT NOT NULL,
    actual_path TEXT NOT NULL,
    actual_low REAL,
    actual_high REAL,
    direction_score REAL,
    range_score REAL,
    timing_score REAL,
    invalidation_triggered INTEGER CHECK(invalidation_triggered IN (0,1)),
    error_class TEXT,
    postmortem TEXT NOT NULL,
    FOREIGN KEY(prediction_id) REFERENCES predictions(prediction_id)
);

CREATE TRIGGER IF NOT EXISTS trg_outcomes_no_update
BEFORE UPDATE ON prediction_outcomes
BEGIN
    SELECT RAISE(ABORT, 'prediction outcome is append-only');
END;

CREATE TRIGGER IF NOT EXISTS trg_outcomes_no_delete
BEFORE DELETE ON prediction_outcomes
BEGIN
    SELECT RAISE(ABORT, 'prediction outcome is append-only');
END;

CREATE TABLE IF NOT EXISTS outcome_corrections (
    correction_id INTEGER PRIMARY KEY AUTOINCREMENT,
    outcome_id INTEGER NOT NULL,
    created_at TEXT NOT NULL,
    correction_json TEXT NOT NULL,
    reason TEXT NOT NULL,
    FOREIGN KEY(outcome_id) REFERENCES prediction_outcomes(outcome_id)
);

CREATE TRIGGER IF NOT EXISTS trg_corrections_no_update
BEFORE UPDATE ON outcome_corrections
BEGIN
    SELECT RAISE(ABORT, 'outcome correction is append-only');
END;

CREATE TRIGGER IF NOT EXISTS trg_corrections_no_delete
BEFORE DELETE ON outcome_corrections
BEGIN
    SELECT RAISE(ABORT, 'outcome correction is append-only');
END;

CREATE TABLE IF NOT EXISTS forced_flows (
    flow_id TEXT PRIMARY KEY,
    detected_at TEXT NOT NULL,
    instrument TEXT NOT NULL,
    actor_class TEXT NOT NULL,
    mechanism TEXT NOT NULL,
    shares_low REAL,
    shares_high REAL,
    notional_low REAL,
    notional_high REAL,
    start_ts TEXT,
    end_ts TEXT,
    completion_probability REAL CHECK(completion_probability BETWEEN 0 AND 1),
    source_note TEXT NOT NULL,
    status TEXT NOT NULL DEFAULT 'hypothesis'
);

CREATE TABLE IF NOT EXISTS short_inventory (
    ts TEXT NOT NULL,
    symbol TEXT NOT NULL DEFAULT '005380',
    short_trade_ratio REAL,
    short_trade_value REAL,
    uptick_applied_value REAL,
    uptick_exempt_value REAL,
    borrow_new REAL,
    borrow_return REAL,
    borrow_balance REAL,
    reported_net_short REAL,
    single_stock_futures_oi REAL,
    futures_basis REAL,
    source_note TEXT,
    PRIMARY KEY(ts, symbol)
);

CREATE TABLE IF NOT EXISTS edge_cases (
    edge_case_id TEXT PRIMARY KEY,
    title TEXT NOT NULL,
    trigger_pattern TEXT NOT NULL,
    naive_failure TEXT NOT NULL,
    resolution_rule TEXT NOT NULL,
    severity INTEGER NOT NULL DEFAULT 1 CHECK(severity BETWEEN 1 AND 5),
    last_seen TEXT
);

CREATE TABLE IF NOT EXISTS model_revisions (
    revision_id INTEGER PRIMARY KEY AUTOINCREMENT,
    ts TEXT NOT NULL,
    from_version TEXT NOT NULL,
    to_version TEXT NOT NULL,
    trigger TEXT NOT NULL,
    changed_assumption TEXT NOT NULL,
    affected_prediction_ids_json TEXT NOT NULL DEFAULT '[]'
);
"""


def connect(path: str | Path) -> sqlite3.Connection:
    db = sqlite3.connect(str(path))
    db.row_factory = sqlite3.Row
    db.execute("PRAGMA foreign_keys = ON")
    return db


def _migrate_observation_columns(db: sqlite3.Connection) -> None:
    columns = {row[1] for row in db.execute("PRAGMA table_info(observations)")}
    if "available_at" not in columns:
        db.execute("ALTER TABLE observations ADD COLUMN available_at TEXT")
    if "ingested_at" not in columns:
        db.execute("ALTER TABLE observations ADD COLUMN ingested_at TEXT")
    if "normalization_version" not in columns:
        db.execute("ALTER TABLE observations ADD COLUMN normalization_version TEXT")
    if "temporal_semantics" not in columns:
        db.execute("ALTER TABLE observations ADD COLUMN temporal_semantics TEXT NOT NULL DEFAULT 'realized'")
    if "payload_sha256" not in columns:
        db.execute("ALTER TABLE observations ADD COLUMN payload_sha256 TEXT")


def init_db(path: str | Path) -> sqlite3.Connection:
    db = connect(path)
    db.executescript(SCHEMA_SQL)
    _migrate_observation_columns(db)
    db.commit()
    return db
