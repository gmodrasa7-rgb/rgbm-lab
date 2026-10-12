from __future__ import annotations

import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from runtime.intersection_runtime import IntersectionRuntime  # noqa: E402
from runtime.node_protocol import NodeResponse, stable_run_id  # noqa: E402

TEST_MEMORY_KEY = bytes(range(32))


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

    # Canonical context truncation is a safety HOLD, not a successful promotion.
    truncated = [entry for entry in result.packet["canonical_context_manifest"] if entry["truncated"]]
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
