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
import random
from pathlib import Path
from typing import Any, Mapping


def load_cases(path: Path) -> dict[str, Any]:
    payload = json.loads(path.read_text(encoding="utf-8"))
    if payload.get("schema_version") != "0.1":
        raise ValueError("unsupported IVS-0R cases schema")
    if not isinstance(payload.get("cases"), list) or not payload["cases"]:
        raise ValueError("cases must be a non-empty list")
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

    rng = random.Random(seed)
    rng.shuffle(public_rows)
    # key order is irrelevant but deterministic and deliberately different.
    key_rows.sort(key=lambda row: row["trial_id"])
    return public_rows, key_rows


def write_jsonl(path: Path, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as stream:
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

    public_rows, key_rows = make(load_cases(args.cases), args.seed)
    write_jsonl(args.manifest, public_rows)
    write_jsonl(args.key, key_rows)


if __name__ == "__main__":
    main()
