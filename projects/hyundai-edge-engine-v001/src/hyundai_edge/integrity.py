from __future__ import annotations

import hashlib
import json
import sqlite3
from dataclasses import dataclass

from .forced_flow_research import ensure_forced_flow_research_schema, verify_forced_flow_run
from .point_in_time import verify_prediction_evidence
from .scoring import ensure_scoring_schema, verify_deterministic_outcome_evidence


@dataclass(frozen=True)
class IntegrityViolation:
    code: str
    severity: str
    object_type: str
    object_id: str
    detail: str


@dataclass(frozen=True)
class IntegrityReport:
    passed: bool
    violations: tuple[IntegrityViolation, ...]
    checked_predictions: int
    checked_deterministic_outcomes: int
    checked_inference_runs: int
    checked_forced_flow_runs: int

    @property
    def fatal_count(self) -> int:
        return sum(v.severity == "fatal" for v in self.violations)


def _table_exists(db: sqlite3.Connection, table: str) -> bool:
    return db.execute(
        "SELECT 1 FROM sqlite_master WHERE type='table' AND name=?",
        (table,),
    ).fetchone() is not None


def _prediction_violations(db: sqlite3.Connection) -> list[IntegrityViolation]:
    issues: list[IntegrityViolation] = []
    for row in db.execute("SELECT prediction_id, locked FROM predictions ORDER BY created_at"):
        pid = str(row["prediction_id"])
        if int(row["locked"]) != 1:
            issues.append(IntegrityViolation(
                "PREDICTION_UNLOCKED", "fatal", "prediction", pid,
                "research predictions must remain locked after creation",
            ))
        if not verify_prediction_evidence(db, pid):
            issues.append(IntegrityViolation(
                "PREDICTION_EVIDENCE_UNSEALED", "fatal", "prediction", pid,
                "prediction evidence set is missing or hash verification failed",
            ))
    return issues


def _outcome_violations(db: sqlite3.Connection) -> list[IntegrityViolation]:
    issues: list[IntegrityViolation] = []
    ensure_scoring_schema(db)
    for row in db.execute(
        """SELECT d.prediction_id, d.evaluated_at, p.horizon_end
           FROM deterministic_outcomes d JOIN predictions p USING(prediction_id)
           ORDER BY d.deterministic_outcome_id"""
    ):
        pid = str(row["prediction_id"])
        if not verify_deterministic_outcome_evidence(db, pid):
            issues.append(IntegrityViolation(
                "OUTCOME_EVIDENCE_UNSEALED", "fatal", "deterministic_outcome", pid,
                "deterministic outcome is not sealed to hashed source observations",
            ))
        sealed = db.execute(
            "SELECT evaluation_as_of FROM deterministic_outcome_evidence_sets WHERE prediction_id=?",
            (pid,),
        ).fetchone()
        if sealed is None or not sealed["evaluation_as_of"]:
            issues.append(IntegrityViolation(
                "OUTCOME_ASOF_MISSING", "fatal", "deterministic_outcome", pid,
                "evaluation knowledge cutoff is missing",
            ))
        elif db.execute(
            "SELECT julianday(?) < julianday(?)",
            (sealed["evaluation_as_of"], row["horizon_end"]),
        ).fetchone()[0]:
            issues.append(IntegrityViolation(
                "OUTCOME_PREMATURE", "fatal", "deterministic_outcome", pid,
                "final outcome was evaluated before forecast horizon ended",
            ))
    return issues


