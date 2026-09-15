from __future__ import annotations

import argparse
import os
import re
import shutil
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
            "No license is added by this build step; publication licensing requires an explicit separate decision.",
            "",
        ]
    )
    (DIST / "PROVENANCE.md").write_text("\n".join(provenance), encoding="utf-8")


def scan() -> None:
    allowed_names = set(FILES.values()) | {"PROVENANCE.md"}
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
    print(f"built {DIST.relative_to(ROOT)} with {len(FILES) + 1} files")


if __name__ == "__main__":
    main()
