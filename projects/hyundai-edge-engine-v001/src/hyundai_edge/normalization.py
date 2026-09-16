from __future__ import annotations

import hashlib
import json
import sqlite3
from dataclasses import asdict
from datetime import datetime, timezone
from typing import Mapping

from .inference import InferenceResult, infer


def ensure_normalization_schema(db: sqlite3.Connection) -> None:
    db.executescript("""
    CREATE TABLE IF NOT EXISTS normalization_registry (
        normalization_version TEXT PRIMARY KEY,
        feature_name TEXT NOT NULL,
        baseline_window TEXT NOT NULL,
        universe TEXT NOT NULL,
        transform_json TEXT NOT NULL,
        created_at TEXT NOT NULL
    );
    CREATE TRIGGER IF NOT EXISTS trg_normalization_registry_no_update
    BEFORE UPDATE ON normalization_registry
    BEGIN
        SELECT RAISE(ABORT, 'normalization definitions are immutable; create a new version');
    END;
    CREATE TRIGGER IF NOT EXISTS trg_normalization_registry_no_delete
    BEFORE DELETE ON normalization_registry
    BEGIN
        SELECT RAISE(ABORT, 'normalization definitions are immutable');
    END;
    CREATE TABLE IF NOT EXISTS inference_runs (
        inference_run_id INTEGER PRIMARY KEY AUTOINCREMENT,
        created_at TEXT NOT NULL,
        model_version TEXT NOT NULL,
        feature_json TEXT NOT NULL,
        normalization_versions_json TEXT NOT NULL,
        input_sha256 TEXT NOT NULL,
        output_json TEXT NOT NULL
    );
    CREATE TRIGGER IF NOT EXISTS trg_inference_runs_no_update
    BEFORE UPDATE ON inference_runs
    BEGIN
        SELECT RAISE(ABORT, 'inference runs are append-only');
    END;
    CREATE TRIGGER IF NOT EXISTS trg_inference_runs_no_delete
    BEFORE DELETE ON inference_runs
    BEGIN
        SELECT RAISE(ABORT, 'inference runs are append-only');
    END;
    """)
    db.commit()


def register_normalization(
    db: sqlite3.Connection,
    *,
    normalization_version: str,
    feature_name: str,
    baseline_window: str,
    universe: str,
    transform: dict,
) -> None:
    ensure_normalization_schema(db)
    if not normalization_version.strip() or not feature_name.strip():
        raise ValueError("normalization_version and feature_name are required")
    if not baseline_window.strip() or not universe.strip() or not transform:
        raise ValueError("baseline_window, universe and transform are required")
    with db:
        db.execute(
            """INSERT INTO normalization_registry(
                normalization_version, feature_name, baseline_window, universe,
                transform_json, created_at
            ) VALUES (?, ?, ?, ?, ?, ?)""",
            (
                normalization_version, feature_name, baseline_window, universe,
                json.dumps(transform, ensure_ascii=False, sort_keys=True),
                datetime.now(timezone.utc).isoformat(),
            ),
        )


def validate_normalization_provenance(
    db: sqlite3.Connection,
    values: Mapping[str, float],
    normalization_versions: Mapping[str, str],
) -> None:
    ensure_normalization_schema(db)
    for feature in values:
        if not feature.endswith("_z"):
            continue
        version = normalization_versions.get(feature)
        if not version:
            raise ValueError(f"normalized feature {feature} has no normalization version")
        row = db.execute(
            "SELECT * FROM normalization_registry WHERE normalization_version=?",
            (version,),
        ).fetchone()
        if row is None:
            raise ValueError(f"unknown normalization version {version} for {feature}")
        if row["feature_name"] != feature:
            raise ValueError(
                f"normalization version {version} belongs to {row['feature_name']}, not {feature}"
            )

    extras = set(normalization_versions) - set(values)
    if extras:
        raise ValueError(f"normalization versions supplied for absent features: {sorted(extras)}")


def infer_with_provenance(
    db: sqlite3.Connection,
    values: Mapping[str, float],
    normalization_versions: Mapping[str, str],
    *,
    support_threshold: float = 0.55,
    model_version: str = "v0.01-r5",
    store_run: bool = True,
) -> InferenceResult:
    validate_normalization_provenance(db, values, normalization_versions)
    result = infer(values, support_threshold=support_threshold)
    if store_run:
        features_json = json.dumps(dict(values), sort_keys=True, separators=(",", ":"))
        versions_json = json.dumps(dict(normalization_versions), sort_keys=True, separators=(",", ":"))
        digest = hashlib.sha256((features_json + "|" + versions_json + "|" + model_version).encode("utf-8")).hexdigest()
        output = {
            "scores": result.scores,
            "ranking": result.ranking,
            "contradictions": result.contradictions,
            "evidence_mass": result.evidence_mass,
            "status": result.status,
            "calibrated": result.calibrated,
        }
        with db:
            db.execute(
                """INSERT INTO inference_runs(
                    created_at, model_version, feature_json,
                    normalization_versions_json, input_sha256, output_json
                ) VALUES (?, ?, ?, ?, ?, ?)""",
                (
                    datetime.now(timezone.utc).isoformat(), model_version,
                    features_json, versions_json, digest,
                    json.dumps(output, ensure_ascii=False, sort_keys=True),
                ),
            )
    return result
