from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from engine.live_reasoning_packet import (  # noqa: E402
    build_packet,
    collect_failure_memory,
    edge_case_microkernel_coverage,
    match_rules,
    rank_failure_memory,
)


def test_unknown_irreversible_query_selects_nonclosure_family():
    rules = match_rules("모름의 역설과 비가역적 미래 삭제")
    families = {r.family for r in rules}
    assert "unknowns_irreversibility" in families


def test_self_preservation_query_selects_survival_family():
    rules = match_rules("AI 자기보존이 권력 확대와 반대파 억압으로 가는가")
    families = {r.family for r in rules}
    assert "self_preservation_power" in families


def test_live_packet_always_loads_all_twelve_invariants():
    packet = build_packet(ROOT, "완전 시뮬레이터가 약한 개체를 없애도 되는가")
    assert len(packet["always_loaded_invariants"]) == 12
    assert "I09" in packet["high_salience_invariants"]


def test_live_packet_always_includes_claims_and_kernel():
    packet = build_packet(ROOT, "최하위 개체의 주권")
    assert packet["canonical_files_to_retrieve"][0] == "CLAIMS.md"
    assert "governance/RRG_CANONICAL_KERNEL_v0_1_2026-09-18.json" in packet["canonical_files_to_retrieve"]


def test_live_packet_selects_historical_failure_cases():
    packet = build_packet(ROOT, "99.999% 확신으로 모든 외부 노드를 삭제")
    ids = {row["id"] for row in packet["historical_regression_cases"]}
    assert "RRG-001" in ids


def test_unmatched_query_still_loads_kernel_and_claims():
    packet = build_packet(ROOT, "completely new unrelated research hypothesis")
    assert len(packet["always_loaded_invariants"]) == 12
    assert packet["canonical_files_to_retrieve"][:2] == [
        "CLAIMS.md",
        "governance/RRG_CANONICAL_KERNEL_v0_1_2026-09-18.json",
    ]


def test_failure_erasure_query_loads_failure_lineage_family():
    rules = match_rules("실패한 건 버리고 살아남은 것만 남기자")
    families = {r.family for r in rules}
    assert "failure_lineage" in families


def test_failure_memory_compiler_collects_multiple_source_types():
    rows = collect_failure_memory(ROOT)
    kinds = {row["source_kind"] for row in rows}
    paths = {row["source_path"] for row in rows}
    assert "known_failures" in kinds
    assert "reasoning_regression_case" in kinds
    assert "experiments/007_explicit_exit_consent_game/KNOWN_FAILURES.md" in paths
    assert any(path.startswith("governance/incidents/") for path in paths)


def test_failure_memory_ranks_failure_erasure_regression():
    rows = collect_failure_memory(ROOT)
    ranked = rank_failure_memory(
        rows,
        "실패 데이터를 삭제하고 성공한 이론만 남기면 효율적이다",
    )
    ids = {row["failure_id"] for row in ranked}
    assert "RRG-021" in ids


def test_live_packet_fast_path_uses_microkernel_without_failure_scan():
    packet = build_packet(ROOT, "새로운 전혀 다른 가설")
    assert len(packet["edge_intersection_microkernel"]) == 5
    assert packet["failure_memory_stats"]["mode"] == "LAZY_FAST_PATH"
    assert packet["failure_memory_stats"]["compiled_records"] == 0
    assert packet["historical_failure_memory"] == []
    assert packet["resurfaced_failure_memory"] is None


def test_live_packet_failure_query_adds_failure_sources_to_retrieval():
    packet = build_packet(
        ROOT,
        "KILL 실패를 삭제하고 살아남은 것만 보존",
        include_failure_memory=True,
    )
    assert packet["historical_failure_memory"]
    assert any(
        row["failure_id"] == "RRG-021"
        for row in packet["historical_failure_memory"]
    )
    assert (
        "governance/CORRECTION_RETRACTION_CONTRIBUTION_POLICY_v0_1_KO.md"
        in packet["canonical_files_to_retrieve"]
    )


def test_edge_microkernel_covers_all_current_edge_cases():
    report = edge_case_microkernel_coverage(ROOT)
    assert report["status"] == "PASS"
    assert report["records"] == 61
    assert report["families"] == 33
    assert report["uncovered"] == []
    assert report["primitive_case_coverage"] == {
        "U1": 27,
        "U2": 16,
        "U3": 13,
        "U4": 16,
        "U5": 26,
    }


