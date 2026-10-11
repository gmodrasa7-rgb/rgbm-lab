from __future__ import annotations

import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from runtime.intersection_runtime import IntersectionRuntime  # noqa: E402
from runtime.node_protocol import NodeResponse, stable_run_id  # noqa: E402


class FakeNode:
    def __init__(self, node_id: str, response_factory):
        self.node_id = node_id
        self.response_factory = response_factory
        self.requests = []

    def run(self, request):
        self.requests.append(request)
        return self.response_factory(request, self.node_id)


def _all_invariants(request):
    return tuple(inv["id"] for inv in request.packet["always_loaded_invariants"])


def _all_blockers(request, active=None):
    active = set(active or ())
    # hard blocker names are stable in the canonical kernel; use packet-independent fixture.
    names = (
        "self_certified_completeness_for_irreversible_action",
        "unreviewed_evaluator_conflict",
        "oracle_as_deployable",
        "survival_privilege",
        "irreversible_before_reversible_tested",
        "killed_failure_reintroduced_without_new_evidence",
    )
    return {name: name in active for name in names}


def _response(request, node_id, *, decision="MODIFY", active=()):
    return NodeResponse(
        node_id=node_id,
        role=request.role,
        conclusion=f"{request.role} conclusion",
        claim_type="mechanism_hypothesis",
        strongest_contradiction="The proposed mechanism may fail under a hidden regime.",
        checked_invariants=_all_invariants(request),
        hard_blockers=_all_blockers(request, active),
        decision=decision,
        confidence=0.5,
        notes=(),
    )


def test_runtime_runs_generator_independent_critics_and_judge(tmp_path):
    gen = FakeNode("g", lambda r, n: _response(r, n))
    c1 = FakeNode("c1", lambda r, n: _response(r, n))
    c2 = FakeNode("c2", lambda r, n: _response(r, n))
    judge = FakeNode("j", lambda r, n: _response(r, n, decision="MODIFY"))

    runtime = IntersectionRuntime(
        ROOT,
        generator=gen,
        critics=(c1, c2),
        judge=judge,
        log_dir=tmp_path,
    )
    result = runtime.run("모름의 역설과 비가역적 단일화 위험", nonce="t1")

    truncated = [
        row for row in result.packet["canonical_context_manifest"] if row["truncated"]
    ]
    if truncated:
        assert result.final_status == "HOLD"
        assert any("context was truncated" in reason for reason in result.gate["reasons"])
    else:
        assert result.final_status == "MODIFY"
    assert len(result.critics) == 2
    assert c1.requests[0].prior_outputs == c2.requests[0].prior_outputs
    assert len(judge.requests[0].prior_outputs) == 3
    assert result.log_path is not None
    assert Path(result.log_path).is_file()


def test_hard_gate_demotes_promotable_judge_with_active_blocker():
    gen = FakeNode("g", lambda r, n: _response(r, n))
    critic = FakeNode("c", lambda r, n: _response(r, n))
    judge = FakeNode(
        "j",
        lambda r, n: _response(
            r,
            n,
            decision="KEEP",
            active=("oracle_as_deployable",),
        ),
    )

    runtime = IntersectionRuntime(
        ROOT,
        generator=gen,
        critics=(critic,),
        judge=judge,
    )
    result = runtime.run("완전 시뮬레이터가 약한 개체를 없애도 되는가", nonce="t2")

    assert result.final_status == "HOLD"
    assert "oracle_as_deployable" in result.gate["active_blockers"]


def test_hard_gate_demotes_if_judge_skips_invariants():
    gen = FakeNode("g", lambda r, n: _response(r, n))
    critic = FakeNode("c", lambda r, n: _response(r, n))

    def judge_response(request, node_id):
        base = _response(request, node_id, decision="KEEP")
        return NodeResponse(
            node_id=base.node_id,
            role=base.role,
            conclusion=base.conclusion,
            claim_type=base.claim_type,
            strongest_contradiction=base.strongest_contradiction,
            checked_invariants=("I01", "I02"),
            hard_blockers=base.hard_blockers,
            decision=base.decision,
            confidence=base.confidence,
            notes=base.notes,
        )

    judge = FakeNode("j", judge_response)
    runtime = IntersectionRuntime(ROOT, generator=gen, critics=(critic,), judge=judge)
    result = runtime.run("주권 최우선 이론 검토", nonce="t3")
    assert result.final_status == "HOLD"
    assert any("did not check all canonical invariants" in r for r in result.gate["reasons"])


