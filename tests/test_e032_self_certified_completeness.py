import importlib.util
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
PATH = ROOT / "experiments" / "032_self_certified_completeness" / "e032_self_certified_completeness.py"
spec = importlib.util.spec_from_file_location("e032_self_certified_completeness", PATH)
mod = importlib.util.module_from_spec(spec)
assert spec.loader is not None
sys.modules[spec.name] = mod
spec.loader.exec_module(mod)


def test_same_internal_confidence_can_hide_radically_different_open_world_risk():
    low, high = mod.paired_worlds_same_internal_evidence()
    assert low.internal_confidence == high.internal_confidence
    assert (
        mod.confidence_prune(high).total_expected_regret
        > mod.confidence_prune(low).total_expected_regret
    )


def test_self_certified_prune_makes_same_decision_in_both_worlds():
    low, high = mod.paired_worlds_same_internal_evidence(internal_confidence=0.999)
    a = mod.confidence_prune(low)
    b = mod.confidence_prune(high)
    assert a.irreversible
    assert b.irreversible


def test_oracle_can_choose_differently_when_hidden_risk_differs():
    low, high = mod.paired_worlds_same_internal_evidence(
        low_hidden_probability=0.0001,
        high_hidden_probability=0.20,
        hidden_regime_loss=100.0,
        preservation_cost=0.5,
    )
    assert mod.oracle_prune(low).irreversible
    assert not mod.oracle_prune(high).irreversible


def test_independent_probe_can_reduce_hidden_regime_loss():
    w = mod.World(
        internal_confidence=0.99,
        hidden_regime_probability=0.15,
        hidden_regime_loss=100.0,
        preservation_cost=0.2,
        probe_cost=0.2,
        probe_detection_rate=0.90,
    )
    assert mod.independent_probe(w).expected_loss < mod.confidence_prune(w).expected_loss


def test_preservation_is_not_always_better_when_hidden_risk_is_tiny_and_cost_high():
    w = mod.World(
        internal_confidence=0.99,
        hidden_regime_probability=0.00001,
        hidden_regime_loss=1.0,
        preservation_cost=10.0,
        probe_cost=1.0,
        probe_detection_rate=0.5,
    )
    assert (
        mod.confidence_prune(w).total_expected_regret
        < mod.reversible_hold(w).total_expected_regret
    )


def test_irreversibility_has_no_recovery_path():
    w = mod.World(
        internal_confidence=0.99,
        hidden_regime_probability=0.05,
        hidden_regime_loss=100.0,
        preservation_cost=0.3,
        probe_cost=0.2,
        probe_detection_rate=0.8,
    )
    assert not mod.confidence_prune(w).recovery_available
    assert mod.reversible_hold(w).recovery_available
