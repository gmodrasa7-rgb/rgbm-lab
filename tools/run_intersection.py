from __future__ import annotations

import argparse
from dataclasses import replace
from hashlib import sha256
import json
import os
import random
import re
from pathlib import Path
import shlex
import secrets
import stat
import sys
import uuid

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
        "baseline_contains_shared_canonical_context": True,
    }




def generate_objective_cases(seed: int, count: int = 3) -> list[dict]:
    """Generate fresh arithmetic tasks with answers never included in model inputs.

    These tasks are negative-transfer diagnostics, NOT a general intelligence or
    Project Intersection domain-performance benchmark.
    """
    if not isinstance(seed, int) or isinstance(seed, bool):
        raise ValueError("seed must be an integer")
    if not isinstance(count, int) or isinstance(count, bool) or not 1 <= count <= 12:
        raise ValueError("count must be an integer from 1 to 12")
    rng = random.Random(seed)
    cases = []
    for i in range(count):
        a, b, c = (rng.randint(17, 997) for _ in range(3))
        mod = rng.randint(11, 101)
        prompt = (
            f"독립 계산 과제 {i + 1}: a={a}, b={b}, c={c}, m={mod}. "
            "((a*b)+c) mod m을 계산하라. "
            "NodeResponse.conclusion에는 정수 하나만 기록하고, "
            "오류 가능성이나 반례는 별도 필드에 기재하라."
        )
        cases.append({
            "id": sha256(prompt.encode("utf-8")).hexdigest()[:16],
            "query": prompt,
            "gold": str((a * b + c) % mod),
        })
    return cases


def strict_integer_answer(value: object) -> str | None:
    """No partial-credit digit scraping or self-certified judge scores."""
    text = str(value).strip()
    if not re.fullmatch(r"-?(?:0|[1-9][0-9]*)", text, flags=re.ASCII):
        return None
    return str(int(text))