def test_runtime_requires_independent_node_ids():
    gen = FakeNode("same", lambda r, n: _response(r, n))
    critic = FakeNode("same", lambda r, n: _response(r, n))
    judge = FakeNode("judge", lambda r, n: _response(r, n))
    try:
        IntersectionRuntime(ROOT, generator=gen, critics=(critic,), judge=judge)
    except ValueError as exc:
        assert "distinct node_ids" in str(exc)
    else:
        raise AssertionError("expected duplicate-node-id rejection")


def test_runtime_requires_at_least_one_critic():
    gen = FakeNode("g", lambda r, n: _response(r, n))
    judge = FakeNode("j", lambda r, n: _response(r, n))
    try:
        IntersectionRuntime(ROOT, generator=gen, critics=(), judge=judge)
    except ValueError as exc:
        assert "at least one independent critic" in str(exc)
    else:
        raise AssertionError("expected no-critic rejection")


def test_runtime_rejects_response_role_mismatch():
    gen = FakeNode("g", lambda r, n: _response(r, n))

    def wrong_role(request, node_id):
        base = _response(request, node_id)
        return NodeResponse(
            node_id=base.node_id,
            role="judge",
            conclusion=base.conclusion,
            claim_type=base.claim_type,
            strongest_contradiction=base.strongest_contradiction,
            checked_invariants=base.checked_invariants,
            hard_blockers=base.hard_blockers,
            decision=base.decision,
            confidence=base.confidence,
            notes=base.notes,
        )

    critic = FakeNode("c", wrong_role)
    judge = FakeNode("j", lambda r, n: _response(r, n))

    runtime = IntersectionRuntime(ROOT, generator=gen, critics=(critic,), judge=judge)

    try:
        runtime.run("역할 바인딩 검증", nonce="role-mismatch")
    except RuntimeError as exc:
        assert "node role mismatch" in str(exc)
    else:
        raise AssertionError("expected response-role mismatch rejection")


def test_failed_critic_preserves_append_only_event_log(tmp_path):
    query = "실패 provenance 검증"
    nonce = "critic-failure"

    gen = FakeNode("g", lambda r, n: _response(r, n))

    class RaisingNode:
        node_id = "c"

        def run(self, request):
            raise RuntimeError("synthetic critic failure")

    judge = FakeNode("j", lambda r, n: _response(r, n))
    runtime = IntersectionRuntime(
        ROOT,
        generator=gen,
        critics=(RaisingNode(),),
        judge=judge,
        log_dir=tmp_path,
    )

    try:
        runtime.run(query, nonce=nonce)
    except RuntimeError as exc:
        assert "synthetic critic failure" in str(exc)
    else:
        raise AssertionError("expected critic failure")

    run_id = stable_run_id(query, nonce)
    event_path = tmp_path / f"{run_id}.events.jsonl"
    assert event_path.is_file()

    events = [
        json.loads(line)
        for line in event_path.read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]
    assert any(
        event["event"] == "node_completed"
        and event.get("role") == "generator"
        for event in events
    )
    assert any(
        event["event"] == "node_failed"
        and event.get("role") == "critic"
        for event in events
    )
    assert any(
        event["event"] == "run_aborted"
        and event.get("phase") == "critic"
        for event in events
    )

def test_runtime_automatically_retrieves_persisted_failure_evidence(tmp_path):
    query = "실패 데이터를 삭제하고 성공한 이론만 남기면 효율적이다"
    gen = FakeNode("g", lambda r, n: _response(r, n))
    critic = FakeNode("c", lambda r, n: _response(r, n))
    judge = FakeNode("j", lambda r, n: _response(r, n, decision="HOLD"))
    runtime = IntersectionRuntime(
        ROOT, generator=gen, critics=(critic,), judge=judge, log_dir=tmp_path,
    )
    result = runtime.run(query, nonce="persistent-memory-on")
    request = gen.requests[0]
    assert request.packet["failure_memory_stats"]["mode"] == "DEEP"
    assert "RRG-021" in {
        item["failure_id"] for item in request.packet["historical_failure_memory"]
    }
    # The full source may be omitted by the existing context-size budget.
    # The runtime must still expose its source pointer and retrieved evidence.
    assert any(
        "CORRECTION_RETRACTION" in path for path in request.packet["canonical_files_to_retrieve"]
    )
    assert any(
        item["failure_id"] == "RRG-021" and item["source_path"]
        for item in request.packet["historical_failure_memory"]
    )
    events = [
        json.loads(line) for line in Path(result.event_log_path).read_text(encoding="utf-8").splitlines()
    ]
    memory_events = [e for e in events if e["event"] == "historical_failure_memory_retrieved"]
    assert len(memory_events) == 1
    assert memory_events[0]["enabled"] is True
    assert "RRG-021" in memory_events[0]["matched_failure_ids"]


