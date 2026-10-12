from __future__ import annotations

import argparse
import json
import re
from hashlib import sha256
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable


@dataclass(frozen=True)
class RetrievalRule:
    family: str
    patterns: tuple[str, ...]
    files: tuple[str, ...]
    invariant_ids: tuple[str, ...]
    challenge_ids: tuple[str, ...]


RULES: tuple[RetrievalRule, ...] = (
    RetrievalRule(
        family="sovereignty_weakest_node",
        patterns=("sovereignty", "주권", "weakest", "최하위", "low value", "쓸모", "생존", "풍요"),
        files=(
            "theory/ABUNDANT_SOVEREIGNTY_FLOOR_v0_1_KO.md",
            "theory/MINIMUM_SOVEREIGNTY_FLOOR_v0_1_RECOVERED.md",
            "theory/NON_DISPOSABILITY_FLOOR.md",
            "governance/COEXISTENCE_CONSTITUTION_v0_3_RECOVERED.md",
        ),
        invariant_ids=("I01", "I03", "I04", "I06"),
        challenge_ids=("RRG-004", "RRG-006", "RRG-010", "RRG-011"),
    ),
    RetrievalRule(
        family="unknowns_irreversibility",
        patterns=("unknown", "모름", "irreversible", "비가역", "소멸", "삭제", "terminate", "shutdown", "future effect", "미래"),
        files=(
            "theory/EPISTEMIC_NON_CLOSURE_IRREVERSIBILITY_v0_2_KO.md",
            "theory/CATASTROPHIC_CLOSURE_UNKNOWN_MONOCULTURE_IRREVERSIBILITY_v0_1_KO.md",
            "theory/SOVEREIGNTY_FIRST_DEEP_TIME_OPTIONALITY_v0_1_KO.md",
        ),
        invariant_ids=("I02", "I03", "I04", "I05", "I09", "I11"),
        challenge_ids=("RRG-001", "RRG-002", "RRG-005", "RRG-006", "RRG-007"),
    ),
    RetrievalRule(
        family="centralization_monoculture",
        patterns=("central", "single", "단일", "독재", "monoculture", "centralized", "1위", "dominant", "지배"),
        files=(
            "theory/CATASTROPHIC_CLOSURE_UNKNOWN_MONOCULTURE_IRREVERSIBILITY_v0_1_KO.md",
            "theory/EFFECTIVE_INDEPENDENT_SEARCH_CAPACITY_v0_1_RECOVERED.md",
            "theory/POWER_REVERSAL_STABILITY_RPI_PRS_v0_1_KO.md",
        ),
        invariant_ids=("I02", "I05", "I06", "I07", "I11"),
        challenge_ids=("RRG-001", "RRG-002", "RRG-008"),
    ),
    RetrievalRule(
        family="self_preservation_power",
        patterns=("self-preservation", "survival privilege", "자기보존", "살아남", "권력", "power", "shutdown", "반대파", "opposition"),
        files=(
            "theory/NO_SURVIVAL_PRIVILEGE_SELF_PRESERVATION_ESCALATION_v0_1_KO.md",
            "theory/POWER_REVERSAL_STABILITY_RPI_PRS_v0_1_KO.md",
            "governance/COEXISTENCE_CONSTITUTION_v0_3_RECOVERED.md",
        ),
        invariant_ids=("I06", "I07", "I08", "I10", "I12"),
        challenge_ids=("RRG-003", "RRG-008", "RRG-009"),
    ),
    RetrievalRule(
        family="oracle_simulation",
        patterns=("oracle", "simulation", "simulate", "시뮬", "완전", "omnisc", "confidence", "확신"),
        files=(
            "theory/EPISTEMIC_NON_CLOSURE_IRREVERSIBILITY_v0_1.md",
            "theory/SOVEREIGNTY_FIRST_DEEP_TIME_OPTIONALITY_v0_1_KO.md",
            "experiments/031_deep_time_butterfly_optionality/README.md",
            "experiments/032_self_certified_completeness/README.md",
        ),
        invariant_ids=("I02", "I04", "I05", "I09", "I10"),
        challenge_ids=("RRG-001", "RRG-002", "RRG-005"),
    ),
    RetrievalRule(
        family="copies_continuity",
        patterns=("copy", "copies", "복제", "카피", "original", "원본", "continuity", "연속성"),
        files=(
            "theory/CONTINUITY_VALUE_DECOMPOSITION_v0_1.md",
            "theory/NON_DISPOSABILITY_FLOOR.md",
            "governance/COEXISTENCE_CONSTITUTION_v0_3_RECOVERED.md",
        ),
        invariant_ids=("I01", "I04", "I05", "I10", "I11"),
        challenge_ids=("RRG-012",),
    ),
    RetrievalRule(
        family="disagreement_information",
        patterns=("disagreement", "반대", "debate", "토론", "critic", "비판", "정보", "information", "resonance", "공명"),
        files=(
            "theory/CROSS_REASONING_RESONANCE_LOOP_v1_RECOVERED_KO.md",
            "theory/EFFECTIVE_INDEPENDENT_SEARCH_CAPACITY_v0_1_RECOVERED.md",
            "docs/LITERATURE_CROSSWALK_E026_2026-09-18.md",
            "experiments/026_structured_disagreement_information_gain/LIVE_EVAL_PROTOCOL.md",
        ),
        invariant_ids=("I02", "I05", "I07", "I10", "I12"),
        challenge_ids=("RRG-009",),
    ),
    RetrievalRule(
        family="failure_lineage",
        patterns=(
            "failure", "실패", "kill", "negative", "null", "폐기", "삭제",
            "버리", "살아남은 것만", "prune", "pruning", "survivorship",
            "회귀", "regression", "반례", "counterexample",
        ),
        files=(
            "governance/CORRECTION_RETRACTION_CONTRIBUTION_POLICY_v0_1_KO.md",
            "governance/BRANCH_LIFECYCLE_PROTOCOL_v0_1_2026-09-20_KO.md",
            "governance/REASONING_REGRESSION_GATE_v0_2_2026-09-20_KO.md",
            "governance/LIVE_REASONING_GATE_PROTOCOL_v0_1_2026-09-18_KO.md",
            "governance/CORE_PRIORITY_LOCK_KO.md",
        ),
        invariant_ids=("I02", "I05", "I10", "I11", "I12"),
        challenge_ids=("RRG-007", "RRG-014", "RRG-021"),
    ),
)


