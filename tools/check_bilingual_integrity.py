#!/usr/bin/env python3
"""Repository-wide bilingual archive integrity check.

Checks structural pairing and representation-preserving invariants for the
Korean Original 1 / English Original 2 migration. This is intentionally a
translation-integrity gate, not an empirical research-validity gate.
"""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

LANG_SUFFIX = re.compile(r"_(KO|EN)\.md$")
LANG_INFIX = re.compile(r"_(KO|EN)_")
FENCE = re.compile(r"^\s*```")
HEADING = re.compile(r"^(#{1,6})\s+")
INLINE_CODE = re.compile(r"`([^`]+)`")
URL = re.compile(r"https?://[^\s)>\]}]+")
NUMBER = re.compile(r"(?<![A-Za-z_])[-+]?\d+(?:\.\d+)?(?:e[-+]?\d+)?%?", re.I)
PLACEHOLDER = re.compile(r"ZXQ\s*\d+\s*QX\s*Z", re.I)
HANGUL = re.compile(r"[가-힣]")
ASCII_ALPHA = re.compile(r"[A-Za-z]")

SKIP_DIRS = {".git", ".venv", "venv", "node_modules", "dist", "__pycache__"}


def rel(path: Path, root: Path) -> str:
    return str(path.relative_to(root)).replace("\\", "/")


def iter_markdown(root: Path):
    for path in sorted(root.rglob("*.md")):
        parts = set(path.relative_to(root).parts)
        if parts & SKIP_DIRS:
            continue
        yield path


def split_lang(path: Path):
    m = LANG_SUFFIX.search(path.name)
    if m:
        lang = m.group(1)
        base = path.with_name(path.name[: m.start()] + ".md")
        return lang, base, "suffix"

    m = LANG_INFIX.search(path.name)
    if m:
        lang = m.group(1)
        neutral = path.name[: m.start()] + "_LANG_" + path.name[m.end():]
        return lang, path.with_name(neutral), "infix"

    return None, None, None


def counterpart(path: Path, lang: str) -> Path:
    current, base, mode = split_lang(path)
    if current is None:
        return path.with_name(path.stem + f"_{lang}.md")
    if mode == "suffix":
        return base.with_name(base.stem + f"_{lang}.md")
    return base.with_name(base.name.replace("_LANG_", f"_{lang}_", 1))


def structure(text: str):
    heading_levels = []
    fence_count = 0
    for line in text.splitlines():
        if FENCE.match(line):
            fence_count += 1
        m = HEADING.match(line)
        if m:
            heading_levels.append(len(m.group(1)))
    return {
        "heading_levels": heading_levels,
        "fence_count": fence_count,
        "inline_code": sorted(set(INLINE_CODE.findall(text))),
        "urls": sorted(set(URL.findall(text))),
        "numbers": sorted(set(NUMBER.findall(text))),
    }