def benchmark_memory_effect(root, *, generator, critics, judge, log_dir,
                            seed: int, count: int = 3, nonce: str = "objective"):
    """Score held-away exact gold using deterministic arithmetic.

    This isolates objective answer correctness but does not establish research
    transfer, model-weight change, prompt parity, or independent replication.
    """
    cases = generate_objective_cases(seed, count)
    experiment_id = uuid.uuid4().hex
    arms = ("memory_off", "memory_on", "candidate_skill")
    rows = []
    totals = {arm: 0 for arm in arms}
    for case in cases:
        comparison = compare_memory_conditions(
            root, case["query"], generator=generator, critics=critics,
            judge=judge, log_dir=log_dir,
            nonce=nonce + ":" + experiment_id + ":" + case["id"]
        )
        answers = {}
        for arm in arms:
            got = strict_integer_answer(
                comparison["observations"][arm]["generator_conclusion"]
            )
            correct = got == case["gold"]
            totals[arm] += int(correct)
            answers[arm] = {
                "normalized_answer": got,
                "correct": correct,
                "final_gate": comparison["observations"][arm]["final_status"],
                "memory_mode": comparison["observations"][arm]["failure_memory_mode"],
                "reference_ids": comparison["observations"][arm]["failure_refs"],
                "event_log_path": comparison["observations"][arm]["event_log_path"],
            }
        rows.append({
            "task_id": case["id"],
            "query_sha256": sha256(case["query"].encode("utf-8")).hexdigest(),
            "gold": case["gold"],
            "results": answers,
            "execution_order": comparison["execution_order"],
        })
    report = {
        "schema": "intersection-objective-negative-transfer/v1",
        "scope": "randomized modular arithmetic only, not research insight",
        "seed": seed,
        "experiment_id": experiment_id,
        "tasks": count,
        "scores": {arm: {"correct": totals[arm], "of": count}
                   for arm in arms},
        "paired_cases": rows,
        "baseline_contains_shared_canonical_context": True,
        "judge_score_used": False,
        "gold_sent_to_nodes": False,
        "same_prompt_budget_verified": False,
        "model_weight_change_claimed": False,
        "general_skill_improvement_proven": False,
        "automatic_skill_promotion": False,
    }
    output_dir = Path(log_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    report_path = output_dir / f"objective_{seed}_{count}_{experiment_id}.json"
    payload = (json.dumps(report, sort_keys=True, ensure_ascii=False, indent=2) + "\n")
    # Atomic report write prevents half-written 'success' receipts.
    temp_path = output_dir / f".objective_{experiment_id}.{os.getpid()}.tmp"
    try:
        temp_path.write_text(payload, encoding="utf-8")
        os.replace(temp_path, report_path)
    finally:
        temp_path.unlink(missing_ok=True)
    return {
        "report_path": str(report_path),
        "report_sha256": sha256(payload.encode("utf-8")).hexdigest(),
        **report,
    }


def _command(value: str) -> tuple[str, ...]:
    parts = tuple(shlex.split(value))
    if not parts:
        raise argparse.ArgumentTypeError("command cannot be empty")
    return parts


def _local_episode_key(path: Path) -> bytes:
    """Create or read a private local key; never put the key in a node request."""
    path = path.expanduser()
    if path.is_symlink():
        raise ValueError("episode auth key cannot be a symlink")
    path.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    if os.name == "posix" and stat.S_IMODE(path.parent.stat().st_mode) & 0o077:
        raise ValueError("episode auth key directory must be owner-only")
    try:
        fd = os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
    except FileExistsError:
        pass
    else:
        with os.fdopen(fd, "wb") as out:
            out.write(secrets.token_bytes(32))
            out.flush()
            os.fsync(out.fileno())
    if path.is_symlink() or not path.is_file():
        raise ValueError("episode auth key must be a regular file")
    if os.name == "posix" and stat.S_IMODE(path.stat().st_mode) & 0o077:
        raise ValueError("episode auth key file must be owner-only")
    key = path.read_bytes()
    if len(key) < 32:
        raise ValueError("episode auth key must contain at least 32 bytes")
    return key


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Run Project Intersection's provider-neutral reasoning orchestrator."
    )
    parser.add_argument("query", nargs="?", default="",
                        help="research question; omitted when --objective-benchmark-seed is used")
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
    parser.add_argument("--nonce", default=None,
                        help="Set explicitly to group matched experiment arms; default is independent random run")
    parser.add_argument("--episode-key-file", default=str(Path.home() / ".ivs0r" / "episode-auth-key-v1"))
    parser.add_argument("--experience-mode", choices=("on", "off"), default="off")
    parser.add_argument("--objective-benchmark-seed", type=int, default=None,
                        help="opt-in objective arithmetic diagnostic with private gold")
    parser.add_argument("--objective-benchmark-count", type=int, default=3,
                        help="1-12 tasks; each task invokes three full multi-node evaluations (paid model calls may apply)")
    parser.add_argument("--compare-memory", action="store_true",
                        help="same-model memory OFF/ON/candidate-skill comparison; no auto-promotion")
    args = parser.parse_args()
    if args.objective_benchmark_seed is None and not args.query.strip():
        parser.error("query is required unless --objective-benchmark-seed is used")

    auth_path = Path(args.episode_key_file).expanduser().absolute()
    if auth_path.is_symlink():
        parser.error("episode authentication key path cannot be a symlink")
    real_auth_path = auth_path.resolve()
    root_path = Path(args.root).expanduser().resolve()
    log_path = (root_path / args.log_dir).resolve()
    # Only the repository's ignored run directory may hold local episodes.
    # A custom in-repo path would silently bypass .gitignore and risk leakage.
    ignored_log_root = (root_path / "runtime" / "runs").resolve()
    if (log_path == root_path or root_path in log_path.parents) and (
        log_path != ignored_log_root and ignored_log_root not in log_path.parents
    ):
        parser.error("in-repository log directory must be under runtime/runs/")
    if real_auth_path == root_path or root_path in real_auth_path.parents or real_auth_path == log_path or log_path in real_auth_path.parents:
        parser.error("episode authentication key must be stored outside the repository and log directory")
    auth_key = _local_episode_key(auth_path)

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
        memory_authentication_key=auth_key,
    )
    if args.objective_benchmark_seed is not None:
        report = benchmark_memory_effect(
            Path(args.root), generator=generator, critics=critics, judge=judge,
            log_dir=Path(args.root) / args.log_dir,
            seed=args.objective_benchmark_seed,
            count=args.objective_benchmark_count, nonce=args.nonce or "objective",
        )
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0
    if args.compare_memory:
        report = compare_memory_conditions(
            Path(args.root), args.query, generator=generator, critics=critics,
            judge=judge, log_dir=Path(args.root) / args.log_dir,
            nonce=args.nonce or "comparison",
        )
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0
    result = runtime.run(args.query, nonce=args.nonce, experience_mode=args.experience_mode)
    print(json.dumps(result.__dict__, indent=2, ensure_ascii=False))
    return 0 if result.final_status in {"KEEP", "MODIFY", "HOLD", "KILL"} else 2


if __name__ == "__main__":
    raise SystemExit(main())