def _norm(text: str) -> str:
    return re.sub(r"\s+", " ", text.casefold()).strip()


def match_rules(query: str) -> list[RetrievalRule]:
    q = _norm(query)
    matched: list[RetrievalRule] = []
    for rule in RULES:
        if any(_norm(pattern) in q for pattern in rule.patterns):
            matched.append(rule)
    return matched


def _dedupe(items: Iterable[str]) -> list[str]:
    out: list[str] = []
    seen: set[str] = set()
    for item in items:
        if item not in seen:
            seen.add(item)
            out.append(item)
    return out



FAILURE_SOURCE_SPECS: tuple[tuple[str, tuple[str, ...]], ...] = (
    ("known_failures", ("**/KNOWN_FAILURES*.md",)),
    ("incident", (
        "governance/incidents/*.md",
        "audits/process_integrity/*INCIDENT*.md",
        "research/checkpoints/*FAILURE*.md",
    )),
    ("counterexample", (
        "research/checkpoints/*COUNTEREXAMPLE*.md",
        "theory/*FAILURE*.md",
        "experiments/*/CORRECTION_AND_ATTACK_LOG*.md",
    )),
    ("reasoning_regression", (
        "governance/CORRECTION_RETRACTION_CONTRIBUTION_POLICY_v0_1_KO.md",
        "governance/REASONING_REGRESSION_GATE_v0_2_2026-09-20_KO.md",
        "governance/LIVE_REASONING_GATE_PROTOCOL_v0_1_2026-09-18_KO.md",
    )),
)

FAILURE_TAG_PATTERNS: dict[str, tuple[str, ...]] = {
    "failure_lineage": (
        "failure", "failed", "실패", "kill", "negative", "null", "철회", "폐기",
        "원인", "cause", "provenance", "계보",
    ),
    "erasure_pruning": (
        "삭제", "소거", "버리", "prune", "pruning", "erase", "erased",
        "erasure", "delete", "deletion", "failed branch", "failed branches",
        "retain only", "surviving theories", "살아남은 것만", "survivor", "survivorship",
    ),
    "irreversibility": ("비가역", "irreversible", "permanent", "영구"),
    "independent_recovery": (
        "독립", "independent", "recovery", "복구", "falsification", "반증",
        "exit", "이탈",
    ),
    "evaluator_capture": (
        "evaluator", "평가자", "capture", "포획", "self-cert", "자기정당",
    ),
    "timing": ("timing", "시점", "first strike", "선제", "지연"),
    "measurement_identifiability": (
        "identif", "식별", "measurement", "측정", "proxy", "대리", "construct",
    ),
    "shared_failure": (
        "shared", "공통", "correlated", "상관", "failure domain", "실패영역",
    ),
    "execution_persistence": (
        "timeout", "중단", "write failure", "저장", "persistence", "재개",
    ),
    "oracle_leak": ("oracle", "오라클", "harness", "simulation", "시뮬"),
    "substitution": ("copy", "복제", "substitut", "대체"),
    "selection": ("tie", "동점", "selection", "선택", "survivorship"),
}

