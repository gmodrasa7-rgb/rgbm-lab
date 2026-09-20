#!/usr/bin/env python3
from __future__ import annotations

import argparse
import re
from pathlib import Path

from transformers import AutoModelForSeq2SeqLM, AutoTokenizer

MODEL_NAME = "facebook/nllb-200-distilled-600M"
LANG_TOKEN = re.compile(r"_(KO|EN)(?=_|\.md$)", re.I)
FENCE_RE = re.compile(r"^\s*(```|~~~)")
TABLE_SEP_RE = re.compile(r"^\s*\|?\s*:?-{3,}:?\s*(\|\s*:?-{3,}:?\s*)+\|?\s*$")
INLINE_CODE_RE = re.compile(r"`[^`\n]+`")
URL_RE = re.compile(r"https?://[^\s)>]+")
PATH_RE = re.compile(r"(?<![A-Za-z0-9_])(?:[A-Za-z0-9_.-]+/)+[A-Za-z0-9_.-]+")
ACRONYM_RE = re.compile(r"\b[A-Z][A-Z0-9_-]{1,}\b")
MD_PREFIX_RE = re.compile(r"^(\s*(?:#{1,6}\s+|>\s+|[-*+]\s+|\d+[.)]\s+|(?:[-*+]\s+)?\[[ xX]\]\s+)?)(.*)$")

PROTECTED_LITERALS = [
    "Project Intersection", "RGBM", "OpenAI", "GitHub", "Google Drive",
    "KEEP", "MODIFY", "HOLD", "KILL", "TRUE_SUPPORTED",
    "FALSE_SUPPORTED", "UNRESOLVED", "OUTSIDE_MODEL_SUPPORT",
]

def protect(text: str):
    vals = []
    patterns = [INLINE_CODE_RE, URL_RE, PATH_RE, ACRONYM_RE]
    for literal in PROTECTED_LITERALS:
        text = text.replace(literal, f"ZXQ{len(vals)}QXZ")
        vals.append(literal)
    for rx in patterns:
        while True:
            m = rx.search(text)
            if not m:
                break
            token = f"ZXQ{len(vals)}QXZ"
            vals.append(m.group(0))
            text = text[:m.start()] + token + text[m.end():]
    return text, vals

def restore(text: str, vals):
    for i, value in enumerate(vals):
        text = text.replace(f"ZXQ{i}QXZ", value)
        text = text.replace(f"ZXQ {i} QXZ", value)
    return text

def chunks(text: str, limit: int = 700):
    if len(text) <= limit:
        return [text]
    parts = re.split(r"(?<=[.!?])\s+|(?<=;)\s+|(?<=:)\s+", text)
    out, buf = [], ""
    for part in parts:
        if not part:
            continue
        if len(buf) + len(part) + 1 <= limit:
            buf = (buf + " " + part).strip()
        else:
            if buf:
                out.append(buf)
            while len(part) > limit:
                cut = part.rfind(" ", 0, limit)
                if cut < limit // 3:
                    cut = limit
                out.append(part[:cut].strip())
                part = part[cut:].strip()
            buf = part
    if buf:
        out.append(buf)
    return out

class Translator:
    def __init__(self):
        import torch
        self.torch = torch
        self.tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME, src_lang="eng_Latn")
        self.model = AutoModelForSeq2SeqLM.from_pretrained(MODEL_NAME)
        self.model.eval()
        self.forced_bos = self.tokenizer.convert_tokens_to_ids("kor_Hang")

    def _translate_parts(self, protected_parts: list[str]) -> list[str]:
        out = []
        for i in range(0, len(protected_parts), 16):
            items = protected_parts[i:i + 16]
            batch = self.tokenizer(items, return_tensors="pt", padding=True, truncation=True, max_length=512)
            with self.torch.inference_mode():
                generated = self.model.generate(
                    **batch,
                    forced_bos_token_id=self.forced_bos,
                    max_new_tokens=512,
                    num_beams=2,
                )
            out.extend(self.tokenizer.batch_decode(generated, skip_special_tokens=True))
        return out

    def translate_plain(self, text: str) -> str:
        if not re.search(r"[A-Za-z]", text):
            return text
        protected, vals = protect(text)
        parts = chunks(protected)
        rendered = self._translate_parts(parts)
        return restore(" ".join(rendered), vals)

    def translate_table(self, line: str) -> str:
        if TABLE_SEP_RE.match(line):
            return line
        leading = "" if not line.startswith("|") else "|"
        trailing = "" if not line.rstrip().endswith("|") else "|"
        core = line.strip().strip("|")
        cells = core.split("|")
        translated = [self.translate_plain(c.strip()) for c in cells]
        return leading + " " + " | ".join(translated) + " " + trailing

    def translate_line(self, line: str) -> str:
        if not line.strip() or line.startswith("    ") or line.lstrip().startswith("<!--"):
            return line
        if "|" in line and line.strip().startswith("|"):
            return self.translate_table(line)
        m = MD_PREFIX_RE.match(line)
        prefix, body = m.group(1), m.group(2)
        return prefix + self.translate_plain(body)

def counterpart(path: Path, lang: str) -> Path:
    return path.with_name(path.stem + f"_{lang}.md")

def eligible(path: Path) -> bool:
    if path.suffix.lower() != ".md":
        return False
    if LANG_TOKEN.search(path.name):
        return False
    ko, en = counterpart(path, "KO"), counterpart(path, "EN")
    return en.exists() and not ko.exists()

def translate_file(src: Path, dst: Path, tr: Translator):
    raw = src.read_text(encoding="utf-8")
    out = []
    in_fence = False
    for line in raw.splitlines():
        if FENCE_RE.match(line):
            in_fence = not in_fence
            out.append(line)
        elif in_fence:
            out.append(line)
        else:
            out.append(tr.translate_line(line))
    header = (
        "<!-- Bilingual archive migration 2026-09-20. "
        "Korean Original 1 translated from the preserved unsuffixed English archival source; "
        "English Original 2 is the byte-identical _EN copy of that source. -->\n"
    )
    dst.write_text(header + "\n".join(out).rstrip() + "\n", encoding="utf-8")

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=".")
    ap.add_argument("--limit", type=int, default=0)
    args = ap.parse_args()
    root = Path(args.root)
    targets = [p for p in sorted(root.rglob("*.md")) if eligible(p)]
    if args.limit:
        targets = targets[:args.limit]
    print(f"translation targets: {len(targets)}")
    if not targets:
        return 0
    tr = Translator()
    for i, src in enumerate(targets, 1):
        dst = counterpart(src, "KO")
        print(f"[{i}/{len(targets)}] {src} -> {dst}", flush=True)
        translate_file(src, dst, tr)
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
