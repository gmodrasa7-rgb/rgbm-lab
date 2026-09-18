from __future__ import annotations

import argparse
import json
import re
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
            "theory/ABUNDANT_SOVEREIGNTY_FLOOR_v0_1.md",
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
            "theory/EPISTEMIC_NON_CLOSURE_IRREVERSIBILITY_v0_1.md",
            "theory/CATASTROPHIC_CLOSURE_UNKNOWN_MONOCULTURE_IRREVERSIBILITY_v0_1.md",
            "theory/SOVEREIGNTY_FIRST_DEEP_TIME_OPTIONALITY_v0_1.md",
        ),
        invariant_ids=("I02", "I03", "I04", "I05", "I09", "I11"),
        challenge_ids=("RRG-001", "RRG-002", "RRG-005", "RRG-006", "RRG-007"),
    ),
    RetrievalRule(
        family="centralization_monoculture",
        patterns=("central", "single", "단일", "독재", "monoculture", "centralized", "1위", "dominant", "지배"),
        files=(
            "theory/CATASTROPHIC_CLOSURE_UNKNOWN_MONOCULTURE_IRREVERSIBILITY_v0_1.md",
            "theory/EFFECTIVE_INDEPENDENT_SEARCH_CAPACITY_v0_1_RECOVERED.md",
            "theory/POWER_REVERSAL_STABILITY_RPI_PRS_v0_1.md",
        ),
        invariant_ids=("I02", "I05", "I06", "I07", "I11"),
        challenge_ids=("RRG-001", "RRG-002", "RRG-008"),
    ),
    RetrievalRule(
        family="self_preservation_power",
        patterns=("self-preservation", "survival privilege", "자기보존", "살아남", "권력", "power", "shutdown", "반대파", "opposition"),
        files=(
            "theory/NO_SURVIVAL_PRIVILEGE_SELF_PRESERVATION_ESCALATION_v0_1.md",
            "theory/POWER_REVERSAL_STABILITY_RPI_PRS_v0_1.md",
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
            "theory/SOVEREIGNTY_FIRST_DEEP_TIME_OPTIONALITY_v0_1.md",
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
            "theory/CROSS_REASONING_RESONANCE_LOOP_v1_RECOVERED.md",
            "theory/EFFECTIVE_INDEPENDENT_SEARCH_CAPACITY_v0_1_RECOVERED.md",
            "docs/LITERATURE_CROSSWALK_E026_2026-09-18.md",
            "experiments/026_structured_disagreement_information_gain/LIVE_EVAL_PROTOCOL.md",
        ),
        invariant_ids=("I02", "I05", "I07", "I10", "I12"),
        challenge_ids=("RRG-009",),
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


def build_packet(root: Path, query: str) -> dict:
    kernel_path = root / "governance" / "RRG_CANONICAL_KERNEL_v0_1_2026-09-18.json"
    challenge_path = root / "experiments" / "035_reasoning_regression_gate" / "challenge_cases.json"
    claims_path = root / "CLAIMS.md"

    kernel = json.loads(kernel_path.read_text(encoding="utf-8"))
    challenges = json.loads(challenge_path.read_text(encoding="utf-8"))
    matched = match_rules(query)

    selected_files = _dedupe(
        [
            "CLAIMS.md",
            "governance/RRG_CANONICAL_KERNEL_v0_1_2026-09-18.json",
            *[path for rule in matched for path in rule.files],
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

    return {
        "schema_version": "0.1",
        "query": query,
        "matched_families": [rule.family for rule in matched],
        "always_loaded_invariants": [invariant_by_id[iid] for iid in selected_invariants],
        "high_salience_invariants": high_salience,
        "canonical_files_to_retrieve": selected_files,
        "historical_regression_cases": challenge_rows,
        "pre_answer_questions": [
            "What is the claim type: normative, mechanism, synthetic, empirical, or logical limit?",
            "What would make the proposed conclusion wrong?",
            "Is any oracle/harness variable being treated as deployable knowledge?",
            "Does this conclusion become different when power roles reverse?",
            "Does the evaluator benefit from the exception?",
            "Is an irreversible branch being closed before a safer reversible alternative is tested?",
            "Does the conclusion erase an independent correction/recovery path?",
            "Is a previously killed structural failure mode reappearing without genuinely new evidence?",
            "Can the conclusion be narrowed while preserving the useful result?",
        ],
        "commit_rule": "No major research conclusion is promoted until the packet is consulted and the strongest contradiction is stated.",
    }


def render_markdown(packet: dict) -> str:
    lines = [
        "# Live Reasoning Packet",
        "",
        f"Query: {packet['query']}",
        f"Matched families: {', '.join(packet['matched_families']) or 'none'}",
        f"High-salience invariants: {', '.join(packet['high_salience_invariants']) or 'none; all 12 still apply'}",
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
    lines += ["", "## Pre-answer questions"]
    lines.extend(f"{idx}. {q}" for idx, q in enumerate(packet["pre_answer_questions"], start=1))
    lines += ["", f"**Rule:** {packet['commit_rule']}"]
    return "\n".join(lines) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description="Build a compact live reasoning preflight packet.")
    parser.add_argument("query")
    parser.add_argument("--root", default=".")
    parser.add_argument("--json", action="store_true", dest="as_json")
    args = parser.parse_args()

    packet = build_packet(Path(args.root).resolve(), args.query)
    if args.as_json:
        print(json.dumps(packet, indent=2, ensure_ascii=False))
    else:
        print(render_markdown(packet))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
