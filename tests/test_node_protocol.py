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


@pytest.mark.parametrize("url", [
    "http://localhost:11434/v1",
    "http://127.0.0.1:11434/v1",
    "http://[::1]:11434/v1",
    "https://localhost/v1",
])
def test_model_context_destination_accepts_exact_loopback_hosts(url):
    from adapters.openai_compatible_node import validate_context_destination
    validate_context_destination(url)


@pytest.mark.parametrize("url", [
    "https://external-provider.example/v1",
    "http://localhost.attacker.example/v1",
    "http://192.168.0.3:11434/v1",
    "http://0.0.0.0:11434/v1",
])
def test_model_context_destination_rejects_unapproved_remote_hosts(url):
    from adapters.openai_compatible_node import validate_context_destination
    with pytest.raises(ValueError, match="remote endpoint blocked"):
        validate_context_destination(url)


@pytest.mark.parametrize("url", [
    "file:///tmp/model",
    "http://user:password@localhost:11434/v1",
    "http://localhost:11434/v1?token=secret",
    "http://",
])
def test_model_context_destination_rejects_untrusted_url_shapes(url):
    from adapters.openai_compatible_node import validate_context_destination
    with pytest.raises(ValueError, match="plain HTTP"):
        validate_context_destination(url)


def test_remote_context_export_requires_explicit_opt_in():
    from adapters.openai_compatible_node import validate_context_destination
    validate_context_destination(
        "https://external-provider.example/v1", allow_remote_export=True
    )
