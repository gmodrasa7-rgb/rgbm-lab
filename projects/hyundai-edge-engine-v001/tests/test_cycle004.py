from datetime import timedelta
from pathlib import Path
import sqlite3

import pytest

from hyundai_edge.ledger import PredictionSpec, add_prediction
from hyundai_edge.point_in_time import add_observation, parse_aware
from hyundai_edge.revisions import add_revision, ensure_revision_schema, latest_versions_as_of
from hyundai_edge.schema import init_db
from hyundai_edge.scoring import RealizedPoint, score_prediction, store_deterministic_outcome


def test_revision_lineage_reconstructs_value_known_at_each_cutoff(tmp_path: Path):
    db = init_db(tmp_path / "revision.db")
    original = add_observation(
        db,
        ts="2026-09-16T15:30:00+09:00",
        available_at="2026-09-16T16:00:00+09:00",
        metric="reported_short_balance",
        value=1000,
    )
    revised = add_revision(
        db,
        original,
        available_at="2026-09-18T18:00:00+09:00",
        value=1250,
        raw_json='{"revision":2}',
    )

    before = latest_versions_as_of(db, symbol="005380", as_of="2026-09-17T12:00:00+09:00")
    after = latest_versions_as_of(db, symbol="005380", as_of="2026-09-19T12:00:00+09:00")
    before_map = {row["metric"]: row for row in before}
    after_map = {row["metric"]: row for row in after}

    assert before_map["reported_short_balance"]["observation_id"] == original
    assert before_map["reported_short_balance"]["value"] == 1000
    assert after_map["reported_short_balance"]["observation_id"] == revised
    assert after_map["reported_short_balance"]["value"] == 1250


def test_revision_chain_cannot_branch_and_observations_are_immutable(tmp_path: Path):
    db = init_db(tmp_path / "revision.db")
    original = add_observation(
        db,
        ts="2026-09-16T15:30:00+09:00",
        available_at="2026-09-16T16:00:00+09:00",
        metric="borrow_balance",
        value=100,
    )
    ensure_revision_schema(db)
    with pytest.raises(sqlite3.DatabaseError):
        db.execute("UPDATE observations SET value=999 WHERE observation_id=?", (original,))

    add_revision(db, original, available_at="2026-09-17T18:00:00+09:00", value=110)
    with pytest.raises(ValueError):
        add_revision(db, original, available_at="2026-09-18T18:00:00+09:00", value=120)


def _scored_prediction(db, prediction_id: str, *, invalidation=None):
    now = parse_aware("2090-01-01T00:00:00+00:00")
    # The horizon only needs to be in the future relative to prediction creation.
    horizon = "2090-01-01T03:00:00+00:00"
    spec = PredictionSpec(
        horizon_end=horizon,
        dominant_path="recover into 362-363 target band",
        confidence=0.6,
        invalidation=invalidation or {"price_below": 359000},
        evidence_snapshot={"fixture": True},
        target_low=362000,
        target_high=363000,
        reference_price=360000,
        expected_direction="up",
    )
    add_prediction(db, spec, prediction_id=prediction_id)
    created = parse_aware(db.execute(
        "SELECT created_at FROM predictions WHERE prediction_id=?", (prediction_id,)
    ).fetchone()[0])
    return created


def test_deterministic_scoring_rewards_target_hit_without_human_scores(tmp_path: Path):
    db = init_db(tmp_path / "score.db")
    created = _scored_prediction(db, "P-SCORE")
    points = [
        RealizedPoint((created + timedelta(minutes=1)).isoformat(), 360000),
        RealizedPoint((created + timedelta(minutes=20)).isoformat(), 361000),
        RealizedPoint((created + timedelta(minutes=40)).isoformat(), 362500),
    ]
    result = score_prediction(db, "P-SCORE", points)
    assert result.direction_score == 1.0
    assert result.range_score == 1.0
    assert 0.5 <= result.timing_score <= 1.0
    assert result.error_class is None
    assert result.invalidation_triggered is False


def test_deterministic_scoring_flags_wrong_direction_and_invalidation(tmp_path: Path):
    db = init_db(tmp_path / "score.db")
    created = _scored_prediction(db, "P-BAD", invalidation={"price_below": 359000})
    points = [
        RealizedPoint((created + timedelta(minutes=1)).isoformat(), 360000),
        RealizedPoint((created + timedelta(minutes=15)).isoformat(), 358500),
        RealizedPoint((created + timedelta(minutes=30)).isoformat(), 358000),
    ]
    result = score_prediction(db, "P-BAD", points)
    assert result.direction_score == 0.0
    assert result.range_score < 1.0
    assert result.invalidation_triggered is True
    assert result.error_class == "invalidation_triggered"


def test_deterministic_outcome_is_append_only(tmp_path: Path):
    db = init_db(tmp_path / "score.db")
    created = _scored_prediction(db, "P-STORE")
    points = [
        RealizedPoint((created + timedelta(minutes=1)).isoformat(), 360000),
        RealizedPoint((created + timedelta(minutes=30)).isoformat(), 362500),
    ]
    store_deterministic_outcome(db, "P-STORE", points)
    row = db.execute("SELECT * FROM deterministic_outcomes WHERE prediction_id='P-STORE'").fetchone()
    assert row["scoring_version"] == "deterministic-v1"
    with pytest.raises(sqlite3.DatabaseError):
        db.execute("UPDATE deterministic_outcomes SET overall_score=1 WHERE prediction_id='P-STORE'")
    with pytest.raises(sqlite3.IntegrityError):
        store_deterministic_outcome(db, "P-STORE", points)
