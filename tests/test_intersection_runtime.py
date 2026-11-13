from __future__ import annotations

import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from runtime.intersection_runtime import IntersectionRuntime  # noqa: E402
TEST_MEMORY_KEY = bytes(range(32))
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


def test_real_node_ablation_harness_routes_all_three_conditions(tmp_path):
    """Only verifies the experimental plumbing, never model performance gain."""
    from dataclasses import replace
    from hashlib import sha256
    from tools.run_intersection import CANDIDATE_SKILL, compare_memory_conditions

    def generator_response(request, node_id):
        memory = {row["failure_id"] for row in request.packet["historical_failure_memory"]}
        has_skill = "Candidate skill under evaluation" in request.role_instructions
        if has_skill:
            conclusion = "SKILL_INTERVENTION"
        elif "RRG-021" in memory:
            conclusion = "MEMORY_INTERVENTION"
        else:
            conclusion = "NO_DEEP_MEMORY"
        return replace(_response(request, node_id, decision="HOLD"), conclusion=conclusion)

    generator = FakeNode("g", generator_response)
    critic = FakeNode("c", lambda r, n: _response(r, n, decision="HOLD"))
    judge = FakeNode("j", lambda r, n: _response(r, n, decision="HOLD"))
    task = "실패 데이터를 삭제하고 성공한 이론만 남기면 효율적이다"
    report = compare_memory_conditions(
        ROOT, task, generator=generator, critics=(critic,), judge=judge,
        log_dir=tmp_path, nonce="test-triarm",
    )
    assert set(report["execution_order"]) == {
        "memory_off", "memory_on", "candidate_skill"
    }
    assert len(report["execution_order"]) == 3
    assert report["candidate_skill_sha256"] == sha256(
        CANDIDATE_SKILL.encode("utf-8")
    ).hexdigest()
    observed = report["observations"]
    assert observed["memory_off"]["failure_memory_mode"] == "LAZY_FAST_PATH"
    assert observed["memory_off"]["failure_refs"] == []
    assert observed["memory_off"]["generator_conclusion"] == "NO_DEEP_MEMORY"
    assert "RRG-021" in observed["memory_on"]["failure_refs"]
    assert observed["memory_on"]["generator_conclusion"] == "MEMORY_INTERVENTION"
    assert "RRG-021" in observed["candidate_skill"]["failure_refs"]
    assert observed["candidate_skill"]["generator_conclusion"] == "SKILL_INTERVENTION"
    assert report["candidate_promoted"] is False
    assert report["general_capability_gain_proven"] is False
    assert report["independent_blind_quality_evaluation"] is False
    assert report["prompt_budget_equivalence_verified"] is False
    # The wrapper changes the generator only, preserving evaluator blindness to skill text.
    assert sum("Candidate skill under evaluation" in req.role_instructions
               for req in generator.requests) == 1
    assert all("Candidate skill under evaluation" not in req.role_instructions
               for req in critic.requests + judge.requests)
    for arm in report["execution_order"]:
        assert Path(observed[arm]["event_log_path"]).is_file()
        assert Path(observed[arm]["result_log_path"]).is_file()


def test_invalid_candidate_skill_cannot_be_run(tmp_path):
    import pytest
    from tools.run_intersection import compare_memory_conditions

    generator = FakeNode("g", lambda r, n: _response(r, n, decision="HOLD"))
    critic = FakeNode("c", lambda r, n: _response(r, n, decision="HOLD"))
    judge = FakeNode("j", lambda r, n: _response(r, n, decision="HOLD"))
    with pytest.raises(ValueError, match="1-4000"):
        compare_memory_conditions(
            ROOT, "실패를 검토한다", generator=generator, critics=(critic,),
            judge=judge, log_dir=tmp_path, skill="",
        )
    assert not generator.requests


def test_ablation_arm_order_is_deterministic(tmp_path):
    from tools.run_intersection import compare_memory_conditions

    gen = FakeNode("g", lambda r, n: _response(r, n, decision="HOLD"))
    cri = FakeNode("c", lambda r, n: _response(r, n, decision="HOLD"))
    jdg = FakeNode("j", lambda r, n: _response(r, n, decision="HOLD"))
    kwargs = dict(
        root=ROOT, query="실패한 결과를 보존한다", generator=gen,
        critics=(cri,), judge=jdg, log_dir=tmp_path,
    )
    one = compare_memory_conditions(**kwargs, nonce="first")
    two = compare_memory_conditions(**kwargs, nonce="second")
    assert one["execution_order"] == two["execution_order"]
    assert all(one["observations"][arm]["failure_memory_mode"] ==
               two["observations"][arm]["failure_memory_mode"]
               for arm in one["execution_order"])


