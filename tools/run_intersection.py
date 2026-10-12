from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
import secrets
import shlex
import stat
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
    parser.add_argument("--nonce", default=None,
                        help="Optional fixed nonce for explicitly paired ON/OFF experiments; omitted means unique execution group")
    parser.add_argument("--episode-key-file", default=str(Path.home() / ".ivs0r" / "episode-auth-key-v1"),
                        help="Private local authentication key outside repository; created on first use")
    parser.add_argument("--experience-mode", choices=("on", "off"), default="off",
                        help="Use prior episode hints or run a no-memory ablation")
    args = parser.parse_args()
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
    result = runtime.run(args.query, nonce=args.nonce, experience_mode=args.experience_mode)
    print(json.dumps(result.__dict__, indent=2, ensure_ascii=False))
    return 0 if result.final_status in {"KEEP", "MODIFY", "HOLD", "KILL"} else 2


if __name__ == "__main__":
    raise SystemExit(main())
