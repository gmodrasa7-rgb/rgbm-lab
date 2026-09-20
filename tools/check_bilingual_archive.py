from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path, PurePosixPath

STATUS_PATH = Path("governance/BILINGUAL_MIGRATION_STATUS_2026-09-20.json")
LANG_TOKEN = re.compile(r"_(KO|EN)(?=_[^/]+$|\.md$)", re.I)

def tracked_markdown() -> list[str]:
    out = subprocess.check_output(["git", "ls-files", "*.md"], text=True)
    return sorted(line.strip().replace("\\", "/") for line in out.splitlines() if line.strip())

def counterpart(path: str) -> str | None:
    p = PurePosixPath(path)
    match = LANG_TOKEN.search(p.name)
    if match is None:
        return None
    current = match.group(1).upper()
    replacement = "_EN" if current == "KO" else "_KO"
    mate = p.name[:match.start()] + replacement + p.name[match.end():]
    return str(p.with_name(mate))

def standard_pair_for_base(path: str) -> tuple[str, str]:
    p = PurePosixPath(path)
    stem = p.name[:-3] if p.name.endswith(".md") else p.name
    return (
        str(p.with_name(stem + "_KO.md")),
        str(p.with_name(stem + "_EN.md")),
    )

def is_language_tagged(path: str) -> bool:
    return counterpart(path) is not None

def deceptive_original2_pointer(path: str) -> bool:
    match = LANG_TOKEN.search(PurePosixPath(path).name)
    if match is None or match.group(1).upper() != "EN":
        return False
    try:
        text = Path(path).read_text(encoding="utf-8")
    except OSError:
        return False
    head = "\n".join(text.splitlines()[:8])
    if "Legacy pointer" in head:
        return False
    claims_original = "English Original 2" in head
    pointer_language = bool(re.search(
        r"(?i)(complete English (?:source|original 2).*preserved|English Original 2 pointer|preserved verbatim at)"
        , text[:1200]
    ))
    return claims_original and pointer_language

def main() -> None:
    paths = tracked_markdown()
    pathset = set(paths)
    violations: list[str] = []

    for path in paths:
        mate = counterpart(path)
        if mate is not None and mate not in pathset:
            violations.append(f"missing bilingual counterpart: {path} -> {mate}")
        if deceptive_original2_pointer(path):
            violations.append(f"non-materialized English Original 2 pointer: {path}")

    unpaired_base: list[str] = []
    for path in paths:
        if is_language_tagged(path):
            continue
        ko, en = standard_pair_for_base(path)
        if ko in pathset and en in pathset:
            continue
        unpaired_base.append(path)

    if not STATUS_PATH.is_file():
        violations.append(f"missing migration status: {STATUS_PATH}")
        max_unpaired = -1
    else:
        data = json.loads(STATUS_PATH.read_text(encoding="utf-8"))
        max_unpaired = int(data["max_unpaired_markdown"])
        if data.get("completion_claim_allowed") is True and unpaired_base:
            violations.append("completion_claim_allowed=true while unpaired Markdown remains")
        if len(unpaired_base) > max_unpaired:
            violations.append(
                f"bilingual migration debt regressed: {len(unpaired_base)} > allowed {max_unpaired}"
            )

    print(f"bilingual tagged files: {sum(is_language_tagged(p) for p in paths)}")
    print(f"unpaired base Markdown debt: {len(unpaired_base)} (allowed max: {max_unpaired})")
    if unpaired_base:
        print("first unpaired paths:")
        for item in unpaired_base[:20]:
            print(f" - {item}")

    if violations:
        print("bilingual archive violations:", file=sys.stderr)
        for item in violations:
            print(f" - {item}", file=sys.stderr)
        raise SystemExit(1)

    print("bilingual archive invariants: clean")

if __name__ == "__main__":
    main()