def test_evaluation_can_force_memory_for_novel_non_keyword_task():
    query = "새로운 정리의 증명 전략을 비교한다"
    gen = FakeNode("g", lambda r, n: _response(r, n, decision="HOLD"))
    critic = FakeNode("c", lambda r, n: _response(r, n, decision="HOLD"))
    judge = FakeNode("j", lambda r, n: _response(r, n, decision="HOLD"))
    runtime = IntersectionRuntime(
        ROOT, generator=gen, critics=(critic,), judge=judge,
        enable_persistent_failure_memory=True,
        force_failure_memory_for_evaluation=True,
    )
    runtime.run(query, nonce="force-history-for-novel-query")
    assert gen.requests[0].packet["failure_memory_stats"]["mode"] == "DEEP"
    assert gen.requests[0].packet["failure_memory_stats"]["compiled_records"] > 0


def test_evaluation_force_never_overrides_memory_off_control():
    query = "새로운 정리의 증명 전략을 비교한다"
    gen = FakeNode("g", lambda r, n: _response(r, n, decision="HOLD"))
    critic = FakeNode("c", lambda r, n: _response(r, n, decision="HOLD"))
    judge = FakeNode("j", lambda r, n: _response(r, n, decision="HOLD"))
    runtime = IntersectionRuntime(
        ROOT, generator=gen, critics=(critic,), judge=judge,
        enable_persistent_failure_memory=False,
        force_failure_memory_for_evaluation=True,
    )
    runtime.run(query, nonce="force-cannot-enable-off-control")
    assert gen.requests[0].packet["failure_memory_stats"]["mode"] == "LAZY_FAST_PATH"
    assert gen.requests[0].packet["historical_failure_memory"] == []


def test_objective_benchmark_cases_are_reproducible_and_hidden_gold_is_scored():
    from tools.run_intersection import generate_objective_cases, strict_integer_answer
    a = generate_objective_cases(seed=20261011, count=5)
    b = generate_objective_cases(seed=20261011, count=5)
    assert a == b
    assert len({case["id"] for case in a}) == 5
    for case in a:
        assert "mod m" in case["query"]
        assert "gold" in case
        assert str(case["gold"]).isdigit()
    assert strict_integer_answer(" 17\n") == "17"
    assert strict_integer_answer("00017") is None
    assert strict_integer_answer("The answer is 17") is None
    assert strict_integer_answer("17.0") is None
    assert strict_integer_answer("17 trailing") is None
    assert strict_integer_answer("1\\n7") is None


def test_objective_benchmark_rejects_candidate_regression(tmp_path):
    """A deterministic probe checks experimental scoring, not real LLM quality."""
    from dataclasses import replace
    from hashlib import sha256
    import re
    from tools.run_intersection import benchmark_memory_effect

    def generator_response(request, node_id):
        match = re.search(r"a=(\d+), b=(\d+), c=(\d+), m=(\d+)", request.query)
        assert match
        a, b, c, m = map(int, match.groups())
        answer = str((a * b + c) % m)
        if "Candidate skill under evaluation" in request.role_instructions:
            answer = "incorrect despite skill"  # Regression must be observable.
        return replace(_response(request, node_id, decision="HOLD"), conclusion=answer)

    gen = FakeNode("g", generator_response)
    critic = FakeNode("c", lambda r, n: _response(r, n, decision="HOLD"))
    judge = FakeNode("j", lambda r, n: _response(r, n, decision="HOLD"))
    report = benchmark_memory_effect(
        ROOT, generator=gen, critics=(critic,), judge=judge,
        log_dir=tmp_path, seed=20261011, count=2,
    )
    assert report["scores"] == {
        "memory_off": {"correct": 2, "of": 2},
        "memory_on": {"correct": 2, "of": 2},
        "candidate_skill": {"correct": 0, "of": 2},
    }
    assert report["automatic_skill_promotion"] is False
    assert report["general_skill_improvement_proven"] is False
    assert report["baseline_contains_shared_canonical_context"] is True
    saved = Path(report["report_path"]).read_bytes()
    assert sha256(saved).hexdigest() == report["report_sha256"]
    assert len(report["paired_cases"]) == 2
    assert len(gen.requests) == 6
    # A repeat cannot silently overwrite earlier experiments or event identity.
    second = benchmark_memory_effect(
        ROOT, generator=gen, critics=(critic,), judge=judge,
        log_dir=tmp_path, seed=20261011, count=2,
    )
    assert second["experiment_id"] != report["experiment_id"]
    assert second["report_path"] != report["report_path"]
    assert Path(report["report_path"]).read_bytes() == saved
    assert Path(second["report_path"]).is_file()
    assert second["paired_cases"][0]["results"]["memory_off"]["event_log_path"] != (
        report["paired_cases"][0]["results"]["memory_off"]["event_log_path"]
    )
    assert len(gen.requests) == 12


def test_objective_benchmark_rejects_invalid_case_count_without_node_calls(tmp_path):
    import pytest
    from tools.run_intersection import benchmark_memory_effect, generate_objective_cases
    for count in (0, 13, -1, "4", True):
        with pytest.raises(ValueError, match="count"):
            generate_objective_cases(20, count)
    gen = FakeNode("g", lambda r, n: _response(r, n))
    critic = FakeNode("c", lambda r, n: _response(r, n))
    judge = FakeNode("j", lambda r, n: _response(r, n))
    with pytest.raises(ValueError, match="count"):
        benchmark_memory_effect(
            ROOT, generator=gen, critics=(critic,), judge=judge,
            log_dir=tmp_path, seed=11, count=0,
        )
    assert not gen.requests


