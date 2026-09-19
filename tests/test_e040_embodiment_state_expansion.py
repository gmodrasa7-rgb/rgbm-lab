from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
import sys


MODULE_PATH = (
    Path(__file__).resolve().parents[1]
    / "experiments"
    / "040_embodiment_state_expansion"
    / "e040_embodiment_state_expansion.py"
)

spec = spec_from_file_location("e040", MODULE_PATH)
e040 = module_from_spec(spec)
assert spec and spec.loader
sys.modules[spec.name] = e040
spec.loader.exec_module(e040)


def test_sensor_policy_is_history_invariant():
    ext = e040.External(1, 1, 0)
    body = e040.Body(2, 0, 1, 0)
    actions = {
        e040.sensor_state_policy(ext, body, hist)
        for hist in e040.histories()
    }
    assert len(actions) == 1


def test_adaptive_policy_can_depend_on_history_with_same_current_state():
    result = e040.run()
    assert result["history_effect_pairs"] > 0
    assert result["sensor_history_violations"] == 0


def test_current_endogenous_state_can_change_fixed_evaluator_policy():
    result = e040.run()
    assert result["state_effect_pairs"] > 0


def test_result_is_explicitly_non_empirical():
    result = e040.run()
    assert result["status"] == "synthetic_identification_scaffold_not_empirical_validation"
    assert "not probabilities" in result["interpretation"]