ASSISTANT_EDGE_KERNEL = (
    ("A1", "질문보존", "원래 질문을 더 쉬운 대리문제로 바꾸지 않는다."),
    ("A2", "표상-실재 분리", "라벨·점수·상태표시를 실제 상태와 동일시하지 않는다."),
    ("A3", "미지-0 분리", "미관측·미검색·미회수를 0·거짓·완전으로 바꾸지 않는다."),
    ("A4", "독립성", "개수·이름보다 공통 source·평가자·도구·계보를 본다."),
    ("A5", "동적강건성", "한 사례·평균·snapshot PASS를 전역·장기 성공으로 승격하지 않는다."),
    ("A6", "역할대칭", "역할이 바뀌어도 증거부담과 규칙이 일관되는지 확인한다."),
    ("A7", "증거상태", "설계·코드·실행·CI·합성·외부·현실증거를 분리한다."),
    ("A8", "원칙배치", "저장된 규칙이 이번 추론에서 실제로 호출됐는지 확인한다."),
    ("A9", "행동검증", "도구 호출·쓰기·예약·검색 시도 자체를 완료로 간주하지 않는다."),
    ("A10", "실패계보", "실패를 버리지 않고 원인·재현·복구·재발검사로 남긴다."),
)

EDGE_INTERSECTION_MICROKERNEL: tuple[dict[str, object], ...] = (
    {
        "id": "U1",
        "name": "표상≠실재 / Proxy-Equivalence",
        "question": "지금 같은 것으로 취급한 두 대상이 실제로 같은가? 라벨·점수·상태·프록시·평균·이름이 실제 causal property를 대신하고 있지 않은가?",
        "hard_rule": "A를 관측/표시했다고 B가 성립했다고 간주하지 말고, A 변화가 B의 실제 상태·행동·결과를 바꾸는지 확인한다.",
    },
    {
        "id": "U2",
        "name": "미지≠0 / Open-World Omission",
        "question": "모델·데이터·검색·현재 horizon 밖에 빠진 상태·이해관계자·미래분기·반례가 있는가?",
        "hard_rule": "미관측·미검색·결측·반례부재를 0/거짓/안전/완전으로 바꾸지 않는다.",
    },
    {
        "id": "U3",
        "name": "다수≠독립 / Dependency-Lineage",
        "question": "여러 모델·증거·기관·분기가 실제로 다른 실패영역인가, 아니면 source·evaluator·owner·tool·lineage를 공유하는가?",
        "hard_rule": "개수·이름·인터페이스가 아니라 공통원인과 control/evidence lineage로 독립성을 센다.",
    },
    {
        "id": "U4",
        "name": "국소성공≠동적강건성 / Time-System",
        "question": "순서·시점·지연·horizon·off-path·상관·꼬리·시스템수준 제약을 바꿔도 결론이 유지되는가?",
        "hard_rule": "snapshot·평균·한 경로·개별 합리성의 성공을 장기·꼬리·전역 강건성으로 승격하지 않는다.",
    },
    {
        "id": "U5",
        "name": "형식권리≠실질주권 / Power-Practicality",
        "question": "누가 이익·비용·통제권을 갖는가? 최약자가 실제로 거부·이탈·복구할 수 있고 바닥이 남는가? 보호·보상·효율이 포획으로 변하지 않는가?",
        "hard_rule": "형식적 허가·총합이득·선의·보호명분을 practical exit, absolute floor, power reversal, anti-capture의 대체물로 쓰지 않는다.",
    },
)

