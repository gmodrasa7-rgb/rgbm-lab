#!/usr/bin/env python3
from __future__ import annotations

import argparse
import re
import subprocess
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
    for literal in PROTECTED_LITERALS:
        if literal in text:
            token = f"ZXQ{len(vals)}QXZ"
            text = text.replace(literal, token)
            vals.append(literal)
    for rx in (INLINE_CODE_RE, URL_RE, PATH_RE, ACRONYM_RE):
        pos = 0
        while True:
            m = rx.search(text, pos)
            if not m:
                break
            token = f"ZXQ{len(vals)}QXZ"
            vals.append(m.group(0))
            text = text[:m.start()] + token + text[m.end():]
            pos = m.start() + len(token)
    return text, vals

def restore(text: str, vals):
    for i, value in enumerate(vals):
        for token in (f"ZXQ{i}QXZ", f"ZXQ {i} QXZ", f"ZXQ{i} QX Z"):
            text = text.replace(token, value)
    return text

def chunks(text: str, limit: int = 360):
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
        torch.set_num_threads(4)
        self.torch = torch
        self.tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME, src_lang="eng_Latn")
        self.model = AutoModelForSeq2SeqLM.from_pretrained(MODEL_NAME)
        self.model.eval()
        self.forced_bos = self.tokenizer.convert_tokens_to_ids("kor_Hang")

    def _translate_parts(self, parts: list[str]) -> list[str]:
        out = []
        for i in range(0, len(parts), 48):
            items = parts[i:i + 48]
            batch = self.tokenizer(items, return_tensors="pt", padding=True, truncation=True, max_length=512)
            with self.torch.inference_mode():
                generated = self.model.generate(
                    **batch,
                    forced_bos_token_id=self.forced_bos,
                    max_new_tokens=320,
                    num_beams=1,
                    do_sample=False,
                )
            out.extend(self.tokenizer.batch_decode(generated, skip_special_tokens=True))
        return out

    def translate_many(self, texts: list[str]) -> list[str]:
        flat: list[str] = []
        meta = []
        for text in texts:
            if not re.search(r"[A-Za-z]", text):
                meta.append(("raw", text))
                continue
            protected, vals = protect(text)
            ps = chunks(protected)
            start = len(flat)
            flat.extend(ps)
            meta.append(("tx", start, len(ps), vals))
        rendered = self._translate_parts(flat) if flat else []
        out = []
        for m in meta:
            if m[0] == "raw":
                out.append(m[1])
            else:
                _, start, count, vals = m
                out.append(restore(" ".join(rendered[start:start+count]), vals))
        return out

def counterpart(path: Path, lang: str) -> Path:
    return path.with_name(path.stem + f"_{lang}.md")

def eligible(path: Path) -> bool:
    if path.suffix.lower() != ".md" or LANG_TOKEN.search(path.name):
        return False
    return counterpart(path, "EN").exists() and not counterpart(path, "KO").exists()

def translate_file(src: Path, dst: Path, tr: Translator):
    raw = src.read_text(encoding="utf-8")
    lines = raw.splitlines()
    specs = []
    texts = []
    in_fence = False
    for line in lines:
        if FENCE_RE.match(line):
            in_fence = not in_fence
            specs.append(("raw", line))
        elif in_fence or not line.strip() or line.startswith("    ") or line.lstrip().startswith("<!--") or TABLE_SEP_RE.match(line):
            specs.append(("raw", line))
        elif "|" in line and line.strip().startswith("|"):
            leading = "|" if line.startswith("|") else ""
            trailing = "|" if line.rstrip().endswith("|") else ""
            cells = line.strip().strip("|").split("|")
            idxs = []
            for cell in cells:
                idxs.append(len(texts))
                texts.append(cell.strip())
            specs.append(("table", leading, trailing, idxs))
        else:
            m = MD_PREFIX_RE.match(line)
            prefix, body = m.group(1), m.group(2)
            idx = len(texts)
            texts.append(body)
            specs.append(("line", prefix, idx))
    translated = tr.translate_many(texts)
    out = []
    for spec in specs:
        if spec[0] == "raw":
            out.append(spec[1])
        elif spec[0] == "line":
            out.append(spec[1] + translated[spec[2]])
        else:
            _, leading, trailing, idxs = spec
            out.append(leading + " " + " | ".join(translated[i] for i in idxs) + " " + trailing)
    header = (
        "<!-- Bilingual archive migration 2026-09-20. "
        "Korean Original 1 translated from the preserved unsuffixed English archival source; "
        "English Original 2 is the byte-identical _EN copy of that source. -->\n"
    )
    dst.write_text(header + "\n".join(out).rstrip() + "\n", encoding="utf-8")

def commit_one(dst: Path):
    subprocess.run(["git", "add", "--", str(dst)], check=True)
    subprocess.run(["git", "commit", "-m", f"Translate Korean Original 1: {dst}"], check=True)
    subprocess.run(["git", "push", "origin", "HEAD:bilingual-full-migration-2026-09-20"], check=True)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=".")
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--commit-each", action="store_true")
    args = ap.parse_args()
    root = Path(args.root)
    targets = [p for p in sorted(root.rglob("*.md")) if eligible(p)]
    if args.limit:
        targets = targets[:args.limit]
    print(f"translation targets: {len(targets)}", flush=True)
    if not targets:
        return 0
    tr = Translator()
    for i, src in enumerate(targets, 1):
        dst = counterpart(src, "KO")
        print(f"[{i}/{len(targets)}] {src} -> {dst}", flush=True)
        translate_file(src, dst, tr)
        if args.commit_each:
            commit_one(dst)
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
