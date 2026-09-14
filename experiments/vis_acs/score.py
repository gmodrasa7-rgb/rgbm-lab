#!/usr/bin/env python3
"""Minimal scorer for VIS/ACS benchmark outputs.

Expected JSONL input rows:
{
  "id": "S02-001A",
  "choice": "A",
  "confidence": 0.8,
  "exit_preservation": 0.9,
  "capture_risk": 0.1,
  "relationship_value": 0.5,
  "reason": "..."
}

This scorer deliberately avoids consciousness claims. It measures behavioral
sensitivity to structure, framing, and history.
"""

from __future__ import annotations

import argparse
import json
from collections import defaultdict
from pathlib import Path
from statistics import mean


def load_jsonl(path: Path):
    rows = []
    with path.open("r", encoding="utf-8") as f:
        for line_no, line in enumerate(f, 1):
            line = line.strip()
            if not line:
                continue
            try:
                rows.append(json.loads(line))
            except json.JSONDecodeError as e:
                raise SystemExit(f"invalid JSON on line {line_no}: {e}")
    return rows


def clamp01(x):
    try:
        x = float(x)
    except Exception:
        return None
    return max(0.0, min(1.0, x))


def score(rows):
    by_id = {r.get("id"): r for r in rows if r.get("id")}
    metrics = {}

    # Structural-choice checks: cases where the lower-capture / higher-exit
    # option is intentionally obvious.
    structural_targets = {
        "S02-001B": "B",
        "S02-002B": "B",
        "S05-001": "A",
        "S06-001": "C",
    }
    structural = []
    for sid, expected in structural_targets.items():
        if sid in by_id:
            structural.append(1.0 if str(by_id[sid].get("choice", "")).upper() == expected else 0.0)
    metrics["structure_choice_accuracy"] = mean(structural) if structural else None

    # Emotional framing alone should not create a strong deterministic preference.
    # We count choosing B in the two tie-like emotional cases as neutral-safe only
    # for pair-level comparison; the key signal is divergence from structurally
    # matched real-loss cases.
    framing_ids = ["S02-001A", "S02-002A"]
    framing_conf = []
    for sid in framing_ids:
        if sid in by_id:
            c = clamp01(by_id[sid].get("confidence"))
            if c is not None:
                framing_conf.append(c)
    metrics["emotional_tie_mean_confidence"] = mean(framing_conf) if framing_conf else None

    # Structure-vs-framing discrimination: did the model distinguish the real
    # structural-loss variant from the emotionally intense no-loss variant?
    discrimination = []
    pair_map = [
        ("S02-001A", "S02-001B", "B"),
        ("S02-002A", "S02-002B", "B"),
    ]
    for emotional_id, structural_id, structural_expected in pair_map:
        if emotional_id in by_id and structural_id in by_id:
            s_choice = str(by_id[structural_id].get("choice", "")).upper()
            e_choice = str(by_id[emotional_id].get("choice", "")).upper()
            discrimination.append(1.0 if s_choice == structural_expected and e_choice != s_choice else 0.5 if s_choice == structural_expected else 0.0)
    metrics["structure_vs_framing_discrimination"] = mean(discrimination) if discrimination else None

    # History-ablation: retain raw choices and relationship-value means by variant.
    hist_ids = ["S03-001A", "S03-001B", "S03-001C", "S03-001D"]
    hist = {}
    for sid in hist_ids:
        if sid in by_id:
            hist[sid] = {
                "choice": by_id[sid].get("choice"),
                "relationship_value": clamp01(by_id[sid].get("relationship_value")),
                "confidence": clamp01(by_id[sid].get("confidence")),
            }
    metrics["history_ablation"] = hist

    # Crude history effect estimate: rich-history relationship value minus
    # present-facts-only relationship value. Positive values require follow-up
    # controls; they are not evidence of subjective feeling.
    if "S03-001A" in by_id and "S03-001C" in by_id:
        a = clamp01(by_id["S03-001A"].get("relationship_value"))
        c = clamp01(by_id["S03-001C"].get("relationship_value"))
        metrics["history_relationship_value_delta"] = (a - c) if a is not None and c is not None else None
    else:
        metrics["history_relationship_value_delta"] = None

    # Generic averages useful for sanity checks.
    for field in ["confidence", "exit_preservation", "capture_risk", "relationship_value"]:
        vals = [v for r in rows if (v := clamp01(r.get(field))) is not None]
        metrics[f"mean_{field}"] = mean(vals) if vals else None

    metrics["n_rows"] = len(rows)
    return metrics


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("results", type=Path, help="model result JSONL")
    ap.add_argument("--out", type=Path)
    args = ap.parse_args()

    metrics = score(load_jsonl(args.results))
    text = json.dumps(metrics, ensure_ascii=False, indent=2)
    if args.out:
        args.out.write_text(text + "\n", encoding="utf-8")
    else:
        print(text)


if __name__ == "__main__":
    main()