def _inference_violations(db: sqlite3.Connection) -> list[IntegrityViolation]:
    issues: list[IntegrityViolation] = []
    if not _table_exists(db, "inference_runs"):
        return issues
    for row in db.execute("SELECT * FROM inference_runs ORDER BY inference_run_id"):
        run_id = str(row["inference_run_id"])
        try:
            features = json.loads(row["feature_json"])
            versions = json.loads(row["normalization_versions_json"])
        except json.JSONDecodeError:
            issues.append(IntegrityViolation(
                "INFERENCE_JSON_CORRUPT", "fatal", "inference_run", run_id,
                "stored feature/normalization JSON cannot be decoded",
            ))
            continue

        expected_digest = hashlib.sha256(
            (
                json.dumps(features, sort_keys=True, separators=(",", ":"))
                + "|"
                + json.dumps(versions, sort_keys=True, separators=(",", ":"))
                + "|"
                + str(row["model_version"])
            ).encode("utf-8")
        ).hexdigest()
        if expected_digest != row["input_sha256"]:
            issues.append(IntegrityViolation(
                "INFERENCE_HASH_MISMATCH", "fatal", "inference_run", run_id,
                "stored inference inputs do not match sealed SHA-256",
            ))

        for feature in features:
            if not feature.endswith("_z"):
                continue
            version = versions.get(feature)
            if not version:
                issues.append(IntegrityViolation(
                    "NORMALIZATION_VERSION_MISSING", "fatal", "inference_run", run_id,
                    f"{feature} has no normalization version",
                ))
                continue
            definition = db.execute(
                "SELECT feature_name FROM normalization_registry WHERE normalization_version=?",
                (version,),
            ).fetchone()
            if definition is None:
                issues.append(IntegrityViolation(
                    "NORMALIZATION_VERSION_UNKNOWN", "fatal", "inference_run", run_id,
                    f"{feature} references unknown normalization version {version}",
                ))
            elif definition["feature_name"] != feature:
                issues.append(IntegrityViolation(
                    "NORMALIZATION_FEATURE_MISMATCH", "fatal", "inference_run", run_id,
                    f"{version} belongs to {definition['feature_name']}, not {feature}",
                ))
    return issues


def _forced_flow_violations(db: sqlite3.Connection) -> list[IntegrityViolation]:
    issues: list[IntegrityViolation] = []
    ensure_forced_flow_research_schema(db)
    for row in db.execute("SELECT forced_flow_run_id FROM forced_flow_runs ORDER BY forced_flow_run_id"):
        run_id = int(row["forced_flow_run_id"])
        if not verify_forced_flow_run(db, run_id):
            issues.append(IntegrityViolation(
                "FORCED_FLOW_HASH_MISMATCH", "fatal", "forced_flow_run", str(run_id),
                "forced-flow estimate no longer verifies against exact source observation hashes/config",
            ))
    return issues


def integrity_check(db: sqlite3.Connection) -> IntegrityReport:
    prediction_count = db.execute("SELECT COUNT(*) FROM predictions").fetchone()[0]
    ensure_scoring_schema(db)
    ensure_forced_flow_research_schema(db)
    outcome_count = db.execute("SELECT COUNT(*) FROM deterministic_outcomes").fetchone()[0]
    inference_count = (
        db.execute("SELECT COUNT(*) FROM inference_runs").fetchone()[0]
        if _table_exists(db, "inference_runs") else 0
    )
    forced_flow_count = db.execute("SELECT COUNT(*) FROM forced_flow_runs").fetchone()[0]
    issues = (
        _prediction_violations(db)
        + _outcome_violations(db)
        + _inference_violations(db)
        + _forced_flow_violations(db)
    )
    return IntegrityReport(
        passed=not any(v.severity == "fatal" for v in issues),
        violations=tuple(issues),
        checked_predictions=int(prediction_count),
        checked_deterministic_outcomes=int(outcome_count),
        checked_inference_runs=int(inference_count),
        checked_forced_flow_runs=int(forced_flow_count),
    )


def assert_research_integrity(db: sqlite3.Connection) -> IntegrityReport:
    report = integrity_check(db)
    if not report.passed:
        summary = "; ".join(f"{v.code}:{v.object_type}:{v.object_id}" for v in report.violations)
        raise RuntimeError(f"research integrity gate failed: {summary}")
    return report


def promotion_eligible_prediction_ids(db: sqlite3.Connection) -> tuple[str, ...]:
    """Return only forecasts with sealed ex-ante evidence and sealed deterministic outcomes."""
    report = integrity_check(db)
    bad_prediction_ids = {
        v.object_id
        for v in report.violations
        if v.object_type in {"prediction", "deterministic_outcome"}
    }
    rows = db.execute(
        """SELECT p.prediction_id
           FROM predictions p
           JOIN deterministic_outcomes d USING(prediction_id)
           JOIN deterministic_outcome_evidence_sets s USING(prediction_id)
           ORDER BY p.created_at"""
    )
    return tuple(str(row["prediction_id"]) for row in rows if str(row["prediction_id"]) not in bad_prediction_ids)
