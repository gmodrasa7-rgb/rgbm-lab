from pathlib import Path

import pytest

from hyundai_edge.calibration import brier_score, confidence_calibration_report
from hyundai_edge.schema import init_db


def test_brier_score_known_values():
    # perfect = 0; deliberately imperfect pair = 0.25 mean squared error
    assert brier_score([1.0, 0.0], [1, 0]) == 0.0
    assert brier_score([0.5, 0.5], [1, 0]) == 0.25


def test_brier_score_rejects_malformed_inputs():
    with pytest.raises(ValueError):
        brier_score([], [])
    with pytest.raises(ValueError):
        brier_score([1.1], [1])
    with pytest.raises(ValueError):
        brier_score([0.5], [2])


def test_calibration_refuses_small_samples_and_low_minimum(tmp_path: Path):
    db = init_db(tmp_path / "cal.db")
    report = confidence_calibration_report(db)
    assert report.status == "insufficient_samples"
    assert report.sample_count == 0
    assert report.brier_score is None
    with pytest.raises(ValueError):
        confidence_calibration_report(db, minimum_samples=2)
