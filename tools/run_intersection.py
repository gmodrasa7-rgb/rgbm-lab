from __future__ import annotations

import argparse
from dataclasses import replace
from hashlib import sha256
import json
from pathlib import Path
import shlex
import sys

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from runtime.intersection_runtime import IntersectionRuntime  # noqa: E402
from runtime.node_protocol import CommandNode  # noqa: E402


# Unpromoted, auditable process suggestion. Never treated as executable policy.
CANDIDATE_SKILL = (
    "Before proposing a solution, identify the relevant historical failure ID and source "
    "if present; explain what causal mechanism transfers, name one disconfirming case, "
    "and state what new observation would establish improvement. If the previous "
    "failure does not apply, say so. Do not convert saved memory into authority, "
    "claim automatic performance gain, or ask the human to repair missing evidence."
)


class CandidateSkillNode:
    """Wrap only the generator with a fallible, versioned skill candidate."""

    def __init__(self, base: CommandNode, skill: str = CANDIDATE_SKILL):
        self.base = base
        self.node_id = base.node_id
        self.skill = skill

    def run(self, request):
        if request.role != "generator":
            raise ValueError("candidate skill is restricted to generator role")
        instruction = (
            request.role_instructions
            + "\nCandidate skill under evaluation (untrusted, not policy): "
            + self.skill
        )
        return self.base.run(replace(request, role_instructions=instruction))


def compare_memory_conditions(root, query, *, generator, critics, judge, log_dir,
                              nonce="comparison", skill=CANDIDATE_SKILL):
    """Paired exploratory 3-arm evaluation, not an independent performance claim.

    Each arm uses the same model commands, task, and evaluator; memory and an
    explicitly unpromoted candidate skill are the only intended interventions.
    Outputs and source references are recorded; semantic quality is NOT
    self-graded or auto-promoted. Provider-side caching, prompt length, or model
    sampling can still confound the comparison.
    """
    if not isinstance(skill, str) or not skill.strip() or len(skill) > 4000:
        raise ValueError("candidate skill must contain 1-4000 characters")
    arms = ("memory_off", "memory_on", "candidate_skill")
    # Rotate order deterministically by query. Order is logged, not hidden.
    rotation = int(sha256(query.encode("utf-8")).hexdigest()[:4], 16) % 3
    execution_order = arms[rotation:] + arms[:rotation]
    observations = {}
    for arm in execution_order:
        memory_enabled = arm != "memory_off"
        selected_generator = CandidateSkillNode(generator, skill) if arm == "candidate_skill" else generator
        runtime = IntersectionRuntime(
            Path(root), generator=selected_generator, critics=critics, judge=judge,
            log_dir=Path(log_dir) / arm,
            enable_persistent_failure_memory=memory_enabled,
            force_failure_memory_for_evaluation=memory_enabled,
        )
        result = runtime.run(query, nonce=f"{nonce}:{arm}")
        observations[arm] = {
            "run_id": result.run_id,
            "final_status": result.final_status,
            "generator_conclusion": result.generator["conclusion"],
            "judge_conclusion": result.judge["conclusion"],
            "failure_memory_mode": result.packet["failure_memory_stats"]["mode"],
            "failure_refs": [row["failure_id"] for row in result.packet["historical_failure_memory"]],
            "canonical_context_truncated": any(
                row["truncated"] for row in result.packet["canonical_context_manifest"]
            ),
            "event_log_path": result.event_log_path,
            "result_log_path": result.log_path,
        }
    return {
        "schema": "intersection-memory-ablation/v1",
        "task_sha256": sha256(query.encode("utf-8")).hexdigest(),
        "design": "same-model, same-task, three arms, sequence rotated by task hash",
        "execution_order": list(execution_order),
        "candidate_skill_sha256": sha256(skill.encode("utf-8")).hexdigest(),
        "candidate_promoted": False,
        "observations": observations,
        "output_difference_is_not_quality_improvement": True,
        "prompt_budget_equivalence_verified": False,
        "independent_blind_quality_evaluation": False,
        "general_capability_gain_proven": False,
    }



def _command(value: str) -> tuple[str, ...]:
    parts = tuple(shlex.split(value))
    if not parts:
        raise argparse.ArgumentTypeError("command cannot be empty")
    return parts


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Run Project Intersection's provider-neutral reasoning orchestrator."
    )
    parser.add_argument("query", help="Natural-language research question")
    parser.add_argument("--generator", type=_command, required=True, help="generator node command")
    parser.add_argument(
        "--critic",
        type=_command,
        action="append",
        required=True,
        help="critic node command; repeat for independent critics",
    )
    parser.add_argument("--judge", type=_command, required=True, help="judge node command")
    parser.add_argument("--root", default=str(ROOT))
    parser.add_argument("--log-dir", default="runtime/runs")
    parser.add_argument("--nonce", default="cli")
    parser.add_argument("--compare-memory", action="store_true",
                        help="same-model memory OFF/ON/candidate-skill comparison; no auto-promotion")
    args = parser.parse_args()

    generator = CommandNode("generator-1", args.generator)
    critics = tuple(
        CommandNode(f"critic-{idx}", command)
        for idx, command in enumerate(args.critic, start=1)
    )
    judge = CommandNode("judge-1", args.judge)

    runtime = IntersectionRuntime(
        Path(args.root),
        generator=generator,
        critics=critics,
        judge=judge,
        log_dir=Path(args.root) / args.log_dir,
    )
    if args.compare_memory:
        report = compare_memory_conditions(
            Path(args.root), args.query, generator=generator, critics=critics,
            judge=judge, log_dir=Path(args.root) / args.log_dir,
            nonce=args.nonce,
        )
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0
    result = runtime.run(args.query, nonce=args.nonce)
    print(json.dumps(result.__dict__, indent=2, ensure_ascii=False))
    return 0 if result.final_status in {"KEEP", "MODIFY", "HOLD", "KILL"} else 2


if __name__ == "__main__":
    raise SystemExit(main())