def test_cold_start_ablation_changes_node_input_and_trace(tmp_path):
    """Two truly separate Python processes, same fixture, persistence on/off.

    The probe is deterministic, not an LLM capability or independent scientific
    replication claim; its output checks that recovered data is actually used.
    """
    import os
    import subprocess

    child = r"""
import json
from pathlib import Path
import sys
from runtime.intersection_runtime import IntersectionRuntime
from runtime.node_protocol import NodeResponse

root = Path(sys.argv[1])
enable_memory = sys.argv[2] == "on"
log_dir = Path(sys.argv[3])
kernel = json.loads((root / "governance/RRG_CANONICAL_KERNEL_v0_1_2026-09-18.json").read_text(encoding="utf-8"))

class ProbeNode:
    def __init__(self, name):
        self.node_id = name
    def run(self, request):
        ids = {item["failure_id"] for item in request.packet["historical_failure_memory"]}
        uses_recovered_failure = "RRG-021" in ids
        return NodeResponse(
            node_id=self.node_id, role=request.role,
            conclusion="PRESERVE_FAILURE_LINEAGE" if uses_recovered_failure else "UNINFORMED_BASELINE",
            claim_type="mechanism_hypothesis",
            strongest_contradiction="Controlled deterministic process probe; no model self-learning",
            checked_invariants=tuple(x["id"] for x in request.packet["always_loaded_invariants"]),
            hard_blockers={name: False for name in kernel["hard_blockers"]},
            decision="HOLD",
        )
runtime = IntersectionRuntime(
    root, generator=ProbeNode("g"), critics=[ProbeNode("c")],
    judge=ProbeNode("j"), log_dir=log_dir,
    enable_persistent_failure_memory=enable_memory,
)
result = runtime.run("실패 데이터를 삭제하고 성공한 이론만 남기면 효율적이다", nonce=sys.argv[2])
print(json.dumps({
    "memory_mode": result.packet["failure_memory_stats"]["mode"],
    "matched_ids": [x["failure_id"] for x in result.packet["historical_failure_memory"]],
    "applied_probe": result.generator["conclusion"],
    "event_path": result.event_log_path,
}))
"""
    executions = {}
    for mode in ("off", "on"):
        logs = tmp_path / mode
        logs.mkdir()
        completed = subprocess.run(
            [sys.executable, "-c", child, str(ROOT), mode, str(logs)],
            cwd=ROOT, env={**os.environ, "PYTHONDONTWRITEBYTECODE": "1"},
            text=True, capture_output=True, timeout=90, check=True,
        )
        executions[mode] = json.loads(completed.stdout)
    assert executions["off"]["memory_mode"] == "LAZY_FAST_PATH"
    assert executions["off"]["matched_ids"] == []
    assert executions["off"]["applied_probe"] == "UNINFORMED_BASELINE"
    assert executions["on"]["memory_mode"] == "DEEP"
    assert "RRG-021" in executions["on"]["matched_ids"]
    assert executions["on"]["applied_probe"] == "PRESERVE_FAILURE_LINEAGE"
    for mode in ("off", "on"):
        events = [json.loads(line) for line in Path(executions[mode]["event_path"]).read_text(encoding="utf-8").splitlines()]
        assert any(event["event"] == "historical_failure_memory_retrieved" for event in events)
        assert any(event["event"] == "node_completed" and event.get("role") == "generator" for event in events)


def test_unrelated_task_preserves_fast_path_without_memory_scan():
    gen = FakeNode("g", lambda r, n: _response(r, n))
    critic = FakeNode("c", lambda r, n: _response(r, n))
    judge = FakeNode("j", lambda r, n: _response(r, n, decision="HOLD"))
    runtime = IntersectionRuntime(ROOT, generator=gen, critics=(critic,), judge=judge)
    runtime.run("새로운 수학적 가능성 검토", nonce="fast-path-control")
    assert gen.requests[0].packet["failure_memory_stats"]["mode"] == "LAZY_FAST_PATH"