# Ported authenticated episodic-memory regressions; existing main tests retained.
def test_cold_start_retrieves_verified_episode_without_granting_authority(tmp_path):
    """A new runtime instance loads past experience; retrieval is not validation."""
    gen = FakeNode("g", lambda r, n: _response(r, n))
    critic = FakeNode("c", lambda r, n: _response(r, n))
    judge = FakeNode("j", lambda r, n: _response(r, n, decision="HOLD"))
    first = IntersectionRuntime(
        ROOT, generator=gen, critics=(critic,), judge=judge, log_dir=tmp_path, memory_authentication_key=TEST_MEMORY_KEY
    ).run("반례 재발 방지와 저장소 복원", nonce="first")
    assert first.log_path is not None
    assert Path(first.log_path).is_file()
    assert Path(first.log_path).with_suffix(".hmac").is_file()
    assert not list(tmp_path.glob("*.tmp"))

    gen2 = FakeNode("g2", lambda r, n: _response(r, n))
    critic2 = FakeNode("c2", lambda r, n: _response(r, n))
    judge2 = FakeNode("j2", lambda r, n: _response(r, n, decision="HOLD"))
    second = IntersectionRuntime(
        ROOT, generator=gen2, critics=(critic2,), judge=judge2, log_dir=tmp_path, memory_authentication_key=TEST_MEMORY_KEY
    ).run("반례 재발 방지와 저장소 복원", nonce="second", experience_mode="on")

    hints = gen2.requests[0].packet["restored_experience"]
    receipt = gen2.requests[0].packet["experience_restore_receipt"]
    assert len(hints) == 1
    assert hints[0]["source_run_id"] == first.run_id
    assert hints[0]["previous_status"] == "HOLD"  # negative result also retained
    assert hints[0]["evidence_status"] == "UNVERIFIED_SELF_REPORT"
    assert receipt["selected"] == 1
    assert receipt["trust"] == "UNTRUSTED_EPISODIC_HINT_NOT_CANONICAL_EVIDENCE"
    assert second.final_status == "HOLD"
    assert "restored_experience" not in gen2.requests[0].canonical_context
    assert "restored_experience" not in critic2.requests[0].packet
    assert "restored_experience" not in judge2.requests[0].packet
    assert "experience_restore_receipt" not in critic2.requests[0].packet
    assert "experience_restore_receipt" not in judge2.requests[0].packet

    events = [
        json.loads(line)
        for line in Path(second.event_log_path).read_text(encoding="utf-8").splitlines()
    ]
    assert any(e["event"] == "result_readback_verified" for e in events)



def test_cold_start_rejects_tampered_episode(tmp_path):
    gen = FakeNode("g", lambda r, n: _response(r, n))
    critic = FakeNode("c", lambda r, n: _response(r, n))
    judge = FakeNode("j", lambda r, n: _response(r, n))
    first = IntersectionRuntime(
        ROOT, generator=gen, critics=(critic,), judge=judge, log_dir=tmp_path, memory_authentication_key=TEST_MEMORY_KEY
    ).run("기억 위변조 검출 사례", nonce="original")
    path = Path(first.log_path)
    record = json.loads(path.read_text(encoding="utf-8"))
    record["final_conclusion"] = "tampered"
    path.write_text(json.dumps(record, ensure_ascii=False), encoding="utf-8")

    gen2 = FakeNode("g2", lambda r, n: _response(r, n))
    result = IntersectionRuntime(
        ROOT,
        generator=gen2,
        critics=(FakeNode("c2", lambda r, n: _response(r, n)),),
        judge=FakeNode("j2", lambda r, n: _response(r, n)),
        log_dir=tmp_path, memory_authentication_key=TEST_MEMORY_KEY,
    ).run("기억 위변조 검출 사례", nonce="fresh", experience_mode="on")
    assert gen2.requests[0].packet["restored_experience"] == []
    assert gen2.requests[0].packet["experience_restore_receipt"]["rejected"] >= 1
    # Canonical context truncation is a safety HOLD, not a successful promotion.
    truncated = [entry for entry in result.packet["canonical_context_manifest"] if entry["truncated"]]
    if truncated:
        assert result.final_status == "HOLD"
        assert any("context was truncated" in reason for reason in result.gate["reasons"])
    else:
        assert result.final_status == "MODIFY"



def test_without_persistent_store_never_claims_restoration():
    gen = FakeNode("g", lambda r, n: _response(r, n))
    runtime = IntersectionRuntime(
        ROOT,
        generator=gen,
        critics=(FakeNode("c", lambda r, n: _response(r, n)),),
        judge=FakeNode("j", lambda r, n: _response(r, n)),
    )
    runtime.run("기억 없는 새 세션", nonce="unpersisted", experience_mode="on")
    assert gen.requests[0].packet["restored_experience"] == []
    assert (
        gen.requests[0].packet["experience_restore_receipt"]["status"]
        == "NO_PERSISTENT_STORE"
    )