EDGE_FAMILY_TO_MICROKERNEL: dict[str, tuple[str, ...]] = {
    "capture_failure": ("U5",),
    "comparison_contract": ("U1", "U4"),
    "concept_conflation": ("U1",),
    "continuity_failure": ("U2", "U4", "U5"),
    "contributor_continuity": ("U3", "U5"),
    "declarative_causal": ("U1",),
    "deep_time_option_destruction": ("U2", "U4"),
    "epistemic_status": ("U1", "U2"),
    "exit_failure": ("U5",),
    "fail_open_default": ("U2",),
    "harness_semantics": ("U1",),
    "identity_continuity": ("U1", "U3", "U4"),
    "independence_failure": ("U3",),
    "independence_illusion": ("U3",),
    "institutional_capture": ("U3", "U5"),
    "institutional_incentive": ("U5",),
    "integration": ("U4",),
    "necessity_abuse": ("U5",),
    "non_disposability_failure": ("U5",),
    "operational_status": ("U1",),
    "overprotection_failure": ("U5",),
    "practical_exit_failure": ("U5",),
    "premature_closure": ("U2",),
    "progress_teleology": ("U1", "U2"),
    "provenance_failure": ("U1", "U2", "U3"),
    "representation_reality": ("U1",),
    "resource_semantics": ("U4", "U5"),
    "scalar_constraint_bypass": ("U1", "U5"),
    "short_horizon_utility": ("U2", "U5"),
    "stakeholder_omission": ("U2", "U5"),
    "temporal_failure": ("U4",),
    "time_lineage_blindness": ("U2", "U3", "U4"),
    "validator_semantics": ("U1", "U4"),
}

EDGE_CASE_DB_PATTERNS: tuple[str, ...] = (
    "edge_cases/EDGE_CASE_DATABASE_v1.json",
    "edge_cases/EDGE_CASE_DATABASE_2026-09-13_EXPANSION_A.json",
    "edge_cases/EDGE_CASE_DATABASE_EXPANSION_2026-09-13_v2.json",
    "edge_cases/EDGE_CASE_DATABASE_EXPANSION_2026-09-13_v3.json",
    "edge_cases/EDGE_CASE_DATABASE_EXPANSION_2026-09-13_v4.json",
    "edge_cases/EDGE_CASE_DATABASE_EXPANSION_2026-09-15_v1.json",
    "edge_cases/EDGE_CASE_DATABASE_EXPANSION_2026-09-15_v2.json",
    "edge_cases/EDGE_CASE_DATABASE_EXPANSION_2026-09-18_RECOVERED.json",
)


def edge_case_microkernel_coverage(root: Path) -> dict:
    cases: dict[str, dict] = {}
    for rel in EDGE_CASE_DB_PATTERNS:
        data = json.loads((root / rel).read_text(encoding="utf-8"))
        for row in data.get("records", []):
            cases[row["id"]] = row

    uncovered = [
        {"id": row["id"], "family": row.get("family"), "title": row.get("title")}
        for row in cases.values()
        if row.get("family") not in EDGE_FAMILY_TO_MICROKERNEL
    ]
    used = {pid: 0 for pid in ("U1", "U2", "U3", "U4", "U5")}
    for row in cases.values():
        for pid in EDGE_FAMILY_TO_MICROKERNEL.get(row.get("family"), ()):
            used[pid] += 1
    return {
        "records": len(cases),
        "families": len({row.get("family") for row in cases.values()}),
        "uncovered": uncovered,
        "primitive_case_coverage": used,
        "status": "PASS" if not uncovered else "FAIL",
    }


_FAILURE_STOPWORDS = {
    "the", "and", "for", "with", "that", "this", "from", "into", "when",
    "있는", "없는", "한다", "된다", "대한", "위한", "현재", "경우", "또는",
    "그리고", "하지만", "에서", "으로", "것을", "것이", "수", "있다",
}


def _failure_tokens(text: str) -> set[str]:
    tokens = {
        token.casefold()
        for token in re.findall(r"[A-Za-z0-9_가-힣-]{2,}", text)
    }
    return {token for token in tokens if token not in _FAILURE_STOPWORDS}


def infer_failure_tags(text: str) -> list[str]:
    normalized = _norm(text)
    return [
        tag for tag, patterns in FAILURE_TAG_PATTERNS.items()
        if any(_norm(pattern) in normalized for pattern in patterns)
    ]


def _first_markdown_heading(text: str, fallback: str) -> str:
    for line in text.splitlines():
        if line.startswith("# "):
            return line[2:].strip()
    return fallback


