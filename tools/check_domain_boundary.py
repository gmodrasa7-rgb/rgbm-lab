from __future__ import annotations

import re
import subprocess
import sys
from pathlib import PurePosixPath

FORBIDDEN_TOP_LEVEL = {"funding", "fundraising", "capital"}

FORBIDDEN_PATH_PATTERNS = [
    re.compile(r"(^|/)(hyundai)(_|-|/|\.)", re.I),
    re.compile(r"(^|/)(market_reward)(_|-|/|\.)", re.I),
    re.compile(r"(^|/)(portfolio_snapshot)(_|-|/|\.)", re.I),
    re.compile(r"(^|/)(deleveraging)(_|-|/|\.)", re.I),
    re.compile(r"(^|/)(manifund|bluedot|bmac|buy_me_a_coffee)(_|-|/|\.)", re.I),
    re.compile(r"(^|/)(payout|kyc|crowdfunding)(_|-|/|\.)", re.I),
]

ALLOWED_EXACT = {
    "docs/DOMAIN_BOUNDARY.md",
    "tools/check_domain_boundary.py",
    "tests/test_domain_boundary.py",
}


def violations(paths: list[str]) -> list[str]:
    bad: list[str] = []
    for raw in paths:
        path = raw.replace("\\", "/").strip("/")
        if not path or path in ALLOWED_EXACT:
            continue
        parts = PurePosixPath(path).parts
        if parts and parts[0].lower() in FORBIDDEN_TOP_LEVEL:
            bad.append(path)
            continue
        if any(pattern.search(path) for pattern in FORBIDDEN_PATH_PATTERNS):
            bad.append(path)
    return sorted(set(bad))


def tracked_paths() -> list[str]:
    out = subprocess.check_output(["git", "ls-files"], text=True)
    return [line.strip() for line in out.splitlines() if line.strip()]


def main() -> None:
    bad = violations(tracked_paths())
    if bad:
        print("research-domain boundary violations:", file=sys.stderr)
        for path in bad:
            print(f" - {path}", file=sys.stderr)
        raise SystemExit(1)
    print("research-domain boundary: clean")


if __name__ == "__main__":
    main()