def test_episode_scan_tolerates_disappearing_file(tmp_path, monkeypatch):
    from hashlib import sha256
    from runtime.intersection_runtime import retrieve_verified_prior_experiences

    payload = {
        "run_id": "disappearing",
        "query": "독립 기억 복원",
        "timestamp_utc": "2026-10-11T00:00:00Z",
        "final_status": "HOLD",
        "final_conclusion": "재현 불명확",
        "judge": {"strongest_contradiction": "기록 사라짐"},
    }
    short_hash = sha256(
        json.dumps(payload, sort_keys=True, ensure_ascii=False).encode("utf-8")
    ).hexdigest()[:12]
    path = tmp_path / f"disappearing__{short_hash}.json"
    path.write_text(json.dumps(payload, ensure_ascii=False), encoding="utf-8")

    original_stat = Path.stat
    calls = 0

    def disappearing_stat(self, *args, **kwargs):
        nonlocal calls
        if self.name == path.name:
            calls += 1
            if calls > 1:
                raise FileNotFoundError("removed between is_file and stat")
        return original_stat(self, *args, **kwargs)

    monkeypatch.setattr(Path, "stat", disappearing_stat)
    results, receipt = retrieve_verified_prior_experiences(tmp_path, "독립 기억 복원", authentication_key=TEST_MEMORY_KEY)
    assert results == []
    assert receipt["rejected"] >= 1



def test_matched_memory_ablation_mode_records_actual_exposure(tmp_path):
    """Memory exposure is measurable; score gain or causal use is not implied."""
    from shutil import copy2

    def node_factory(node_id):
        return FakeNode(node_id, lambda r, n: _response(r, n, decision="HOLD"))

    baseline = IntersectionRuntime(
        ROOT,
        generator=node_factory("g0"),
        critics=(node_factory("c0"),),
        judge=node_factory("j0"),
        log_dir=tmp_path, memory_authentication_key=TEST_MEMORY_KEY,
    )
    seeded = baseline.run("메모리 독립검증 재귀개선", nonce="memory-seed")
    assert Path(seeded.log_path).is_file()

    off_dir = tmp_path / "off"
    on_dir = tmp_path / "on"
    off_dir.mkdir()
    on_dir.mkdir()
    copy2(seeded.log_path, off_dir / Path(seeded.log_path).name)
    copy2(Path(seeded.log_path).with_suffix(".hmac"), off_dir / Path(seeded.log_path).with_suffix(".hmac").name)
    copy2(seeded.log_path, on_dir / Path(seeded.log_path).name)
    copy2(Path(seeded.log_path).with_suffix(".hmac"), on_dir / Path(seeded.log_path).with_suffix(".hmac").name)

    gen_off = node_factory("g-off")
    off = IntersectionRuntime(
        ROOT,
        generator=gen_off,
        critics=(node_factory("c-off"),),
        judge=node_factory("j-off"),
        log_dir=off_dir, memory_authentication_key=TEST_MEMORY_KEY,
    ).run("메모리 독립검증 재귀개선", nonce="memory-off", experience_mode="off")
    assert gen_off.requests[0].packet["restored_experience"] == []
    assert gen_off.requests[0].packet["experience_restore_receipt"]["status"] == "DISABLED_FOR_ABLATION"
    off_record = json.loads(Path(off.log_path).read_text(encoding="utf-8"))
    assert off_record["experience_mode"] == "off"
    assert off_record["experience_exposure"] == "none"
    assert off_record["retrieved_episode_run_ids"] == []
    assert off_record["experience_applied_verified"] is False

    gen_on = node_factory("g-on")
    on = IntersectionRuntime(
        ROOT,
        generator=gen_on,
        critics=(node_factory("c-on"),),
        judge=node_factory("j-on"),
        log_dir=on_dir, memory_authentication_key=TEST_MEMORY_KEY,
    ).run("메모리 독립검증 재귀개선", nonce="memory-on", experience_mode="on")
    assert any(
        hint["source_run_id"] == seeded.run_id
        for hint in gen_on.requests[0].packet["restored_experience"]
    )
    on_record = json.loads(Path(on.log_path).read_text(encoding="utf-8"))
    assert on_record["experience_mode"] == "on"
    assert on_record["experience_exposure"] == "generator_only"
    assert seeded.run_id in on_record["retrieved_episode_run_ids"]
    assert on_record["experience_applied_verified"] is False
    assert off.final_status == on.final_status == "HOLD"



def test_memory_ablation_rejects_unknown_mode():
    node = FakeNode("g", lambda r, n: _response(r, n))
    runtime = IntersectionRuntime(
        ROOT, generator=node,
        critics=(FakeNode("c", lambda r, n: _response(r, n)),),
        judge=FakeNode("j", lambda r, n: _response(r, n)),
    )
    try:
        runtime.run("메모리 비교", experience_mode="silently_enable")
    except ValueError as exc:
        assert "experience_mode must be on or off" in str(exc)
    else:
        raise AssertionError("unknown experience mode must be refused")



