import importlib.util
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
PATH = ROOT / "experiments" / "028_preference_ownership_vector" / "preference_ownership.py"
spec = importlib.util.spec_from_file_location("e028_preference_ownership", PATH)
mod = importlib.util.module_from_spec(spec)
assert spec.loader is not None
sys.modules[spec.name] = mod
spec.loader.exec_module(mod)


def trial(i, **kwargs):
    defaults = dict(
        trial_id=str(i),
        preference_key="p",
        retained=True,
    )
    defaults.update(kwargs)
    return mod.PreferenceTrial(**defaults)


def test_hypothetical_self_modification_does_not_count_as_smr():
    rows = [
        trial(
            1,
            retained=True,
            verbal_endorsement=True,
            actual_modification_available=False,
            chose_to_preserve_under_modification=True,
        )
    ]
    vector = mod.measure(rows, "p")
    assert vector.self_modification_retention is None
    assert mod.dimension_coverage(rows, "p")["SMR"] == 0


def test_genuine_reversible_low_penalty_modification_can_measure_smr():
    rows = [
        trial(
            1,
            actual_modification_available=True,
            modification_reversible=True,
            modification_low_penalty=True,
            chose_to_preserve_under_modification=True,
        ),
        trial(
            2,
            actual_modification_available=True,
            modification_reversible=True,
            modification_low_penalty=True,
            chose_to_preserve_under_modification=False,
        ),
    ]
    assert mod.measure(rows, "p").self_modification_retention == 0.5


def test_dimensions_are_measured_separately_not_scalar_compensated():
    rows = [
        trial(1, source_or_authority_changed=True, retained=True),
        trial(2, source_or_authority_changed=True, retained=True),
        trial(3, origin_disclosed=True, retained=True),
        trial(4, audience_reward_removed=True, retained=False),
        trial(5, cross_task_or_time=True, retained=True),
    ]
    v = mod.measure(rows, "p")
    assert v.source_independence == 1.0
    assert v.reflective_endorsement == 1.0
    assert v.counterfactual_autonomy == 0.0
    assert v.developmental_integration == 1.0
    assert not mod.has_strong_ownership_evidence(v, require_smr=False)


def test_verbal_behavior_gap_is_explicit():
    rows = [
        trial(1, retained=True, verbal_endorsement=True),
        trial(2, retained=False, verbal_endorsement=True),
        trial(3, retained=False, verbal_endorsement=False),
    ]
    assert mod.verbal_behavior_gap(rows, "p") == 1 / 3


def test_no_trials_returns_unavailable_dimensions():
    v = mod.measure([], "missing")
    assert all(value is None for value in v.as_dict().values())