def language_signal(text: str):
    return {
        "hangul": len(HANGUL.findall(text)),
        "ascii_alpha": len(ASCII_ALPHA.findall(text)),
    }


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=".")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()
    root = Path(args.root).resolve()

    errors: list[dict] = []
    warnings: list[dict] = []
    checked_pairs: set[str] = set()
    unsuffixed = 0

    files = list(iter_markdown(root))
    for path in files:
        lang, base, mode = split_lang(path)
        if lang is None:
            unsuffixed += 1
            ko = counterpart(path, "KO")
            en = counterpart(path, "EN")
            if not ko.is_file() or not en.is_file():
                errors.append({
                    "type": "missing_pair",
                    "artifact": rel(path, root),
                    "missing_ko": not ko.is_file(),
                    "missing_en": not en.is_file(),
                })
            continue

        pair_key = rel(base, root)
        if pair_key in checked_pairs:
            continue
        checked_pairs.add(pair_key)

        if mode == "suffix":
            ko = base.with_name(base.stem + "_KO.md")
            en = base.with_name(base.stem + "_EN.md")
        else:
            ko = base.with_name(base.name.replace("_LANG_", "_KO_", 1))
            en = base.with_name(base.name.replace("_LANG_", "_EN_", 1))
        if not ko.is_file() or not en.is_file():
            errors.append({
                "type": "orphan_language_file",
                "base": pair_key,
                "missing_ko": not ko.is_file(),
                "missing_en": not en.is_file(),
            })
            continue

        ko_text = ko.read_text(encoding="utf-8", errors="strict")
        en_text = en.read_text(encoding="utf-8", errors="strict")
        ks = structure(ko_text)
        es = structure(en_text)

        if PLACEHOLDER.search(ko_text) or PLACEHOLDER.search(en_text):
            errors.append({"type": "translation_placeholder_leak", "base": pair_key})

        if ks["fence_count"] != es["fence_count"] or ks["fence_count"] % 2:
            errors.append({
                "type": "code_fence_mismatch",
                "base": pair_key,
                "ko": ks["fence_count"],
                "en": es["fence_count"],
            })

        migration_generated = False
        if mode == "suffix" and base.is_file():
            src = base.read_bytes()
            ko_head = ko_text[:512]
            migration_generated = (
                src == en.read_bytes()
                and "Bilingual archive migration 2026-09-20" in ko_head
            )

        # Strict representation preservation is mandatory for machine-migrated
        # historical pairs. Older hand-maintained bilingual canon may legitimately
        # differ in formatting; those differences are surfaced as warnings instead.
        mismatch_sink = errors if migration_generated else warnings

        if ks["heading_levels"] != es["heading_levels"]:
            mismatch_sink.append({
                "type": "heading_structure_mismatch",
                "base": pair_key,
                "ko": ks["heading_levels"],
                "en": es["heading_levels"],
                "migration_generated": migration_generated,
            })

        for field in ("inline_code", "urls", "numbers"):
            if ks[field] != es[field]:
                mismatch_sink.append({
                    "type": f"{field}_mismatch",
                    "base": pair_key,
                    "ko_only": sorted(set(ks[field]) - set(es[field]))[:30],
                    "en_only": sorted(set(es[field]) - set(ks[field]))[:30],
                    "migration_generated": migration_generated,
                })

        kl = language_signal(ko_text)
        el = language_signal(en_text)
        if el["ascii_alpha"] >= 300 and kl["hangul"] < 30:
            errors.append({
                "type": "ko_language_signal_too_low",
                "base": pair_key,
                "hangul_chars": kl["hangul"],
                "en_ascii_chars": el["ascii_alpha"],
            })
        if kl["hangul"] >= 100 and el["ascii_alpha"] < 100:
            warnings.append({
                "type": "en_language_signal_low",
                "base": pair_key,
                "ko_hangul_chars": kl["hangul"],
                "en_ascii_chars": el["ascii_alpha"],
            })

        # For historical unsuffixed sources preserved during migration, at least
        # one language artifact should preserve the exact source bytes.
        if mode == "suffix" and base.is_file():
            src = base.read_bytes()
            if src != ko.read_bytes() and src != en.read_bytes():
                warnings.append({
                    "type": "historical_source_not_byte_identical_to_pair",
                    "base": pair_key,
                })

    report = {
        "policy": "Korean Original 1 / English Original 2",
        "markdown_files_scanned": len(files),
        "unsuffixed_markdown": unsuffixed,
        "bilingual_pairs_checked": len(checked_pairs),
        "errors": errors,
        "warnings": warnings,
        "status": "PASS" if not errors else "FAIL",
    }

    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        print(
            f"bilingual integrity: {report['status']} | "
            f"files={report['markdown_files_scanned']} "
            f"pairs={report['bilingual_pairs_checked']} "
            f"errors={len(errors)} warnings={len(warnings)}"
        )
        for item in errors[:50]:
            print("ERROR", json.dumps(item, ensure_ascii=False))
        for item in warnings[:20]:
            print("WARN", json.dumps(item, ensure_ascii=False))

    return 0 if not errors else 1


if __name__ == "__main__":
    raise SystemExit(main())