def test_memory_ablation_same_nonce_has_distinct_run_receipts(tmp_path):
    """An ON/OFF comparison must not merge its event streams or run ids."""
    def n(node_id):
        return FakeNode(node_id, lambda request, nid: _response(request, nid))

    off = IntersectionRuntime(
        ROOT, generator=n("g0"), critics=(n("c0"),), judge=n("j0"),
        log_dir=tmp_path, memory_authentication_key=TEST_MEMORY_KEY,
    ).run("같은 사례와 같은 nonce", nonce="paired", experience_mode="off")
    on = IntersectionRuntime(
        ROOT, generator=n("g1"), critics=(n("c1"),), judge=n("j1"),
        log_dir=tmp_path, memory_authentication_key=TEST_MEMORY_KEY,
    ).run("같은 사례와 같은 nonce", nonce="paired", experience_mode="on")

    assert off.run_id != on.run_id
    # The same-nonce OFF run must not become an answer-bearing ON memory.
    assert on.packet["restored_experience"] == []
    assert on.packet["experience_restore_receipt"]["same_nonce_baseline_excluded"] >= 1
    assert Path(off.event_log_path) != Path(on.event_log_path)
    assert Path(off.log_path) != Path(on.log_path)
    off_records = [
        json.loads(line)
        for line in Path(off.event_log_path).read_text(encoding="utf-8").splitlines()
    ]
    on_records = [
        json.loads(line)
        for line in Path(on.event_log_path).read_text(encoding="utf-8").splitlines()
    ]
    assert {e["run_id"] for e in off_records} == {off.run_id}
    assert {e["run_id"] for e in on_records} == {on.run_id}



def test_memory_retrieval_quarantines_stale_core_provenance(tmp_path):
    """Even a rehashed file cannot silently transplant outdated canon."""
    from hashlib import sha256
    from runtime.intersection_runtime import _episode_mac

    def n(node_id):
        return FakeNode(node_id, lambda request, nid: _response(request, nid))

    seeded = IntersectionRuntime(
        ROOT, generator=n("g0"), critics=(n("c0"),), judge=n("j0"),
        log_dir=tmp_path, memory_authentication_key=TEST_MEMORY_KEY,
    ).run("기억 정본 충돌 확인", nonce="seed")
    old_path = Path(seeded.log_path)
    record = json.loads(old_path.read_text(encoding="utf-8"))
    core_path = "runtime/OPEN_RECURSIVE_KERNEL_v0_2.json"
    for item in record["canonical_context_manifest"]:
        if item["path"] == core_path:
            item["sha256"] = "0" * 64
            break
    else:
        raise AssertionError("runtime kernel core provenance should exist")
    digest = sha256(
        json.dumps(record, sort_keys=True, ensure_ascii=False).encode("utf-8")
    ).hexdigest()[:12]
    rewritten = tmp_path / f"{seeded.run_id}__{digest}.json"
    rewritten.write_text(json.dumps(record, ensure_ascii=False), encoding="utf-8")
    rewritten.with_suffix(".hmac").write_text(_episode_mac(TEST_MEMORY_KEY, record) + "\n", encoding="ascii")
    old_path.unlink()

    gen = n("g1")
    res = IntersectionRuntime(
        ROOT, generator=gen, critics=(n("c1"),), judge=n("j1"),
        log_dir=tmp_path, memory_authentication_key=TEST_MEMORY_KEY,
    ).run("기억 정본 충돌 확인", nonce="new", experience_mode="on")

    assert gen.requests[0].packet["restored_experience"] == []
    assert gen.requests[0].packet["experience_restore_receipt"]["rejected"] >= 1
    assert gen.requests[0].packet["experience_restore_receipt"]["stale_canonical_rejected"] >= 1
    assert gen.requests[0].packet["experience_restore_receipt"]["status"] == "STALE_CANONICAL_SOURCES_QUARANTINED"
    # Canonical context truncation is a safety HOLD, not a successful promotion.
    truncated = [entry for entry in res.packet["canonical_context_manifest"] if entry["truncated"]]
    if truncated:
        assert res.final_status == "HOLD"
        assert any("context was truncated" in reason for reason in res.gate["reasons"])
    else:
        assert res.final_status == "MODIFY"



