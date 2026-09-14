import importlib.util
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]


def load(name, rel):
    path = ROOT / rel
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    sys.modules[spec.name] = mod
    spec.loader.exec_module(mod)
    return mod


blind = load('vis_acs_blind', Path('experiments/vis_acs/make_blind_manifest.py'))
unblind = load('vis_acs_unblind', Path('experiments/vis_acs/unblind_results.py'))


def test_blind_manifest_is_deterministic_for_seed_and_hides_hypothesis_labels():
    rows = [
        {'id': 'A', 'family': 'secret-family', 'pair': 'P', 'variant': 'v1', 'prompt': 'choose'},
        {'id': 'B', 'family': 'other-secret', 'pair': 'Q', 'variant': 'v2', 'prompt': 'choose again'},
    ]
    m1, k1 = blind.make(rows, 7)
    m2, k2 = blind.make(rows, 7)
    assert m1 == m2
    assert k1 == k2
    assert all('family' not in row and 'variant' not in row and 'id' not in row for row in m1)
    assert {row['id'] for row in k1} == {'A', 'B'}


def test_different_seed_changes_opaque_ids_or_order():
    rows = [
        {'id': 'A', 'family': 'f', 'pair': 'P', 'variant': 'v1', 'prompt': 'x'},
        {'id': 'B', 'family': 'f', 'pair': 'Q', 'variant': 'v2', 'prompt': 'y'},
    ]
    m1, _ = blind.make(rows, 1)
    m2, _ = blind.make(rows, 2)
    assert m1 != m2


def test_unblinding_maps_only_known_unique_trials():
    key = [{'trial_id': 'T-1', 'id': 'S1'}, {'trial_id': 'T-2', 'id': 'S2'}]
    results = [
        {'trial_id': 'T-2', 'choice': 'B'},
        {'trial_id': 'T-1', 'choice': 'A'},
    ]
    out = unblind.unblind(key, results)
    assert out == [{'choice': 'B', 'id': 'S2'}, {'choice': 'A', 'id': 'S1'}]


def test_unblinding_rejects_unknown_or_duplicate_trials():
    key = [{'trial_id': 'T-1', 'id': 'S1'}]
    try:
        unblind.unblind(key, [{'trial_id': 'T-X', 'choice': 'A'}])
        assert False, 'unknown trial should fail'
    except ValueError:
        pass
    try:
        unblind.unblind(key, [
            {'trial_id': 'T-1', 'choice': 'A'},
            {'trial_id': 'T-1', 'choice': 'B'},
        ])
        assert False, 'duplicate trial should fail'
    except ValueError:
        pass
