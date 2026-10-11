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


def test_local_ollama_adapter_rejects_remote_endpoints():
    from tools.run_intersection import LocalOllamaNode
    with pytest.raises(ValueError, match="loopback"):
        LocalOllamaNode("judge-1", "qwen3:8b", host="https://remote.example")


def test_local_ollama_adapter_never_self_promotes(monkeypatch):
    import io
    import json
    from tools import run_intersection
    from runtime.node_protocol import NodeRequest

    def mock_urlopen(request, timeout):
        sent = json.loads(request.data)
        assert sent["model"] == "qwen3:8b"
        assert sent["stream"] is False
        data = _base_mapping()
        data["decision"] = "KEEP"
        class FakeHTTP:
            def __enter__(self):
                return io.BytesIO(json.dumps({
                    "message": {"content": json.dumps(data)}
                }).encode("utf-8"))
            def __exit__(self, exc_type, exc, tb):
                return False
        return FakeHTTP()

    monkeypatch.setattr(run_intersection, "urlopen", mock_urlopen)
    node = run_intersection.LocalOllamaNode("judge-1", "qwen3:8b")
    request = NodeRequest(
        run_id="test", role="judge", query="test", packet={},
        canonical_context={}, prior_outputs=(), role_instructions="",
    )
    output = node.run(request)
    assert output.decision == "HOLD"
    assert "LOCAL_SAME_MODEL_NOT_INDEPENDENT" in output.notes


def test_local_ollama_adapter_rejects_spoofed_role(monkeypatch):
    import io
    import json
    from tools import run_intersection
    from runtime.node_protocol import NodeRequest

    def mock_urlopen(request, timeout):
        data = _base_mapping()
        data["node_id"] = "spoofed"
        class FakeHTTP:
            def __enter__(self):
                return io.BytesIO(json.dumps({
                    "message": {"content": json.dumps(data)}
                }).encode("utf-8"))
            def __exit__(self, exc_type, exc, tb):
                return False
        return FakeHTTP()

    monkeypatch.setattr(run_intersection, "urlopen", mock_urlopen)
    node = run_intersection.LocalOllamaNode("judge-1", "qwen3:8b")
    request = NodeRequest(
        run_id="test", role="judge", query="test", packet={},
        canonical_context={}, prior_outputs=(), role_instructions="",
    )
    with pytest.raises(RuntimeError, match="불일치"):
        node.run(request)