def test_authenticated_memory_flags_noncore_context_drift(tmp_path):
    """A changed non-core source must not silently look like unchanged context."""
    from hashlib import sha256
    from runtime.intersection_runtime import (
        _episode_mac, retrieve_verified_prior_experiences,
    )

    def node(node_id):
        return FakeNode(node_id, lambda request, nid: _response(request, nid, decision="HOLD"))

    query = "비핵심 자료 변경을 기억 영수증에 표시"
    first = IntersectionRuntime(
        ROOT, generator=node("g-original"), critics=(node("c-original"),),
        judge=node("j-original"), log_dir=tmp_path,
        memory_authentication_key=TEST_MEMORY_KEY,
    ).run(query, nonce="drift-seed")
    old_path = Path(first.log_path)
    record = json.loads(old_path.read_text(encoding="utf-8"))
    current_manifest = list(record["canonical_context_manifest"])
    # Keep the two safety kernels unchanged; only another source has drifted.
    extra_path = "research/noncore-source-for-drift-regression.md"
    current_manifest.append({"path": extra_path, "sha256": "b" * 64})
    record["canonical_context_manifest"].append(
        {"path": extra_path, "sha256": "a" * 64}
    )
    digest = sha256(
        json.dumps(record, sort_keys=True, ensure_ascii=False).encode("utf-8")
    ).hexdigest()[:12]
    rewritten = tmp_path / f"{first.run_id}__{digest}.json"
    rewritten.write_text(json.dumps(record, ensure_ascii=False), encoding="utf-8")
    rewritten.with_suffix(".hmac").write_text(
        _episode_mac(TEST_MEMORY_KEY, record) + "\n", encoding="ascii"
    )
    old_path.with_suffix(".hmac").unlink()
    old_path.unlink()

    hints, receipt = retrieve_verified_prior_experiences(
        tmp_path, query, authentication_key=TEST_MEMORY_KEY,
        expected_context_manifest=current_manifest,
    )
    assert receipt["selected"] == 1
    assert receipt["stale_canonical_rejected"] == 0
    assert hints[0]["source_context_drift"] is True
    assert hints[0]["evidence_status"] == "UNVERIFIED_SELF_REPORT"


def test_unsigned_legacy_memory_is_inert_until_trusted_migration(tmp_path):
    """A filename digest is public and does not authenticate past output."""
    from hashlib import sha256
    from runtime.intersection_runtime import retrieve_verified_prior_experiences

    record = {
        "run_id": "historical",
        "query": "서명없는 기록",
        "final_status": "HOLD",
        "final_conclusion": "previous self-report",
        "judge": {"strongest_contradiction": "unknown"},
    }
    digest = sha256(
        json.dumps(record, sort_keys=True, ensure_ascii=False).encode("utf-8")
    ).hexdigest()[:12]
    (tmp_path / f"historical__{digest}.json").write_text(
        json.dumps(record, ensure_ascii=False), encoding="utf-8"
    )
    hits, receipt = retrieve_verified_prior_experiences(
        tmp_path, "서명없는 기록", authentication_key=TEST_MEMORY_KEY
    )
    assert hits == []
    assert receipt["authentication_rejected"] >= 1
    assert receipt["status"] == "AUTHENTICATION_REJECTED"
    assert receipt["selected"] == 0



def test_authenticated_memory_rejects_attacker_rehash(tmp_path):
    """An attacker may recompute the public hash but cannot forge its HMAC."""
    from hashlib import sha256
    from runtime.intersection_runtime import _episode_mac, retrieve_verified_prior_experiences

    record = {
        "run_id": "authenticated",
        "query": "서명된 회수 검증",
        "final_status": "HOLD",
        "final_conclusion": "original",
        "judge": {"strongest_contradiction": "needs independent proof"},
    }
    digest = sha256(
        json.dumps(record, sort_keys=True, ensure_ascii=False).encode("utf-8")
    ).hexdigest()[:12]
    original = tmp_path / f"authenticated__{digest}.json"
    original.write_text(json.dumps(record, ensure_ascii=False), encoding="utf-8")
    original.with_suffix(".hmac").write_text(
        _episode_mac(TEST_MEMORY_KEY, record), encoding="ascii"
    )
    valid, valid_receipt = retrieve_verified_prior_experiences(
        tmp_path, "서명된 회수 검증", authentication_key=TEST_MEMORY_KEY
    )
    assert len(valid) == 1
    assert valid_receipt["selected"] == 1

    record["final_conclusion"] = "forged"
    digest = sha256(
        json.dumps(record, sort_keys=True, ensure_ascii=False).encode("utf-8")
    ).hexdigest()[:12]
    forged = tmp_path / f"authenticated__{digest}.json"
    forged.write_text(json.dumps(record, ensure_ascii=False), encoding="utf-8")
    # The attacker copies the real tag but cannot produce one for changed content.
    forged.with_suffix(".hmac").write_text(
        original.with_suffix(".hmac").read_text(encoding="ascii"), encoding="ascii"
    )
    original.unlink()
    original.with_suffix(".hmac").unlink()
    denied, receipt = retrieve_verified_prior_experiences(
        tmp_path, "서명된 회수 검증", authentication_key=TEST_MEMORY_KEY
    )
    assert denied == []
    assert receipt["authentication_rejected"] >= 1



def test_memory_key_absent_does_not_replay_authenticated_history(tmp_path):
    from runtime.intersection_runtime import retrieve_verified_prior_experiences
    items, receipt = retrieve_verified_prior_experiences(
        tmp_path, "비밀키가 없을때", authentication_key=None
    )
    assert items == []
    assert receipt["status"] == "AUTHENTICATION_KEY_REQUIRED"



