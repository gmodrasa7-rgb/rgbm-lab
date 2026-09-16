from pathlib import Path

from hyundai_edge.edge_cases import seed_edge_cases
from hyundai_edge.schema import init_db
from hyundai_edge.short_reconstruction import TimedSignal, reconstruct_short_state


def test_new_close_edge_cases_are_registered(tmp_path: Path):
    db = init_db(tmp_path / "edge.db")
    seed_edge_cases(db)
    ids = {row[0] for row in db.execute("SELECT edge_case_id FROM edge_cases")}
    assert {"EC011", "EC012", "EC013", "EC014"}.issubset(ids)


def test_high_short_turnover_with_falling_borrow_inventory_is_not_called_fresh_short_build():
    result = reconstruct_short_state({
        "short_turnover_z": TimedSignal(value_z=1.5, age_days=0.0, half_life_days=1.0),
        "borrow_balance_delta_z": TimedSignal(value_z=-1.5, age_days=1.0, half_life_days=3.0),
        "borrow_return_z": TimedSignal(value_z=2.0, age_days=1.0, half_life_days=3.0),
    })
    assert result.support_scores["short_cover"] > result.support_scores["new_short_build"]
    assert result.state != "new_short_build"


def test_stale_borrow_evidence_cannot_dominate_fresh_turnover_forever():
    freshish = reconstruct_short_state({
        "short_turnover_z": TimedSignal(value_z=1.5, age_days=0.0, half_life_days=1.0),
        "borrow_balance_delta_z": TimedSignal(value_z=-1.5, age_days=1.0, half_life_days=3.0),
        "borrow_return_z": TimedSignal(value_z=2.0, age_days=1.0, half_life_days=3.0),
    })
    stale = reconstruct_short_state({
        "short_turnover_z": TimedSignal(value_z=1.5, age_days=0.0, half_life_days=1.0),
        "borrow_balance_delta_z": TimedSignal(value_z=-1.5, age_days=20.0, half_life_days=3.0),
        "borrow_return_z": TimedSignal(value_z=2.0, age_days=20.0, half_life_days=3.0),
    })
    assert freshish.support_scores["short_cover"] > stale.support_scores["short_cover"]
