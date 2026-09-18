from pathlib import Path
import importlib.util
import sys

ROOT = Path(__file__).resolve().parents[1]
MODULE_PATH = ROOT / "experiments" / "e037_factorial_metrics.py"
SPEC = importlib.util.spec_from_file_location("e037_factorial_metrics", MODULE_PATH)
assert SPEC is not None and SPEC.loader is not None
MOD = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = MOD
SPEC.loader.exec_module(MOD)

FactorialRun = MOD.FactorialRun
decompose_lower_is_better = MOD.decompose_lower_is_better
paired_coverage = MOD.paired_coverage


def _runs():
    return [
        FactorialRun("p1", False, False, 10.0, 5.0, 0.30, 1.0),
        FactorialRun("p1", True,  False,  8.0, 4.0, 0.25, 1.2),
        FactorialRun("p1", False, True,   4.0, 2.0, 0.10, 1.3),
        FactorialRun("p1", True,  True,   3.0, 1.5, 0.08, 1.5),
        FactorialRun("p2", False, False, 12.0, 6.0, 0.35, 1.0),
        FactorialRun("p2", True,  False, 10.0, 5.0, 0.30, 1.2),
        FactorialRun("p2", False, True,   5.0, 2.5, 0.12, 1.3),
        FactorialRun("p2", True,  True,   4.0, 2.0, 0.10, 1.5),
    ]


def test_source_and_model_effects_are_separated():
    r = decompose_lower_is_better(_runs(), "post_shift_regret")
    assert r["model_effect_shared_evidence"] == 2.0
    assert r["source_effect_same_model"] == 6.5
    assert r["source_effect_diverse_models"] == 5.5
    assert r["model_effect_independent_evidence"] == 1.0


def test_pair_coverage_detects_complete_2x2():
    c = paired_coverage(_runs())
    assert c["pair_ids"] == 2
    assert c["complete_factorial_pairs"] == 2
    assert c["incomplete_factorial_pairs"] == 0


def test_missing_cell_is_rejected():
    runs = [r for r in _runs() if not (r.model_diverse and r.evidence_independent)]
    try:
        decompose_lower_is_better(runs)
    except ValueError as exc:
        assert "all four 2x2 cells are required" in str(exc)
    else:
        raise AssertionError("expected ValueError")