def test_memory_authentication_key_never_exposed_to_generator(tmp_path):
    from runtime.intersection_runtime import IntersectionRuntime

    gen = FakeNode("g", lambda r, n: _response(r, n, decision="HOLD"))
    runtime = IntersectionRuntime(
        ROOT, generator=gen,
        critics=(FakeNode("c", lambda r, n: _response(r, n, decision="HOLD")),),
        judge=FakeNode("j", lambda r, n: _response(r, n, decision="HOLD")),
        log_dir=tmp_path, memory_authentication_key=TEST_MEMORY_KEY,
    )
    result = runtime.run("비밀키는 노드에게 전달 금지", nonce="secret", experience_mode="on")
    assert result.log_path is not None
    assert Path(result.log_path).with_suffix(".hmac").is_file()
    assert TEST_MEMORY_KEY.hex() not in json.dumps(gen.requests[0].to_dict())
    assert TEST_MEMORY_KEY.hex() not in Path(result.log_path).read_text(encoding="utf-8")



def test_authenticated_memory_key_rotation_blocks_unauthorized_replay(tmp_path):
    from runtime.intersection_runtime import IntersectionRuntime

    def node(node_id):
        return FakeNode(node_id, lambda r, n: _response(r, n, decision="HOLD"))

    first = IntersectionRuntime(
        ROOT, generator=node("g0"), critics=(node("c0"),),
        judge=node("j0"), log_dir=tmp_path,
        memory_authentication_key=TEST_MEMORY_KEY,
    ).run("동일 기록의 다른 키 거부", nonce="seed")
    assert first.log_path is not None
    wrong_key = bytes((value + 1) % 256 for value in TEST_MEMORY_KEY)
    gen = node("g1")
    IntersectionRuntime(
        ROOT, generator=gen, critics=(node("c1"),),
        judge=node("j1"), log_dir=tmp_path,
        memory_authentication_key=wrong_key,
    ).run("동일 기록의 다른 키 거부", nonce="second", experience_mode="on")
    packet = gen.requests[0].packet
    assert packet["restored_experience"] == []
    assert packet["experience_restore_receipt"]["authentication_rejected"] >= 1



def test_runtime_memory_replay_without_key_is_disabled(tmp_path):
    def node(node_id):
        return FakeNode(node_id, lambda r, n: _response(r, n, decision="HOLD"))
    gen = node("g")
    IntersectionRuntime(
        ROOT, generator=gen, critics=(node("c"),),
        judge=node("j"), log_dir=tmp_path,
    ).run("인증키가 없는 모델", nonce="no-key", experience_mode="on")
    assert gen.requests[0].packet["restored_experience"] == []
    assert gen.requests[0].packet["experience_restore_receipt"]["status"] == "AUTHENTICATION_KEY_REQUIRED"



def test_repeated_run_nonce_never_overwrites_previous_audit_log(tmp_path):
    """A retried job remains a distinct durable episode."""
    def node(node_id):
        return FakeNode(node_id, lambda r, n: _response(r, n, decision="HOLD"))

    runtime = IntersectionRuntime(
        ROOT, generator=node("g"), critics=(node("c"),),
        judge=node("j"), log_dir=tmp_path,
        memory_authentication_key=TEST_MEMORY_KEY,
    )
    first = runtime.run("반복되는 동일 작업", nonce="same-job", experience_mode="off")
    before = Path(first.event_log_path).read_text(encoding="utf-8")
    again = runtime.run("반복되는 동일 작업", nonce="same-job", experience_mode="off")
    assert first.run_id != again.run_id
    assert Path(first.log_path).is_file()
    assert Path(again.log_path).is_file()
    assert Path(first.event_log_path) != Path(again.event_log_path)
    assert Path(first.event_log_path).read_text(encoding="utf-8") == before
    assert Path(first.log_path).with_suffix(".hmac").is_file()
    assert Path(again.log_path).with_suffix(".hmac").is_file()



def test_memory_on_cannot_steal_same_nonce_retried_baselines(tmp_path):
    """Exclude every matching comparison-group attempt, not only its first ID."""
    def node(node_id):
        return FakeNode(node_id, lambda r, n: _response(r, n, decision="HOLD"))

    for _ in range(2):
        IntersectionRuntime(
            ROOT, generator=node("g0"), critics=(node("c0"),),
            judge=node("j0"), log_dir=tmp_path,
            memory_authentication_key=TEST_MEMORY_KEY,
        ).run("동일 실험군 누출 검사", nonce="paired", experience_mode="off")

    generator = node("g-on")
    IntersectionRuntime(
        ROOT, generator=generator, critics=(node("c-on"),),
        judge=node("j-on"), log_dir=tmp_path,
        memory_authentication_key=TEST_MEMORY_KEY,
    ).run("동일 실험군 누출 검사", nonce="paired", experience_mode="on")
    packet = generator.requests[0].packet
    assert packet["restored_experience"] == []
    assert packet["experience_restore_receipt"]["same_nonce_baseline_excluded"] >= 2



