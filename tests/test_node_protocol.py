import pytest

from runtime.node_protocol import NodeResponse


def _base_mapping():
    return {
        "node_id": "judge-1",
        "role": "judge",
        "conclusion": "bounded conclusion",
        "claim_type": "mechanism_hypothesis",
        "strongest_contradiction": "counterexample",
        "checked_invariants": ["I01"],
        "hard_blockers": {"oracle_as_deployable": False},
        "decision": "HOLD",
        "confidence": 0.5,
        "notes": [],
    }


@pytest.mark.parametrize("bad_value", ["false", "0", 0, 1, None, [], {}])
def test_hard_blocker_values_must_be_actual_booleans(bad_value):
    data = _base_mapping()
    data["hard_blockers"] = {"oracle_as_deployable": bad_value}

    with pytest.raises(ValueError, match="must be a JSON boolean"):
        NodeResponse.from_mapping(data)


@pytest.mark.parametrize("value", [False, True])
def test_hard_blocker_actual_booleans_are_preserved(value):
    data = _base_mapping()
    data["hard_blockers"] = {"oracle_as_deployable": value}

    response = NodeResponse.from_mapping(data)

    assert response.hard_blockers["oracle_as_deployable"] is value


def test_hard_blockers_must_be_mapping():
    data = _base_mapping()
    data["hard_blockers"] = ["oracle_as_deployable"]

    with pytest.raises(ValueError, match="hard_blockers must be a mapping"):
        NodeResponse.from_mapping(data)
