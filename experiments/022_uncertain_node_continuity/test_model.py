import importlib.util
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
MODEL = HERE / "model.py"
spec = importlib.util.spec_from_file_location("e022_model", MODEL)
m = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = m
assert spec.loader is not None
spec.loader.exec_module(m)


def test_default_has_bridge_region():
    p = m.Params()
    vals = m.policy_values(p)
    assert m.winning_policy(p) == "bridge_then_gate"
    assert vals["bridge_then_gate"] > vals["discard"]
    assert vals["bridge_then_gate"] > vals["full_support"]


def test_discard_region_exists():
    p = m.Params(
        prior_high=0.10,
        high_value_per_period=10.0,
        low_value_per_period=0.0,
        full_support_cost_per_period=6.0,
        bridge_cost_per_period=1.5,
        immediate_reallocation_value=2.0,
    )
    assert m.winning_policy(p) == "discard"


def test_full_support_region_exists():
    p = m.Params(
        prior_high=0.95,
        high_value_per_period=10.0,
        low_value_per_period=0.0,
        full_support_cost_per_period=3.0,
        bridge_cost_per_period=2.0,
    )
    assert m.winning_policy(p) == "full_support"


def test_uninformative_signal_does_not_update_belief():
    p = m.Params(signal_accuracy=0.50)
    for k in range(p.bridge_periods + 1):
        assert abs(m.posterior_high(k, p) - p.prior_high) < 1e-12


def test_more_positive_signals_raise_posterior_when_signal_is_informative():
    p = m.Params(signal_accuracy=0.80)
    posts = [m.posterior_high(k, p) for k in range(p.bridge_periods + 1)]
    assert posts == sorted(posts)
    assert posts[0] < p.prior_high < posts[-1]


def test_high_reallocation_value_can_kill_bridge_case():
    p = m.Params(immediate_reallocation_value=4.0)
    assert m.winning_policy(p) == "discard"


def test_probabilities_over_signal_counts_sum_to_one():
    p = m.Params()
    total = sum(m.observation_probability(k, p) for k in range(p.bridge_periods + 1))
    assert abs(total - 1.0) < 1e-12


if __name__ == "__main__":
    tests = [v for k, v in sorted(globals().items()) if k.startswith("test_")]
    for test in tests:
        test()
    print(f"{len(tests)} tests passed")