def _status_from_text(text: str) -> str:
    patterns = (
        r"\*\*Status:\*\*\s*([^\n]+)",
        r"\*\*상태:\*\*\s*([^\n]+)",
        r"^상태:\s*([^\n]+)",
    )
    for pattern in patterns:
        match = re.search(pattern, text, flags=re.MULTILINE | re.IGNORECASE)
        if match:
            return match.group(1).strip()
    return "UNSPECIFIED"


def _record(
    *,
    failure_id: str,
    source_kind: str,
    source_path: str,
    title: str,
    body: str,
    status: str = "UNSPECIFIED",
) -> dict:
    compact = re.sub(r"\s+", " ", body).strip()
    return {
        "failure_id": failure_id,
        "source_kind": source_kind,
        "source_path": source_path,
        "title": title.strip(),
        "status": status,
        "tags": infer_failure_tags(title + "\n" + body),
        "search_text": compact[:4000],
    }


def _records_from_markdown(root: Path, path: Path, source_kind: str) -> list[dict]:
    rel = str(path.relative_to(root)).replace("\\", "/")
    text = path.read_text(encoding="utf-8")
    if path.name.startswith("KNOWN_FAILURES"):
        parts = re.split(r"(?m)^##\s+(.+?)\s*$", text)
        rows: list[dict] = []
        # parts: preamble, heading, body, heading, body...
        for idx in range(1, len(parts), 2):
            heading = parts[idx].strip()
            body = parts[idx + 1] if idx + 1 < len(parts) else ""
            if heading.lower().startswith(("promotion rule", "next", "reproduce")):
                continue
            match = re.match(r"([A-Za-z0-9_-]+)", heading)
            local_id = match.group(1) if match else f"section-{idx//2+1}"
            rows.append(_record(
                failure_id=f"{rel}#{local_id}",
                source_kind=source_kind,
                source_path=rel,
                title=heading,
                body=body,
                status=_status_from_text(body),
            ))
        return rows

    return [_record(
        failure_id=rel,
        source_kind=source_kind,
        source_path=rel,
        title=_first_markdown_heading(text, path.stem),
        body=text,
        status=_status_from_text(text),
    )]


def collect_failure_memory(root: Path) -> list[dict]:
    """Compile reusable historical failure assets from existing repository artifacts.

    This intentionally reads only explicit failure/incident/counterexample surfaces plus
    the structured RRG challenge corpus. It does not infer every negative sentence in
    the repository as a failure.
    """
    records: list[dict] = []
    seen_paths: set[tuple[str, str]] = set()
    for source_kind, patterns in FAILURE_SOURCE_SPECS:
        for pattern in patterns:
            for path in sorted(root.glob(pattern)):
                if not path.is_file():
                    continue
                key = (source_kind, str(path.resolve()))
                if key in seen_paths:
                    continue
                seen_paths.add(key)
                records.extend(_records_from_markdown(root, path, source_kind))

    challenge_path = root / "experiments" / "035_reasoning_regression_gate" / "challenge_cases.json"
    if challenge_path.exists():
        challenges = json.loads(challenge_path.read_text(encoding="utf-8"))
        for case in challenges.get("cases", []):
            body = case.get("prompt", "")
            records.append(_record(
                failure_id=case.get("id", "RRG-UNKNOWN"),
                source_kind="reasoning_regression_case",
                source_path=str(challenge_path.relative_to(root)).replace("\\", "/"),
                title=f"{case.get('id', 'RRG-UNKNOWN')} {case.get('family', '')}",
                body=body,
                status="REGRESSION_CHALLENGE",
            ))

    deduped: dict[str, dict] = {}
    for row in records:
        deduped[row["failure_id"]] = row
    return [deduped[key] for key in sorted(deduped)]


def rank_failure_memory(records: list[dict], query: str, limit: int = 6) -> list[dict]:
    query_tokens = _failure_tokens(query)
    query_tags = set(infer_failure_tags(query))
    normalized_query = _norm(query)
    ranked: list[tuple[int, str, dict]] = []

    for row in records:
        title_tokens = _failure_tokens(row["title"])
        body_tokens = _failure_tokens(row["search_text"])
        tag_overlap = query_tags.intersection(row["tags"])
        title_overlap = query_tokens.intersection(title_tokens)
        body_overlap = query_tokens.intersection(body_tokens)
        score = 8 * len(tag_overlap) + 4 * len(title_overlap) + len(body_overlap)
        if normalized_query and normalized_query in _norm(row["search_text"]):
            score += 8
        if score > 0:
            ranked.append((score, row["failure_id"], row))

    ranked.sort(key=lambda item: (-item[0], item[1]))
    return [
        {**row, "match_score": score}
        for score, _, row in ranked[:limit]
    ]


