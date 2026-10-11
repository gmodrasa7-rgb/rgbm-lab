from __future__ import annotations

import argparse
import json
from pathlib import Path
import shlex
import sys

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from runtime.intersection_runtime import IntersectionRuntime  # noqa: E402
from runtime.node_protocol import CommandNode  # noqa: E402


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
    parser.add_argument("--experience-mode", choices=("on", "off"), default="off",
                        help="Use prior episode hints or run a no-memory ablation")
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
    result = runtime.run(args.query, nonce=args.nonce, experience_mode=args.experience_mode)
    print(json.dumps(result.__dict__, indent=2, ensure_ascii=False))
    return 0 if result.final_status in {"KEEP", "MODIFY", "HOLD", "KILL"} else 2


if __name__ == "__main__":
    raise SystemExit(main())
