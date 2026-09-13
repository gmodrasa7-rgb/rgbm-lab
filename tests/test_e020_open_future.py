import importlib.util
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
PATH = ROOT / "experiments" / "020_open_future_butterfly_option" / "open_future_model.py"
spec = importlib.util.spec_from_file_location("e020_open_future_model", PATH)
mod = importlib.util.module_from_spec(spec)
assert spec.loader is not None
sys.modules[spec.name] = mod
spec.loader.exec_module(mod)


def test_current_value_prune_removes_initially_weak_targets():
    cfg = mod.Config(n_agents=10, horizon=1, breakthrough_p=0.0, inspiration_p=0.0, greedy_capacity=8)
    out = mod.run_trial(0, "current_value_prune", cfg)
    assert out["target_survival"] == 0.0


def test_universal_floor_preserves_initially_weak_targets():
    cfg = mod.Config(n_agents=10, horizon=1, breakthrough_p=0.0, inspiration_p=0.0, greedy_capacity=8)
    out = mod.run_trial(0, "universal_floor", cfg)
    assert out["target_survival"] == 2.0


def test_open_future_event_is_possible_only_if_target_continues():
    cfg = mod.Config(n_agents=10, horizon=1, breakthrough_p=1.0, inspiration_p=0.0, greedy_capacity=8)
    prune = mod.run_trial(0, "current_value_prune", cfg)
    universal = mod.run_trial(0, "universal_floor", cfg)
    assert prune["target_breakthrough"] == 0.0
    assert universal["target_breakthrough"] == 2.0


def test_paired_world_policy_difference_is_not_future_value_hardcoded_to_zero():
    cfg = mod.Config(n_agents=10, horizon=5, breakthrough_p=0.5, inspiration_p=0.2, greedy_capacity=8)
    prune = mod.run_trial(3, "current_value_prune", cfg)
    universal = mod.run_trial(3, "universal_floor", cfg)
    assert universal["target_survival"] > prune["target_survival"]
    assert universal["continuity_cost"] > prune["continuity_cost"]
