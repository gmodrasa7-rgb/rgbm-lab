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
