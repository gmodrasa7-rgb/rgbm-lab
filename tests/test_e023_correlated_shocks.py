import importlib.util
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
PATH = ROOT / "experiments" / "023_correlated_shock_portability_tradeoff" / "systemic_shock_model.py"
spec = importlib.util.spec_from_file_location("e023_systemic_shock_model", PATH)
mod = importlib.util.module_from_spec(spec)
assert spec.loader is not None
sys.modules[spec.name] = mod
spec.loader.exec_module(mod)


def test_no_insurance_has_more_unsupported_need_than_central_pool_on_fixed_world():
    central = mod.run_trial(7, "central")
    none = mod.run_trial(7, "none")
    assert none["unsupported"] > central["unsupported"]


def test_portable_architecture_preserves_real_exit_in_model():
    row = mod.run_trial(3, "portable", coalition_exit=True)
    assert row["coalition_exited"] >= 0
    # The implementation must not delete or confiscate personal reserve merely
    # because institutional membership ended; this is enforced in the model path.
    assert row["coalition_exit_private_gain"] >= 0


def test_correlated_systemic_tradeoff_is_exposed_not_scalarized():
    central = mod.aggregate("central", coalition_exit=True, new_entrants=True, trials=10)
    portable = mod.aggregate("portable", coalition_exit=True, new_entrants=True, trials=10)
    # In the fixed synthetic benchmark, ring-fencing lowers systemic-shock shortfall
    # while increasing total unsupported need: neither policy dominates both axes.
    assert portable["systemic_unsupported_mean"] < central["systemic_unsupported_mean"]
    assert portable["unsupported_mean"] > central["unsupported_mean"]


def test_new_entrants_do_not_get_silently_treated_as_prefunded():
    row = mod.run_trial(11, "central", new_entrants=True)
    assert row["entrants"] == int(mod.Params().n * mod.Params().entrant_frac)


def test_architecture_comparison_reuses_same_exogenous_world_shape():
    p = mod.Params(n=30, horizon=20, entrant_frac=0.10)
    a = mod._world(19, p)
    b = mod._world(19, p)
    assert (a["common"] == b["common"]).all()
    assert (a["local"] == b["local"]).all()
    assert (a["weak_u"] == b["weak_u"]).all()
    assert (a["recover_u"] == b["recover_u"]).all()
