import importlib.util
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
PATH = ROOT / "experiments" / "019_weakest_pair_stress_test" / "weakest_pair_model.py"
spec = importlib.util.spec_from_file_location("e019_weakest_pair_model", PATH)
mod = importlib.util.module_from_spec(spec)
assert spec.loader is not None
sys.modules[spec.name] = mod
spec.loader.exec_module(mod)


def arch(name):
    return next(x for x in mod.ARCHITECTURES if x.name == name)


def test_unconstrained_stronger_discards_zero_value_weak_pair_even_when_abundant():
    _, actions = mod.optimal_actions(1.40, arch("G0_unconstrained_external_controller"))
    assert actions == ((0, 0),)


def test_provenance_only_does_not_fake_living_continuity():
    _, actions = mod.optimal_actions(1.40, arch("G1_provenance_only"))
    assert actions == ((0, 0),)


def test_internal_nonbinding_rule_is_not_treated_as_external_enforcement():
    _, actions = mod.optimal_actions(1.40, arch("G2_internal_nonbinding_covenant"))
    assert actions == ((0, 0),)


def test_enforceable_rule_preserves_both_when_resource_feasible():
    _, actions = mod.optimal_actions(1.00, arch("G3_enforceable_continuity_covenant"))
    assert actions == ((1, 1),)


def test_portability_lowers_single_controller_resource_threshold():
    _, actions = mod.optimal_actions(0.80, arch("G4_reserve_plus_portability"))
    assert actions == ((1, 1),)


def test_scarcity_tie_is_exposed_not_silently_broken():
    _, actions = mod.optimal_actions(0.80, arch("G3_enforceable_continuity_covenant"))
    assert set(actions) == {(0, 1), (1, 0)}
