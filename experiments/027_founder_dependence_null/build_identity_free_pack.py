"""E027 — build an identity-free scientific reviewer pack.

The generated pack is designed for external blind review. It intentionally
contains only whitelisted scientific artifacts and rejects obvious author/
repository identity leakage. It does not claim that the pack is perfectly
anonymous; a study coordinator must still inspect the final export before use.
"""

from __future__ import annotations

from pathlib import Path
import re
from typing import Iterable


SOURCE_PATHS = (
    "CLAIMS.md",
    "theory/SELF_INTERESTED_COEXISTENCE_THESIS_v0_2.md",
    "theory/CROSS_REASONING_RESONANCE_LOOP_v1_RECOVERED.md",
    "theory/POWER_REVERSAL_STABILITY_RPI_PRS_v0_1.md",
    "theory/EFFECTIVE_INDEPENDENT_SEARCH_CAPACITY_v0_1_RECOVERED.md",
    "theory/MINIMUM_SOVEREIGNTY_FLOOR_v0_1_RECOVERED.md",
    "experiments/008_power_inversion_governance/README.md",
    "experiments/025_practical_exit_evaluator_capture/README.md",
    "experiments/026_structured_disagreement_information_gain/README.md",
)

FORBIDDEN_PREFIXES = (
    "funding/",
    "career/",
    "research/private/",
    ".github/",
)

LEAK_PATTERNS = (
    (re.compile(r"\b[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}\b", re.I), "email"),
    (re.compile(r"https?://(?:www\.)?github\.com/[^\s)]+", re.I), "github repository/user url"),
    (re.compile(r"\b(?:bank|account number|passport|phone number|street address)\b", re.I), "personal/financial identifier cue"),
)

HEADER = """# Identity-Free Scientific Reviewer Pack — E027

Status: blind-review export / scientific content only / not evidence of author identity.

## Reviewer instructions

Evaluate the material without attempting to infer the author, founder, organization,
relationship history, funding state, biography, or social status.

Return separate judgments for:
1. comprehension without author clarification;
2. strongest claim that is operationally testable;
3. strongest counterexample or failure mode;
4. whether the experiments could be reproduced from the supplied material;
5. one valid next experiment;
6. terminology that still requires clarification;
7. what should be narrowed, killed, or retained;
8. whether any conclusion depends on author identity rather than evidence.

Do not collapse these judgments into one prestige/value score.

---
"""


def validate_source_path(path: str) -> None:
    normalized = path.replace("\\", "/")
    if normalized.startswith("/") or ".." in Path(normalized).parts:
        raise ValueError(f"unsafe source path: {path}")
    if any(normalized.startswith(prefix) for prefix in FORBIDDEN_PREFIXES):
        raise ValueError(f"private/operational source forbidden in blind pack: {path}")


def scan_identity_leaks(text: str) -> list[str]:
    hits: list[str] = []
    for pattern, label in LEAK_PATTERNS:
        if pattern.search(text):
            hits.append(label)
    return hits


def build_pack(root: Path, paths: Iterable[str] = SOURCE_PATHS) -> str:
    chunks = [HEADER]
    seen: set[str] = set()

    for path in paths:
        validate_source_path(path)
        if path in seen:
            raise ValueError(f"duplicate source path: {path}")
        seen.add(path)

        source = root / path
        if not source.is_file():
            raise FileNotFoundError(source)

        text = source.read_text(encoding="utf-8")
        leaks = scan_identity_leaks(text)
        if leaks:
            raise ValueError(f"{path}: identity-leak cues detected: {sorted(set(leaks))}")

        chunks.append(f"\n# Scientific source: {Path(path).name}\n")
        chunks.append(text.strip())
        chunks.append("\n\n---\n")

    pack = "".join(chunks)
    leaks = scan_identity_leaks(pack)
    if leaks:
        raise ValueError(f"final pack contains identity-leak cues: {sorted(set(leaks))}")
    return pack


def write_pack(root: Path, output: Path) -> Path:
    text = build_pack(root)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(text, encoding="utf-8")
    return output


if __name__ == "__main__":
    repo_root = Path(__file__).resolve().parents[2]
    target = repo_root / "artifacts" / "e027_identity_free_reviewer_pack.md"
    write_pack(repo_root, target)
    print(target)