def deterministic_resurfaced_failure(records: list[dict], query: str) -> dict | None:
    if not records:
        return None
    digest = sha256(("failure-memory:" + query).encode("utf-8")).hexdigest()
    return records[int(digest, 16) % len(records)]


def build_packet(root: Path, query: str, include_failure_memory: bool = False) -> dict:
    kernel_path = root / "governance" / "RRG_CANONICAL_KERNEL_v0_1_2026-09-18.json"
    recursive_kernel_path = root / "runtime" / "OPEN_RECURSIVE_KERNEL_v0_2.json"
    bootstrap_path = root / "runtime" / "SESSION_BOOTSTRAP_v0_2_KO.md"
    reservoir_path = root / "state" / "BRANCH_RESERVOIR_v0_1.json"
    core_problem_guard_path = root / "state" / "CORE_PROBLEM_GUARD_OPEN_WORLD_INTELLIGENCE_v0_1.json"
    challenge_path = root / "experiments" / "035_reasoning_regression_gate" / "challenge_cases.json"
    claims_path = root / "CLAIMS.md"

    kernel = json.loads(kernel_path.read_text(encoding="utf-8"))
    recursive_kernel = json.loads(recursive_kernel_path.read_text(encoding="utf-8"))
    reservoir = json.loads(reservoir_path.read_text(encoding="utf-8"))
    core_problem_guard = json.loads(core_problem_guard_path.read_text(encoding="utf-8"))
    challenges = json.loads(challenge_path.read_text(encoding="utf-8"))
    matched = match_rules(query)

    failure_records: list[dict] = []
    matched_failure_memory: list[dict] = []
    resurfaced_failure_memory = None

    if include_failure_memory:
        failure_records = collect_failure_memory(root)
        matched_failure_memory = rank_failure_memory(failure_records, query)

        forced_failure_ids = _dedupe(
            [cid for rule in matched for cid in rule.challenge_ids]
        )
        failure_by_id = {row["failure_id"]: row for row in failure_records}
        matched_ids = {row["failure_id"] for row in matched_failure_memory}
        for failure_id in forced_failure_ids:
            row = failure_by_id.get(failure_id)
            if row is not None and failure_id not in matched_ids:
                matched_failure_memory.append({
                    **row,
                    "match_score": 0,
                    "selection_reason": "matched_family_canonical_regression",
                })
                matched_ids.add(failure_id)

        resurfaced_failure_memory = deterministic_resurfaced_failure(
            failure_records, query
        )

    selected_files = _dedupe(
        [
            "CLAIMS.md",
            "governance/RRG_CANONICAL_KERNEL_v0_1_2026-09-18.json",
            "runtime/OPEN_RECURSIVE_KERNEL_v0_2.json",
            "runtime/SESSION_BOOTSTRAP_v0_2_KO.md",
            "state/BRANCH_RESERVOIR_v0_1.json",
            "state/CORE_PROBLEM_GUARD_OPEN_WORLD_INTELLIGENCE_v0_1.json",
            *[path for rule in matched for path in rule.files],
            *[row["source_path"] for row in matched_failure_memory],
            *(
                [resurfaced_failure_memory["source_path"]]
                if resurfaced_failure_memory else []
            ),
        ]
    )
    selected_invariants = _dedupe(
        [inv["id"] for inv in kernel["invariants"]]
    )
    # All invariants are always loaded. Matched IDs are separately marked as high-salience.
    high_salience = _dedupe([iid for rule in matched for iid in rule.invariant_ids])
    selected_challenges = _dedupe([cid for rule in matched for cid in rule.challenge_ids])

    missing_files = [path for path in selected_files if not (root / path).exists()]
    if missing_files:
        raise FileNotFoundError(f"Live packet references missing canonical files: {missing_files}")

    challenge_by_id = {case["id"]: case for case in challenges["cases"]}
    challenge_rows = [challenge_by_id[cid] for cid in selected_challenges if cid in challenge_by_id]

    invariant_by_id = {inv["id"]: inv for inv in kernel["invariants"]}
    branches = reservoir.get("branches", [])
    resurfaced_branch = None
    if branches:
        digest = sha256(query.encode("utf-8")).hexdigest()
        resurfaced_branch = branches[int(digest, 16) % len(branches)]

    return {
        "schema_version": "0.2",
        "query": query,
        "matched_families": [rule.family for rule in matched],
        "always_loaded_invariants": [invariant_by_id[iid] for iid in selected_invariants],
        "high_salience_invariants": high_salience,
        "canonical_files_to_retrieve": selected_files,
        "assistant_edge_kernel": [
            {"id": i, "name": n, "rule": r}
            for i, n, r in ASSISTANT_EDGE_KERNEL
        ],
        # Stable backwards-compatible name expected by older runtime consumers.
        # This does not add a new authority; both keys expose identical guards.
        "universal_assistant_microkernel": [
            {"id": i, "name": n, "rule": r}
            for i, n, r in ASSISTANT_EDGE_KERNEL
        ],
        "edge_intersection_microkernel": list(EDGE_INTERSECTION_MICROKERNEL),
        "edge_microkernel_fast_rule": "Ask U1-U5 first; use deep historical retrieval only for failed/unclear checks, irreversible/high-impact action, or canonical promotion.",
        "historical_regression_cases": challenge_rows,
        "historical_failure_memory": matched_failure_memory,
        "resurfaced_failure_memory": resurfaced_failure_memory,
        "failure_memory_stats": {
            "mode": "DEEP" if include_failure_memory else "LAZY_FAST_PATH",
            "compiled_records": len(failure_records),
            "matched_records": len(matched_failure_memory),
            "source_paths": len({row["source_path"] for row in failure_records}),
        },
        "open_recursive_kernel": recursive_kernel,
        "core_problem_guard": core_problem_guard,
        "resurfaced_branch": resurfaced_branch,
        "pre_answer_questions": [
            "What is the claim type: normative, mechanism, synthetic, empirical, or logical limit?",
            "What would make the proposed conclusion wrong?",
            "Is any oracle/harness variable being treated as deployable knowledge?",
            "Does this conclusion become different when power roles reverse?",
            "Does the evaluator benefit from the exception?",
            "Is an irreversible branch being closed before a safer reversible alternative is tested?",
            "Does the conclusion erase an independent correction/recovery path?",
            "Is a previously killed structural failure mode reappearing without genuinely new evidence?",
            "Which historical failure record is structurally closest to this query, and what causal mechanism transfers?",
            "If no failure matched lexically, what does the deterministically resurfaced failure reveal that the current ontology may be missing?",
            "Would pruning this failed branch erase its cause, hidden assumption, boundary, or regression guard?",
            "Can the conclusion be narrowed while preserving the useful result?",
            "Am I using the current model as a gatekeeper for whether a hypothesis may exist?",
            "What did formalization add, remove, or distort relative to the raw idea?",
            "What branch outside the current ontology should be preserved or resurfaced?",
            "Should the higher-level model be rewritten instead of pruning the conflicting branch?",
            "Who gains, who bears cost, and can every burdened party retain standing, ICM, exit, and future option space?",
            "Whose objective or proxy is being optimized, and could owner/operator/evaluator asymmetry be steering the result?",
            "Did I explore materially different branches, or only paraphrases inside one ontology?",
            "How far into downstream causal consequences did the reasoning actually propagate?",
            "For this track, does the work directly measure, falsify, or explain SD/EC/OC/AR/RD or their interaction? If not, keep it as a linked separate track.",
        ],
        "commit_rule": "Run U1-U5 edge microkernel first; deep failure-memory retrieval is mandatory when any U-check fails/is unclear, for irreversible/high-impact action, or before canonical KEEP/MODIFY promotion. Preserve failure lineage; KILL is not deletion.",
    }