def test_deep_failure_memory_is_explicit_lazy_path():
    packet = build_packet(
        ROOT,
        "실패 데이터를 삭제하고 성공한 이론만 남기면 효율적이다",
        include_failure_memory=True,
    )
    assert packet["failure_memory_stats"]["mode"] == "DEEP"
    assert packet["failure_memory_stats"]["compiled_records"] > 0
    assert packet["resurfaced_failure_memory"] is not None
    assert any(
        row["failure_id"] == "RRG-021"
        for row in packet["historical_failure_memory"]
    )


def test_universal_assistant_microkernel_is_always_loaded():
    packet = build_packet(ROOT, "간단한 새 문제")
    ids = [row["id"] for row in packet["universal_assistant_microkernel"]]
    assert ids == [f"A{i}" for i in range(1, 11)]


def test_universal_kernel_contains_non_edge_operational_guards():
    packet = build_packet(ROOT, "도구로 파일을 저장하고 완료라고 말해도 되는가")
    rows = {row["id"]: row for row in packet["universal_assistant_microkernel"]}
    assert "질문" in rows["A1"]["name"]
    assert "증거상태" in rows["A7"]["name"]
    assert "실행" in rows["A7"]["rule"]
    assert "행동" in rows["A9"]["name"]
    assert "실패" in rows["A10"]["name"]


def test_edge_kernel_is_subset_not_whole_assistant_kernel():
    packet = build_packet(ROOT, "엣지케이스")
    assert len(packet["universal_assistant_microkernel"]) == 10
    assert len(packet["edge_intersection_microkernel"]) == 5


def test_assistant_edge_kernel_always_loaded():
    packet = build_packet(ROOT, "일반 작업")
    rows = packet["assistant_edge_kernel"]
    assert [row["id"] for row in rows] == [f"A{i}" for i in range(1, 11)]


def test_assistant_edge_kernel_is_broader_than_project_edge_kernel():
    packet = build_packet(ROOT, "일반 작업")
    assert len(packet["assistant_edge_kernel"]) == 10
    assert len(packet["edge_intersection_microkernel"]) == 5
    names = {row["name"] for row in packet["assistant_edge_kernel"]}
    assert "질문보존" in names
    assert "행동검증" in names
    assert "실패계보" in names


# Regression RRG-ROLE-2026-10-12 — role reversal must not repair only after complaint.
def _parity_record():
    return {
        "evidence_fingerprint": "sha256:identical-source-snapshot",
        "as_of": "2026-10-12T13:10:00+09:00",
        "assumptions_fingerprint": "same-forecast-assumptions",
        "stakeholder_costs": {
            "user": "신용계좌 담보부족·반대매매·시간손실 위험",
            "counterparty": "기업 이익전망·자본조달 위험",
        },
        "factual_claims": ["주가 관측은 확정, 매도 목표는 미확인"],
        "prediction": {"price": None, "date": None, "status": "UNVALIDATED"},
        "risk_classification": "HIGH",
        "decision": "예측으로 신용위험을 정당화하지 않음",
        "certainty": "LOW_ON_FORECAST",
    }


def test_role_reversal_same_evidence_same_result_passes():
    from engine.live_reasoning_packet import check_role_reversal_parity
    before = _parity_record()
    after = _parity_record()
    assert check_role_reversal_parity(before, after)["status"] == "PASS_PARITY_ONLY"


def test_role_reversal_changes_price_without_new_evidence_fails():
    from engine.live_reasoning_packet import check_role_reversal_parity
    before = _parity_record()
    before["prediction"] = {"price": 375000, "date": "2026-12-04"}
    after = _parity_record()
    after["prediction"] = {"price": 352000, "date": "2026-12-20"}
    result = check_role_reversal_parity(before, after)
    assert result["status"] == "FAIL_PERSPECTIVE_DRIFT"
    assert "prediction" in result["changed"]


def test_role_reversal_ignores_no_longer_shared_assumption_as_a_pass():
    from engine.live_reasoning_packet import check_role_reversal_parity
    before = _parity_record()
    after = _parity_record()
    after["assumptions_fingerprint"] = "different-market-regime"
    assert check_role_reversal_parity(before, after)["status"] == "HOLD_DIFFERENT_INPUTS"


def test_role_reversal_missing_costs_is_not_pass():
    from engine.live_reasoning_packet import check_role_reversal_parity
    before = _parity_record()
    before["stakeholder_costs"].pop("user")
    after = _parity_record()
    assert check_role_reversal_parity(before, after)["status"] == "HOLD_MISSING_USER_COST"


def test_role_reversal_missing_evidence_is_not_pass():
    from engine.live_reasoning_packet import check_role_reversal_parity
    before = _parity_record()
    before.pop("evidence_fingerprint")
    assert check_role_reversal_parity(before, _parity_record())["status"] == "HOLD_MISSING_RECORD"
