from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT / "dist" / "e007_public_bundle"

FILES = {
    "capital/PUBLIC_WORK_SAMPLE_CANDIDATE_2026-09-15.md": "README.md",
    "experiments/007_explicit_exit_consent_game/model.py": "model.py",
    "experiments/007_explicit_exit_consent_game/timing_variants.py": "timing_variants.py",
    "experiments/007_explicit_exit_consent_game/timing_probe.py": "timing_probe.py",
    "experiments/007_explicit_exit_consent_game/test_e007_model.py": "test_e007_model.py",
    "experiments/007_explicit_exit_consent_game/test_e007_timing_variants.py": "test_e007_timing_variants.py",
    "experiments/007_explicit_exit_consent_game/test_e007_timing_probe.py": "test_e007_timing_probe.py",
}

GENERATED = {
    "PROVENANCE.md",
    "RUN.md",
    "LICENSE_STATUS.md",
    "requirements.txt",
    "timing_summary.json",
}

# Conservative patterns for accidental credential / personal-contact leakage.
# A hit blocks bundle construction and must be reviewed manually.
FORBIDDEN_PATTERNS = {
    "private_key": re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----"),
    "openai_key": re.compile(r"\bsk-[A-Za-z0-9_-]{16,}\b"),
    "github_token": re.compile(r"\b(?:ghp|gho|ghu|ghs|ghr|github_pat)_[A-Za-z0-9_]{16,}\b"),
    "aws_access_key": re.compile(r"\bAKIA[0-9A-Z]{16}\b"),
    "gmail_address": re.compile(r"\b[A-Za-z0-9._%+-]+@gmail\.com\b", re.I),
    "korean_rrn": re.compile(r"\b\d{6}-[1-4]\d{6}\b"),
}

EXPECTED_SUMMARY = {
    "grid_version": "kf002-v2-target-symmetric",
    "total_cases": 72,
    "timing_sensitive_cases": 31,
    "classification_sensitive_cases": 17,
    "history_sensitive_cases": 31,
}


def build() -> None:
    if DIST.exists():
        shutil.rmtree(DIST)
    DIST.mkdir(parents=True)

    copied = []
    for src_rel, dst_rel in FILES.items():
        src = ROOT / src_rel
        if not src.exists():
            raise SystemExit(f"missing allowlisted source: {src_rel}")
        dst = DIST / dst_rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dst)
        copied.append((src_rel, dst_rel))

    source_commit = os.environ.get("GITHUB_SHA", "local-unpinned")
    provenance = [
        "# Provenance",
        "",
        "This directory is an automatically constructed reviewer-safe candidate bundle.",
        "It is not evidence of real-world safety or external validation.",
        "",
        f"Source commit: `{source_commit}`",
        "",
        "## Allowlisted source mapping",
        "",
    ]
    provenance.extend(f"- `{src}` -> `{dst}`" for src, dst in copied)
    provenance.extend(
        [
            "",
            "## Interpretation boundary",
            "",
            "The timing sweep measures sensitivity inside a synthetic finite-horizon model. Counts are not empirical probabilities.",
            "The generated summary is pinned to the publication-candidate headline; a changed count forces review instead of silently changing the claim.",
            "",
        ]
    )
    (DIST / "PROVENANCE.md").write_text("\n".join(provenance), encoding="utf-8")

    (DIST / "requirements.txt").write_text("pytest>=8,<10\n", encoding="utf-8")
    (DIST / "RUN.md").write_text(
        "# Reproduce\n\n"
        "```bash\n"
        "python -m pip install -r requirements.txt\n"
        "python -m pytest -q\n"
        "python timing_probe.py --summary-only --check\n"
        "```\n\n"
        "Expected isolated regression result: **24 passed**.\n"
        "Expected timing summary: 72 cases; 31 timing/history-sensitive; 17 classification-sensitive.\n"
        "These are synthetic-model sensitivity counts, not empirical probabilities.\n",
        encoding="utf-8",
    )
    (DIST / "LICENSE_STATUS.md").write_text(
        "# License status\n\n"
        "This is a review/publication candidate, not yet a licensed public release.\n"
        "No permission beyond ordinary private review is granted by this candidate bundle.\n"
        "Choose an explicit public license before external publication; the build system deliberately does not grant rights on the researcher's behalf.\n",
        encoding="utf-8",
    )

    raw_summary = subprocess.check_output(
        [sys.executable, "timing_probe.py", "--summary-only", "--check"],
        cwd=DIST,
        text=True,
    )
    summary = json.loads(raw_summary)
    for key, expected in EXPECTED_SUMMARY.items():
        if summary.get(key) != expected:
            raise SystemExit(
                f"publication headline changed: {key}={summary.get(key)!r}, expected {expected!r}; review work sample before publishing"
            )
    (DIST / "timing_summary.json").write_text(
        json.dumps(summary, indent=2) + "\n", encoding="utf-8"
    )


def scan() -> None:
    allowed_names = set(FILES.values()) | GENERATED
    actual = {p.name for p in DIST.iterdir() if p.is_file()}
    unexpected = sorted(actual - allowed_names)
    missing = sorted(allowed_names - actual)
    if unexpected or missing:
        raise SystemExit(f"bundle file-set mismatch; unexpected={unexpected}, missing={missing}")

    hits = []
    for path in sorted(DIST.glob("*")):
        if not path.is_file():
            continue
        text = path.read_text(encoding="utf-8")
        for label, pattern in FORBIDDEN_PATTERNS.items():
            if pattern.search(text):
                hits.append(f"{path.name}: {label}")
    if hits:
        raise SystemExit("forbidden-pattern hits: " + "; ".join(hits))


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true", help="build and run publication-boundary checks")
    args = parser.parse_args()
    build()
    if args.check:
        scan()
    print(f"built {DIST.relative_to(ROOT)} with {len(FILES) + len(GENERATED)} files")


if __name__ == "__main__":
    main()