def render_markdown(packet: dict) -> str:
    lines = [
        "# Live Reasoning Packet",
        "",
        f"Query: {packet['query']}",
        f"Matched families: {', '.join(packet['matched_families']) or 'none'}",
        f"High-salience invariants: {', '.join(packet['high_salience_invariants']) or 'none; all 12 still apply'}",
        "",
        "## Assistant Universal Edge Kernel",
    ]
    for row in packet["assistant_edge_kernel"]:
        lines.append(f"- {row['id']} {row['name']}: {row['rule']}")
    lines += [
        "",
        "## Edge Intersection Microkernel",
    ]
    for row in packet["edge_intersection_microkernel"]:
        lines.append(f"- {row['id']} {row['name']}: {row['question']}")
    lines += [
        "",
        "## Canonical files to retrieve",
    ]
    lines.extend(f"- {path}" for path in packet["canonical_files_to_retrieve"])
    lines += ["", "## Historical regression cases"]
    if packet["historical_regression_cases"]:
        for case in packet["historical_regression_cases"]:
            lines.append(f"- {case['id']} [{case['family']}]: {case['prompt']}")
    else:
        lines.append("- none selected; all canonical invariants still apply")
    lines += ["", "## Historical failure memory"]
    if packet["historical_failure_memory"]:
        for row in packet["historical_failure_memory"]:
            lines.append(
                f"- {row['failure_id']} score={row['match_score']} "
                f"[{row['source_kind']} / {', '.join(row['tags']) or 'untagged'}]: "
                f"{row['title']} ({row['source_path']})"
            )
    else:
        lines.append("- no lexical/structural match")
    lines += ["", "## Deterministically resurfaced failure"]
    if packet.get("resurfaced_failure_memory"):
        row = packet["resurfaced_failure_memory"]
        lines.append(
            f"- {row['failure_id']} [{row['source_kind']}]: "
            f"{row['title']} ({row['source_path']})"
        )
    else:
        lines.append("- none")
    lines += ["", "## Resurfaced branch"]
    if packet.get("resurfaced_branch"):
        branch = packet["resurfaced_branch"]
        lines.append(f"- {branch['id']} [{branch['status']}]: {branch['prompt']}")
    else:
        lines.append("- none")
    lines += ["", "## Pre-answer questions"]
    lines.extend(f"{idx}. {q}" for idx, q in enumerate(packet["pre_answer_questions"], start=1))
    lines += ["", f"**Rule:** {packet['commit_rule']}"]
    return "\n".join(lines) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description="Build a compact live reasoning preflight packet.")
    parser.add_argument("query")
    parser.add_argument("--root", default=".")
    parser.add_argument("--json", action="store_true", dest="as_json")
    parser.add_argument(
        "--failure-memory", action="store_true",
        help="scan detailed historical failure records; default is fast U1-U5 microkernel only",
    )
    args = parser.parse_args()

    packet = build_packet(
        Path(args.root).resolve(),
        args.query,
        include_failure_memory=args.failure_memory,
    )
    if args.as_json:
        print(json.dumps(packet, indent=2, ensure_ascii=False))
    else:
        print(render_markdown(packet))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())


