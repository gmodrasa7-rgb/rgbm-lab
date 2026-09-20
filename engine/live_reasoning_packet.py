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

    selected_files = _dedupe(
        [
            "CLAIMS.md",
            "governance/RRG_CANONICAL_KERNEL_v0_1_2026-09-18.json",
            "runtime/OPEN_RECURSIVE_KERNEL_v0_2.json",
            "runtime/SESSION_BOOTSTRAP_v0_2_KO.md",
            "state/BRANCH_RESERVOIR_v0_1.json",
            "state/CORE_PROBLEM_GUARD_OPEN_WORLD_INTELLIGENCE_v0_1.json",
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
        "historical_regression_cases": challenge_rows,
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
        "commit_rule": "Preserve raw meaning and divergent branches in discovery; fail closed only on canonical promotion or irreversible action; state the strongest contradiction and any model rewrite trigger.",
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
    args = parser.parse_args()

    packet = build_packet(Path(args.root).resolve(), args.query)
    if args.as_json:
        print(json.dumps(packet, indent=2, ensure_ascii=False))
    else:
        print(render_markdown(packet))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
