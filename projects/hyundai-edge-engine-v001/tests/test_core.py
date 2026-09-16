from pathlib import Path
import sqlite3
import pytest

from hyundai_edge.edge_cases import seed_edge_cases
from hyundai_edge.features import FlowWindow, absorption_score, sell_efficiency
from hyundai_edge.inference import infer
from hyundai_edge.ledger import PredictionSpec, add_prediction, evaluate_prediction
from hyundai_edge.schema import init_db


def valid_spec(**overrides):
    data = dict(
        horizon_end="2026-09-16T15:30:00+09:00",
        dominant_path="retest 359-360 then recover toward 360-362",
        confidence=0.50,
        invalidation={"below_359_minutes": 5, "program_net_sell": -110000},
        evidence_snapshot={"program_net_sell": -98008},
        target_low=358500,
        target_high=362000,
    )
    data.update(overrides)
    return PredictionSpec(**data)


def test_sell_efficiency_matches_known_2026_09_16_window():
    w = FlowWindow(365000, 361000, -92356, -98008, minutes=42)
    v = sell_efficiency(w)
    assert v is not None
    assert 700 < v < 710


def test_sell_efficiency_is_negative_if_price_rises_despite_more_program_selling():
    assert sell_efficiency(FlowWindow(360000, 362000, -90000, -100000)) == -200


def test_absorption_higher_when_price_holds_under_selling():
    hold = FlowWindow(360000, 360000, -90000, -100000, minutes=10)
    fall = FlowWindow(360000, 356000, -90000, -100000, minutes=10)
    assert absorption_score(hold) > absorption_score(fall)


def test_no_evidence_has_no_fake_ranking():
    r = infer({})
    assert r.status == "insufficient_evidence"
    assert r.ranking == ()


def test_completed_forced_flow_decays_instead_of_staying_high():
    r = infer({"forced_flow_known": 1.0, "forced_flow_completion": 1.0})
    assert r.scores["forced_flow"] < 0.5


def test_forced_flow_can_rank_over_short_when_active_and_known():
    r = infer({
        "forced_flow_known": 1.0,
        "forced_flow_completion": 0.0,
        "institution_sell_z": 1.0,
        "short_ratio_z": 0.2,
        "borrow_balance_delta_z": -0.5,
    })
    assert r.ranking[0] == "forced_flow"


def test_mixed_short_inventory_is_flagged():
    r = infer({"short_ratio_z": 2.0, "borrow_balance_delta_z": 1.0, "short_balance_delta_z": -1.0})
    assert any("ambiguous" in x for x in r.contradictions)


def test_prediction_is_db_immutable_and_outcome_separate(tmp_path: Path):
    db = init_db(tmp_path / "edge.db")
    seed_edge_cases(db)
    pid = add_prediction(db, valid_spec(), prediction_id="P-TEST")
    with pytest.raises(sqlite3.DatabaseError):
        db.execute("UPDATE predictions SET dominant_path='rewritten' WHERE prediction_id='P-TEST'")
    evaluate_prediction(
        db, pid,
        actual_path="fixture",
        actual_low=359000,
        actual_high=362000,
        direction_score=1.0,
        range_score=1.0,
        timing_score=0.5,
        invalidation_triggered=False,
        error_class=None,
        postmortem="fixture",
    )
    assert db.execute("SELECT COUNT(*) FROM predictions").fetchone()[0] == 1
    assert db.execute("SELECT COUNT(*) FROM prediction_outcomes").fetchone()[0] == 1
    assert db.execute("SELECT COUNT(*) FROM edge_cases").fetchone()[0] >= 10


def test_prediction_validation_rejects_narrative_rescue_inputs(tmp_path: Path):
    db = init_db(tmp_path / "edge.db")
    bad = [
        valid_spec(horizon_end="not-a-date"),
        valid_spec(dominant_path=""),
        valid_spec(invalidation={}),
        valid_spec(evidence_snapshot={}),
        valid_spec(target_low=400000, target_high=300000),
    ]
    for spec in bad:
        with pytest.raises(ValueError):
            add_prediction(db, spec)


def test_outcome_score_validation(tmp_path: Path):
    db = init_db(tmp_path / "edge.db")
    pid = add_prediction(db, valid_spec(), prediction_id="P-SCORE")
    with pytest.raises(ValueError):
        evaluate_prediction(db, pid, actual_path="x", actual_low=1, actual_high=2,
                            direction_score=1.1, range_score=1, timing_score=1,
                            invalidation_triggered=False, error_class=None, postmortem="x")