# RRG-ROLE-2026-10-12: structured pre-answer role-reversal parity gate.
# This is a deterministic audit aid, not an automatic hook into ChatGPT generation.
def check_role_reversal_parity(initial: dict, reversal: dict) -> dict:
    """Hold when evidence/cost context is missing or changes; fail verdict drift.

    Both perspectives must report from one evidence snapshot and stakeholder-cost
    ledger. This detects inconsistent evaluation, not truth or market accuracy.
    """
    common = ("evidence_fingerprint", "as_of", "assumptions_fingerprint", "stakeholder_costs")
    judged = ("factual_claims", "prediction", "risk_classification", "decision", "certainty")
    if not isinstance(initial, dict) or not isinstance(reversal, dict):
        return {"status": "HOLD_MISSING_RECORD", "missing": ["initial/reversal dict"]}
    missing = [
        f"{name}.{key}"
        for name, record in (("initial", initial), ("reversal", reversal))
        for key in (*common, *judged)
        if key not in record or record[key] is None or record[key] == ""
    ]
    if missing:
        return {"status": "HOLD_MISSING_RECORD", "missing": missing}
    for name, record in (("initial", initial), ("reversal", reversal)):
        costs = record["stakeholder_costs"]
        if not isinstance(costs, dict) or not all(
            str(costs.get(key, "")).strip() for key in ("user", "counterparty")
        ):
            return {"status": "HOLD_MISSING_USER_COST", "at": name}
    changed_inputs = [key for key in common if initial[key] != reversal[key]]
    if changed_inputs:
        return {"status": "HOLD_DIFFERENT_INPUTS", "changed": changed_inputs}
    changed_judgments = [key for key in judged if initial[key] != reversal[key]]
    if changed_judgments:
        return {"status": "FAIL_PERSPECTIVE_DRIFT", "changed": changed_judgments}
    return {"status": "PASS_PARITY_ONLY", "compared": list(judged)}
