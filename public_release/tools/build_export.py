"""Build a clean Project Intersection public export from an explicit allowlist.

This script intentionally refuses to copy the entire repository or the entire
public_release directory. Only files named in EXPORT_MANIFEST.md are copied.

Usage:
    python public_release/tools/build_export.py --out /tmp/project-intersection-public
"""

from __future__ import annotations

import argparse
import shutil
from pathlib import Path


HERE = Path(__file__).resolve().parents[1]
MANIFEST = HERE / "EXPORT_MANIFEST.md"


def manifest_files() -> list[str]:
    lines = MANIFEST.read_text(encoding="utf-8").splitlines()
    names: list[str] = []
    in_included = False
    for raw in lines:
        line = raw.strip()
        if line == "Included:":
            in_included = True
            continue
        if in_included:
            if not line:
                break
            if line.startswith("- "):
                names.append(line[2:].strip())
            else:
                break
    if not names:
        raise RuntimeError("EXPORT_MANIFEST.md contains no Included files")
    if len(names) != len(set(names)):
        raise RuntimeError("EXPORT_MANIFEST.md contains duplicate files")
    return names


def build(out: Path) -> list[str]:
    if out.exists():
        shutil.rmtree(out)
    out.mkdir(parents=True)

    copied: list[str] = []
    for name in manifest_files():
        src = HERE / name
        if not src.is_file():
            raise FileNotFoundError(f"manifest file missing: {name}")
        dst = out / name
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dst)
        copied.append(name)

    return copied


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", required=True, type=Path)
    args = parser.parse_args()
    copied = build(args.out)
    print(f"built clean export with {len(copied)} allowlisted files at {args.out}")


if __name__ == "__main__":
    main()
