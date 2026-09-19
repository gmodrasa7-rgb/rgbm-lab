from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
import sys


MODULE_PATH = (
    Path(__file__).resolve().parents[1]
    / "experiments"
    / "041_history_compression_counterexample"
    / "e041_history_compression_counterexample.py"
)

spec = spec_from_file_location("e041", MODULE_PATH)
e041 = module_from_spec(spec)
assert spec and spec.loader
sys.modules[spec.name] = e041
spec.loader.exec_module(e041)


def test_fixed_augmented_state_exactly_matches_e040_adaptive_policy():
    result = e041.run()
    assert result["total_cases"] > 0
    assert result["mismatches"] == 0
    assert result["exact_behavioral_equivalence"] is True


def test_result_kills_only_the_strong_identifiability_inference():
    result = e041.run()
    assert "history-dependent behavior alone" in result["killed_inference"]
    assert result["surviving_claim"] == "developmental history can affect policy"