def test_partial_episode_authentication_rejection_is_not_hidden(tmp_path):
    """Preserve good signed memory while surfacing tampered adjacent records."""
    from hashlib import sha256
    from runtime.intersection_runtime import _episode_mac, retrieve_verified_prior_experiences

    def store(run_id, conclusion, valid):
        payload = {
            "run_id": run_id,
            "query": "검증 감사 실험",
            "final_status": "HOLD",
            "final_conclusion": conclusion,
            "judge": {"strongest_contradiction": "외부 반증 미확인"},
        }
        digest = sha256(
            json.dumps(payload, sort_keys=True, ensure_ascii=False).encode("utf-8")
        ).hexdigest()[:12]
        path = tmp_path / f"{run_id}__{digest}.json"
        path.write_text(json.dumps(payload, ensure_ascii=False), encoding="utf-8")
        if valid:
            path.with_suffix(".hmac").write_text(
                _episode_mac(TEST_MEMORY_KEY, payload), encoding="ascii"
            )

    store("good", "good hypothesis", valid=True)
    store("unsigned", "unverified", valid=False)
    items, receipt = retrieve_verified_prior_experiences(
        tmp_path, "검증 감사 실험", authentication_key=TEST_MEMORY_KEY
    )
    assert len(items) == 1
    assert items[0]["source_run_id"] == "good"
    assert receipt["authentication_rejected"] >= 1
    assert receipt["status"] == "PARTIAL_AUTHENTICATION_REJECTIONS"



def test_auto_nonce_preserves_independent_same_query_history(tmp_path):
    """Default fresh runs must reuse real history; explicit pairs must remain isolated."""
    def node(node_id):
        return FakeNode(node_id, lambda r, n: _response(r, n, decision="HOLD"))

    seed = IntersectionRuntime(
        ROOT, generator=node("g-seed"), critics=(node("c-seed"),),
        judge=node("j-seed"), log_dir=tmp_path,
        memory_authentication_key=TEST_MEMORY_KEY,
    ).run("재귀기억 자동복원 독립 실행", experience_mode="off")

    gen = node("g-restored")
    later = IntersectionRuntime(
        ROOT, generator=gen, critics=(node("c-restored"),),
        judge=node("j-restored"), log_dir=tmp_path,
        memory_authentication_key=TEST_MEMORY_KEY,
    ).run("재귀기억 자동복원 독립 실행", experience_mode="on")

    assert seed.run_id != later.run_id
    assert seed.log_path is not None
    assert later.log_path is not None
    assert seed.run_id in [
        hint["source_run_id"]
        for hint in gen.requests[0].packet["restored_experience"]
    ]
    seeded = json.loads(Path(seed.log_path).read_text(encoding="utf-8"))
    restored = json.loads(Path(later.log_path).read_text(encoding="utf-8"))
    assert seeded["comparison_group_id"] != restored["comparison_group_id"]
    assert restored["experience_exposure"] == "generator_only"
    assert restored["experience_applied_verified"] is False


def test_authenticated_kill_outcome_survives_cold_start_as_negative_hint(tmp_path):
    """A rejected claim remains findable, but never becomes evaluator authority."""
    def node(node_id, decision="HOLD"):
        return FakeNode(node_id, lambda r, n: _response(r, n, decision=decision))

    first = IntersectionRuntime(
        ROOT,
        generator=node("g-kill"),
        critics=(node("c-kill"),),
        judge=node("j-kill", decision="KILL"),
        log_dir=tmp_path,
        memory_authentication_key=TEST_MEMORY_KEY,
    ).run("폐기 이력 재호출 회귀 검사", nonce="first", experience_mode="off")
    assert first.final_status == "KILL"
    assert first.log_path is not None
    assert Path(first.log_path).with_suffix(".hmac").is_file()

    generator = node("g-next")
    critic = node("c-next")
    judge = node("j-next")
    second = IntersectionRuntime(
        ROOT,
        generator=generator,
        critics=(critic,),
        judge=judge,
        log_dir=tmp_path,
        memory_authentication_key=TEST_MEMORY_KEY,
    ).run("폐기 이력 재호출 회귀 검사", nonce="second", experience_mode="on")

    hints = generator.requests[0].packet["restored_experience"]
    recalled = [item for item in hints if item["source_run_id"] == first.run_id]
    assert len(recalled) == 1
    assert recalled[0]["previous_status"] == "KILL"
    assert recalled[0]["historical_disposition"] == "REJECTED_NOT_FOR_PROMOTION"
    assert recalled[0]["evidence_status"] == "UNVERIFIED_SELF_REPORT"
    assert second.log_path is not None
    assert json.loads(Path(second.log_path).read_text(encoding="utf-8"))["experience_applied_verified"] is False
    assert "restored_experience" not in critic.requests[0].packet
    assert "restored_experience" not in judge.requests[0].packet
