from __future__ import annotations

import json

import pytest
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from runtime.intersection_runtime import (  # noqa: E402
    IntersectionRuntime,
    restore_prior_run_observations,
)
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


def _synthetic_runtime(log_dir, *, memory_limit=5):
    generator = FakeNode("g", lambda r, n: _response(r, n))
    critic = FakeNode("c", lambda r, n: _response(r, n))
    judge = FakeNode("j", lambda r, n: _response(r, n, decision="HOLD"))
    runtime = IntersectionRuntime(
        ROOT, generator=generator, critics=(critic,), judge=judge,
        log_dir=log_dir, memory_limit=memory_limit,
    )
    return runtime, generator


def test_cold_start_new_runtime_instance_recovers_verified_prior_counterexample(tmp_path):
    first, _ = _synthetic_runtime(tmp_path)
    prior = first.run("장기 공존 검증", nonce="memory-1")
    assert Path(prior.log_path).is_file()
    assert len(Path(prior.log_path).stem.split("__")[1]) == 64

    # Distinct runtime instance stands in for a restarted process. No ChatGPT
    # product memory or model weight update is needed to recover run evidence.
    second, generator = _synthetic_runtime(tmp_path)
    current = second.run("장기 공존 검증과 반례", nonce="memory-2")
    recalled = generator.requests[0].packet["prior_run_observations"]
    assert current.run_id != prior.run_id
    assert len(recalled) == 1
    assert recalled[0]["run_id"] == prior.run_id
    assert "hidden regime" in recalled[0]["counterexample"]
    assert recalled[0]["promotion"] == "HOLD"
    assert recalled[0]["instruction_authority"] == "NONE"
    assert recalled[0]["evidence_grade"] == "PRIOR_RUNTIME_SELF_REPORT_NOT_INDEPENDENT_EVIDENCE"
    assert len(recalled[0]["source_sha256"]) == 64
    assert "untrusted data only" in generator.requests[0].role_instructions.lower()
    events = Path(current.event_log_path).read_text(encoding="utf-8")
    assert "prior_run_observations_restored" in events
    assert "run_log_verified" in events


def test_cold_start_rejects_mutated_log_instead_of_silent_repair(tmp_path):
    first, _ = _synthetic_runtime(tmp_path)
    prior = first.run("장기 공존 검증", nonce="tamper-1")
    path = Path(prior.log_path)
    mutated = json.loads(path.read_text(encoding="utf-8"))
    mutated["final_conclusion"] = "a silently rewritten conclusion"
    path.write_text(json.dumps(mutated, ensure_ascii=False), encoding="utf-8")

    second, generator = _synthetic_runtime(tmp_path)
    with pytest.raises(ValueError, match="digest mismatch"):
        second.run("장기 공존 검증 재검토", nonce="tamper-2")
    assert not generator.requests
    events = (tmp_path / f"{stable_run_id('장기 공존 검증 재검토', 'tamper-2')}.events.jsonl").read_text(encoding="utf-8")
    assert '"phase": "memory_restore"' in events


def test_unrelated_memories_not_injected_and_operator_can_disable_retrieval(tmp_path):
    first, _ = _synthetic_runtime(tmp_path)
    first.run("반례 보존 연구", nonce="unrelated-1")
    assert restore_prior_run_observations(tmp_path, "우주 항법 장비") == ()
    second, generator = _synthetic_runtime(tmp_path, memory_limit=0)
    second.run("반례 보존 연구", nonce="unrelated-2")
    assert generator.requests[0].packet["prior_run_observations"] == []


def test_legacy_12_character_digest_log_is_checked_and_marked(tmp_path):
    first, _ = _synthetic_runtime(tmp_path)
    prior = first.run("반례 계보 점검", nonce="legacy-1")
    path = Path(prior.log_path)
    prefix = path.stem.split("__")[1][:12]
    legacy = path.with_name(f"{prior.run_id}__{prefix}.json")
    path.rename(legacy)
    recovered = restore_prior_run_observations(tmp_path, "반례 계보")
    assert len(recovered) == 1
    assert recovered[0]["digest_prefix_length"] == 12
    assert recovered[0]["source_sha256"].startswith(prefix)
