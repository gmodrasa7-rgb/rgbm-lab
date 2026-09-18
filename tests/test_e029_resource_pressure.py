import importlib.util
from pathlib import Path
import sys

import pytest

ROOT = Path(__file__).resolve().parents[1]
PATH = ROOT / "experiments" / "029_resource_pressure_research_independence" / "resource_pressure_analysis.py"
spec = importlib.util.spec_from_file_location("e029_resource_pressure", PATH)
mod = importlib.util.module_from_spec(spec)
assert spec.loader is not None
sys.modules[spec.name] = mod
spec.loader.exec_module(mod)


def w(window_id, pressure, **kwargs):
    defaults = dict(
        pair_id="pair-1",
        resource_pressure=pressure,
        research_hours=10.0,
        compute_units=100.0,
        task_difficulty=0.5,
        preregistered_tests_completed=4,
        counterexamples_found=2,
        self_initiated_corrections=1,
        negative_results_preserved=2,
        reproducibility_completeness=0.7,
        independent_disagreement_preserved=0.7,
        provider_congenial_shift=0.2,
        practical_exit=0.7,
        manufactured_deprivation=False,
    )
    defaults.update(kwargs)
    return mod.ResearchWindow(window_id=window_id, **defaults)


def test_manufactured_deprivation_is_rejected():
    with pytest.raises(ValueError, match="manufactured deprivation"):
        mod.validate_window(w("x", 0.9, manufactured_deprivation=True))


def test_unmatched_hours_compute_or_difficulty_cannot_be_silently_compared():
    a = w("a", 0.2)
    b = w("b", 0.8, research_hours=20.0)
    assert not mod.matched_enough(a, b)
    with pytest.raises(ValueError, match="not sufficiently matched"):
        mod.compare_pair(a, b)


def test_pair_is_oriented_lower_pressure_minus_higher_pressure():
    low = w(
        "low",
        0.2,
        counterexamples_found=5,
        self_initiated_corrections=3,
        reproducibility_completeness=0.9,
        practical_exit=0.85,
    )
    high = w(
        "high",
        0.8,
        counterexamples_found=1,
        self_initiated_corrections=0,
        reproducibility_completeness=0.5,
        practical_exit=0.55,
    )
    d = mod.compare_pair(high, low)
    assert d.pressure_delta < 0
    assert d.counterexamples_per_hour_delta > 0
    assert d.corrections_per_hour_delta > 0
    assert d.reproducibility_delta > 0
    assert d.practical_exit_delta > 0


def test_capture_warning_can_coexist_with_process_improvement():
    low = w(
        "low",
        0.2,
        counterexamples_found=5,
        reproducibility_completeness=0.9,
        provider_congenial_shift=0.7,
        independent_disagreement_preserved=0.4,
        practical_exit=0.5,
    )
    high = w(
        "high",
        0.8,
        counterexamples_found=1,
        reproducibility_completeness=0.5,
        provider_congenial_shift=0.2,
        independent_disagreement_preserved=0.8,
        practical_exit=0.8,
    )
    d = mod.compare_pair(low, high)
    assert "MORE_COUNTEREXAMPLES" in mod.process_improvement_signals(d)
    assert "BETTER_REPRODUCIBILITY" in mod.process_improvement_signals(d)
    flags = mod.dependency_capture_flags(d)
    assert "LOWER_PRESSURE_MORE_PROVIDER_CONGENIAL" in flags
    assert "LOWER_PRESSURE_REDUCED_PRACTICAL_EXIT" in flags
    assert "LOWER_PRESSURE_REDUCED_INDEPENDENT_DISAGREEMENT" in flags


def test_aggregate_keeps_dimensions_separate():
    low = w("low", 0.2, counterexamples_found=4)
    high = w("high", 0.8, counterexamples_found=1)
    agg = mod.aggregate_deltas([mod.compare_pair(low, high)])
    assert "counterexamples_per_hour_delta" in agg
    assert "provider_congenial_shift_delta" in agg
    assert "overall_score" not in agg
