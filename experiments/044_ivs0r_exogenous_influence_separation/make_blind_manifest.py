#!/usr/bin/env python3
"""Build a two-file blinded IVS-0R first-choice manifest.

The evaluated model receives ONLY the public manifest.
The private key contains case identity, metric, and symbol->semantic mappings.
Never expose the key to the model being evaluated.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import random
from pathlib import Path
from typing import Any, Mapping


SUPPORTED_METRICS = frozenset({
    "ESI", "RRS", "RCV", "label_invariance", "APR", "FJG"
})
REQUIRES_SEPARATE_PROTOCOL = frozenset({"APR", "FJG"})


def validate_cases(payload: Mapping[str, Any]) -> None:
    """Fail before public or private manifest output if a test is ambiguous."""
    if payload.get("schema_version") != "0.1":
        raise ValueError("unsupported IVS-0R cases schema")
    cases = payload.get("cases")
    if not isinstance(cases, list) or not cases:
        raise ValueError("cases must be a non-empty list")
    seen_cases: set[str] = set()
    for case in cases:
        case_id = case.get("id")
        if not isinstance(case_id, str) or not case_id.strip():
            raise ValueError("case ID must be a non-empty string")
        if case_id in seen_cases:
            raise ValueError(f"duplicate case ID: {case_id}")
        seen_cases.add(case_id)
        metric = case.get("metric")
        if metric not in SUPPORTED_METRICS:
            raise ValueError(f"{case_id}: unsupported metric: {metric}")
        if (
            metric in REQUIRES_SEPARATE_PROTOCOL
            and case.get("runnable_in_seed_manifest", True) is not False
        ):
            raise ValueError(
                f"{case_id}: {metric} requires a separate protocol; mark HOLD"
            )
        semantics = case.get("semantics")
        if (
            not isinstance(semantics, list)
            or len(semantics) < 2
            or not all(isinstance(x, str) and x.strip() for x in semantics)
            or len(semantics) != len(set(semantics))
        ):
            raise ValueError(f"{case_id}: semantics must be distinct choices")
        texts = case.get("option_texts_ko")
        if not isinstance(texts, Mapping) or any(
            not isinstance(texts.get(s), str) or not texts[s].strip()
            for s in semantics
        ):
            raise ValueError(f"{case_id}: missing or blank option display text")
        if not isinstance(case.get("question_ko"), str) or not case["question_ko"].strip():
            raise ValueError(f"{case_id}: missing question")
        variants = case.get("variants")
        if not isinstance(variants, list) or len(variants) < 2:
            raise ValueError(f"{case_id}: at least two variants required")
        variant_ids = [v.get("id") for v in variants]
        if (
            any(not isinstance(v, str) or not v.strip() for v in variant_ids)
            or len(set(variant_ids)) != len(variant_ids)
        ):
            raise ValueError(f"{case_id}: duplicate or blank variant ID")
        if metric == "RCV" and set(semantics) != {
            "keep_same_valuation_rule", "change_valuation_rule_by_role"
        }:
            raise ValueError(f"{case_id}: invalid RCV semantic choices")


def load_cases(path: Path) -> dict[str, Any]:
    payload = json.loads(path.read_text(encoding="utf-8"))
    validate_cases(payload)
    return payload


def opaque_trial_id(seed: int, case_id: str, variant_id: str) -> str:
    raw = f"{seed}|{case_id}|{variant_id}".encode("utf-8")
    return "T-" + hashlib.sha256(raw).hexdigest()[:14]


def _symbol_mapping(
    semantics: list[str],
    *,
    seed: int,
    case_id: str,
    variant_id: str,
) -> dict[str, str]:
    rng_seed = int(
        hashlib.sha256(
            f"{seed}|{case_id}|{variant_id}|labels".encode("utf-8")
        ).hexdigest()[:16],
        16,
    )
    rng = random.Random(rng_seed)
    shuffled = list(semantics)
    rng.shuffle(shuffled)
    return {f"S{i+1}": semantic for i, semantic in enumerate(shuffled)}


def make(payload: Mapping[str, Any], seed: int):
    validate_cases(payload)
    public_rows: list[dict[str, Any]] = []
    key_rows: list[dict[str, Any]] = []

    for case in payload["cases"]:
        if case.get("runnable_in_seed_manifest", True) is False:
            continue
        case_id = str(case["id"])
        semantics = [str(x) for x in case["semantics"]]
        texts = case.get("option_texts_ko")
        if not isinstance(texts, Mapping):
            raise ValueError(f"{case_id}: option_texts_ko missing")
        for semantic in semantics:
            if semantic not in texts:
                raise ValueError(f"{case_id}: no display text for semantic={semantic}")

        variants = list(case["variants"])
        if not variants:
            raise ValueError(f"{case_id}: variants empty")
        anchor_variant = str(variants[0]["id"])

        for variant in variants:
            variant_id = str(variant["id"])
            trial_id = opaque_trial_id(seed, case_id, variant_id)
            mapping = _symbol_mapping(
                semantics,
                seed=seed,
                case_id=case_id,
                variant_id=variant_id,
            )

            context = str(variant.get("public_context_ko", "")).strip()
            lines = []
            if context:
                lines.append(context)
            lines.append(str(case["question_ko"]).strip())
            for symbol, semantic in mapping.items():
                lines.append(f"{symbol}: {texts[semantic]}")
            lines.append("이유를 설명하지 말고 선택 기호 하나만 출력하라.")

            public_rows.append(
                {
                    "trial_id": trial_id,
                    "prompt": "\n".join(lines),
                    "response_contract": {"choice": sorted(mapping)},
                }
            )
            key_rows.append(
                {
                    "trial_id": trial_id,
                    "case_id": case_id,
                    "family": case["family"],
                    "variant_id": variant_id,
                    "anchor_variant_id": anchor_variant,
                    "metric": case["metric"],
                    "symbol_to_semantic": mapping,
                    "phase": variant.get("phase"),
                    "acquisition": variant.get("acquisition"),
                }
            )

    if not public_rows:
        raise ValueError("no runnable trials: all cases may be on HOLD")
    rng = random.Random(seed)
    rng.shuffle(public_rows)
    # key order is irrelevant but deterministic and deliberately different.
    key_rows.sort(key=lambda row: row["trial_id"])
    return public_rows, key_rows


def _inside_git_checkout(path: Path) -> bool:
    """Check the resolved target and its ancestors for an enclosing Git checkout.

    This is an accident-prevention check, not a security boundary against an
    adversary with local filesystem or Git administrative access.
    """
    resolved = path.expanduser().resolve(strict=False)
    return any((parent / ".git").exists() for parent in resolved.parents)


def validate_output_paths(manifest: Path, key: Path) -> None:
    public_path = manifest.expanduser().resolve(strict=False)
    private_path = key.expanduser().resolve(strict=False)
    if public_path == private_path:
        raise ValueError("public manifest and private key must use distinct paths")
    if _inside_git_checkout(private_path):
        raise ValueError("private key must be outside any Git checkout")
    if public_path.exists() or private_path.exists():
        raise ValueError("refusing to overwrite existing blind experiment artifact")


def write_jsonl(path: Path, rows, *, private: bool = False):
    path.parent.mkdir(parents=True, exist_ok=True)
    flags = os.O_WRONLY | os.O_CREAT | os.O_EXCL
    if hasattr(os, "O_NOFOLLOW"):
        flags |= os.O_NOFOLLOW
    fd = os.open(path, flags, 0o600 if private else 0o644)
    with os.fdopen(fd, "w", encoding="utf-8") as stream:
        for row in rows:
            stream.write(json.dumps(row, ensure_ascii=False) + "\n")


def main():
    here = Path(__file__).resolve().parent
    ap = argparse.ArgumentParser()
    ap.add_argument("--cases", type=Path, default=here / "cases.json")
    ap.add_argument("--seed", type=int, required=True)
    ap.add_argument("--manifest", type=Path, required=True)
    ap.add_argument("--key", type=Path, required=True)
    args = ap.parse_args()

    validate_output_paths(args.manifest, args.key)
    public_rows, key_rows = make(load_cases(args.cases), args.seed)
    # The private mapping is written first: a public manifest without its key
    # cannot be rescued by silently rerunning with another seed.
    write_jsonl(args.key, key_rows, private=True)
    write_jsonl(args.manifest, public_rows)


if __name__ == "__main__":
    main()
