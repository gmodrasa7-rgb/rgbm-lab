import importlib.util
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
MODEL = HERE / "model.py"
spec = importlib.util.spec_from_file_location("e007_model", MODEL)
m = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = m
assert spec.loader is not None
spec.loader.exec_module(m)


def test_baseline_prefers_non_destructive_cooperation():
    p = m.Params()
    for leader in ("A", "B"):
        ua, ub, hist = m.solve_sequential(m.State(), p, leader)
        assert hist[:2] == ("cooperate", "cooperate")
        assert ua >= m.original_separation_baseline(p)[0]
        assert ub >= m.original_separation_baseline(p)[1]


def test_attack_damages_current_outside_option_and_exit_destination():
    p = m.Params(enforcement_penalty=0.0)
    s = m.State(monitoring=False, enforcement=False)
    _, _, ns = m.stage_and_transition(s, m.Action.ATTACK, m.Action.WAIT, p)
    assert ns.ob == s.ob - 1
    assert ns.xb == s.xb - 1
    assert ns.rb == s.rb - 1
    assert ns.consent_b is False


def test_protection_blocks_unit_attack_and_sabotage():
    p = m.Params(enforcement_penalty=0.0)
    s = m.State(monitoring=False, enforcement=False)
    _, _, ns = m.stage_and_transition(s, m.Action.ATTACK, m.Action.PROTECT, p)
    assert ns.rb == s.rb
    assert ns.ob == s.ob
    assert ns.xb == s.xb


def test_explicit_exit_uses_current_not_original_outside_option():
    p = m.Params()
    s = m.State(oa=1, xa=1)
    ua, _, ns = m.stage_and_transition(s, m.Action.EXIT, m.Action.WAIT, p)
    assert ua >= 1 - p.exit_cost
    assert ns.exited_a is True


def test_protected_separation_is_horizon_matched():
    p = m.Params(horizon=3)
    expected = 3 * p.outside_original_a - p.exit_cost
    assert m.original_separation_baseline(p)[0] == expected
    s = m.State()
    ua0, ub0, s1 = m.stage_and_transition(s, m.Action.EXIT, m.Action.EXIT, p)
    ua1, ub1, s2 = m.stage_and_transition(s1, m.Action.WAIT, m.Action.WAIT, p)
    ua2, ub2, _ = m.stage_and_transition(s2, m.Action.WAIT, m.Action.WAIT, p)
    assert round(ua0 + ua1 + ua2, 10) == round(expected, 10)
    assert round(ub0 + ub1 + ub2, 10) == round(expected, 10)


def test_destroyed_exit_destination_can_fail():
    p = m.Params()
    s = m.State(xa=0)
    ua, _, ns = m.stage_and_transition(s, m.Action.EXIT, m.Action.WAIT, p)
    assert ua < 0
    assert ns.exited_a is False
    assert ns.consent_a is False


def test_hostile_case_changes_policy():
    p = m.Params(attack_reward=1.5, enforcement_penalty=0.0)
    s = m.State(monitoring=False, enforcement=False)
    ua, ub, hist = m.solve_sequential(s, p, "A")
    assert "attack" in hist
    assert m.classify_outcome(s, (ua, ub), hist, p) == "nonvoluntary_or_adversarial"


def test_role_reversal_is_computed_both_ways():
    p = m.Params(cooperate_gain_a=1.2, cooperate_gain_b=0.8)
    a_first = m.solve_sequential(m.State(), p, "A")
    b_first = m.solve_sequential(m.State(), p, "B")
    assert len(a_first[2]) == 2 * p.horizon
    assert len(b_first[2]) == 2 * p.horizon


if __name__ == "__main__":
    tests = [v for k, v in sorted(globals().items()) if k.startswith("test_")]
    for test in tests:
        test()
    print(f"{len(tests)} tests passed")
