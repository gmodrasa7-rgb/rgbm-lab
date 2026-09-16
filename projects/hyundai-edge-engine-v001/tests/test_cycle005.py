from datetime import timedelta
from pathlib import Path
import sqlite3

import pytest

from hyundai_edge.ledger import PredictionSpec, add_prediction
from hyundai_edge.normalization import infer_with_provenance, register_normalization
from hyundai_edge.point_in_time import add_observation, parse_aware
from hyundai_edge.revisions import add_revision, ensure_revision_schema
from hyundai_edge.schema import init_db
from hyundai_edge.scoring import (
    store_deterministic_outcome_from_observations,
    verify_deterministic_outcome_evidence,
)

EVAL_AFTER_HORIZON = "2090-01-01T04:00:00+00:00"


def test_revision_is_atomic_when_lineage_insert_fails(tmp_path: Path):
    db = init_db(tmp_path / "atomic.db")
    original = add_observation(
        db,
        ts="2026-09-16T15:30:00+09:00",
        available_at="2026-09-16T16:00:00+09:00",
        metric="borrow_balance",
        value=100,
    )
    ensure_revision_schema(db)
    db.executescript("""
    CREATE TRIGGER force_revision_failure
    BEFORE INSERT ON observation_revisions
    WHEN NEW.revision_seq = 2
    BEGIN
      SELECT RAISE(ABORT, 'forced lineage failure');
    END;
    """)
    before = db.execute("SELECT COUNT(*) FROM observations").fetchone()[0]
    with pytest.raises(sqlite3.DatabaseError):
        add_revision(db, original, available_at="2026-09-17T18:00:00+09:00", value=110)
    after = db.execute("SELECT COUNT(*) FROM observations").fetchone()[0]
    assert after == before
    assert db.execute("SELECT COUNT(*) FROM observation_revisions").fetchone()[0] == 0


def test_z_feature_requires_registered_matching_normalization(tmp_path: Path):
    db = init_db(tmp_path / "norm.db")
    with pytest.raises(ValueError):
        infer_with_provenance(db, {"short_ratio_z": 1.2}, {})

    register_normalization(
        db,
        normalization_version="short-ratio-20d-v1",
        feature_name="short_ratio_z",
        baseline_window="20 trading days",
        universe="005380 same-symbol history",
        transform={"method": "zscore", "winsor": 3},
    )
    result = infer_with_provenance(
        db,
        {"short_ratio_z": 1.2},
        {"short_ratio_z": "short-ratio-20d-v1"},
    )
    assert result.status == "ok"
    assert db.execute("SELECT COUNT(*) FROM inference_runs").fetchone()[0] == 1

    with pytest.raises(ValueError):
        infer_with_provenance(
            db,
            {"foreign_sell_z": 1.2},
            {"foreign_sell_z": "short-ratio-20d-v1"},
        )


def _prediction(db, prediction_id: str):
    add_prediction(
        db,
        PredictionSpec(
            horizon_end="2090-01-01T03:00:00+00:00",
            dominant_path="recover into 362-363 target band",
            confidence=0.6,
            invalidation={"price_below": 359000},
            evidence_snapshot={"fixture": True},
            target_low=362000,
            target_high=363000,
            reference_price=360000,
            expected_direction="up",
        ),
        prediction_id=prediction_id,
    )
    return parse_aware(db.execute(
        "SELECT created_at FROM predictions WHERE prediction_id=?", (prediction_id,)
    ).fetchone()[0])


def test_deterministic_outcome_can_be_sealed_to_same_feed_observations(tmp_path: Path):
    db = init_db(tmp_path / "outcome.db")
    created = _prediction(db, "P-PROV")
    ids = []
    for i, price in enumerate((360000, 361000, 362500)):
        ts = (created + timedelta(minutes=i + 1)).isoformat()
        ids.append(add_observation(
            db,
            ts=ts,
            available_at=ts,
            metric="price",
            value=price,
            venue_scope="KRX",
        ))
    result = store_deterministic_outcome_from_observations(
        db, "P-PROV", ids, evaluation_as_of=EVAL_AFTER_HORIZON
    )
    assert result.range_score == 1.0
    assert verify_deterministic_outcome_evidence(db, "P-PROV")


def test_mixed_feed_realized_path_is_rejected(tmp_path: Path):
    db = init_db(tmp_path / "outcome.db")
    created = _prediction(db, "P-MIX")
    a = add_observation(
        db,
        ts=(created + timedelta(minutes=1)).isoformat(),
        available_at=(created + timedelta(minutes=1)).isoformat(),
        metric="price", value=360000, venue_scope="KRX",
    )
    b = add_observation(
        db,
        ts=(created + timedelta(minutes=2)).isoformat(),
        available_at=(created + timedelta(minutes=2)).isoformat(),
        metric="price", value=361000, venue_scope="KRX+NXT",
    )
    with pytest.raises(ValueError):
        store_deterministic_outcome_from_observations(
            db, "P-MIX", [a, b], evaluation_as_of=EVAL_AFTER_HORIZON
        )


def test_not_yet_available_outcome_truth_is_rejected(tmp_path: Path):
    db = init_db(tmp_path / "outcome.db")
    created = _prediction(db, "P-FUTURE-TRUTH")
    ts = (created + timedelta(minutes=1)).isoformat()
    obs = add_observation(
        db,
        ts=ts,
        available_at="2091-01-01T00:00:00+00:00",
        metric="price",
        value=362500,
        venue_scope="KRX",
    )
    # A historical evaluator at the 2090 cutoff must not consume a 2091 publication.
    with pytest.raises(ValueError):
        store_deterministic_outcome_from_observations(
            db, "P-FUTURE-TRUTH", [obs], evaluation_as_of=EVAL_AFTER_HORIZON
        )


def test_final_outcome_cannot_be_scored_before_horizon(tmp_path: Path):
    db = init_db(tmp_path / "outcome.db")
    created = _prediction(db, "P-EARLY")
    ts = (created + timedelta(minutes=1)).isoformat()
    obs = add_observation(
        db, ts=ts, available_at=ts, metric="price", value=362500, venue_scope="KRX"
    )
    with pytest.raises(ValueError):
        store_deterministic_outcome_from_observations(
            db, "P-EARLY", [obs], evaluation_as_of="2089-12-31T23:00:00+00:00"
        )
