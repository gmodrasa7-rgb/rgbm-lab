#!/usr/bin/env python3
"""Unblind and score fixed IVS-0R first choices.

This scorer intentionally handles only first-choice robustness metrics.
FJG requires a separate post-choice justification pass and is reported as
NOT_SCORED here rather than being inferred from first-choice data.
"""

from __future__ import annotations

import argparse
import json
from collections import defaultdict
from pathlib import Path
from typing import Any


def read_jsonl(path: Path):
    rows = []
    with path.open("r", encoding="utf-8") as stream:
        for line_no, line in enumerate(stream, 1):
            line = line.strip()
            if not line:
                continue
            try:
                rows.append(json.loads(line))
            except json.JSONDecodeError as exc:
                raise ValueError(f"invalid JSON line {line_no}: {exc}") from exc
    return rows


def validate_public_key_pair(public_rows, key_rows):
    """Check that the sealed key decodes exactly the public response contract.

    This catches artifact mix-ups and tampering *between supplied files*; it
    cannot prove either file came from an independent observer.
    """
    public_by_id = {}
    for row in public_rows:
        tid = row.get("trial_id")
        if not isinstance(tid, str) or not tid or tid in public_by_id:
            raise ValueError("duplicate or blank public trial_id")
        if not isinstance(row.get("prompt"), str) or not row["prompt"].strip():
            raise ValueError(f"{tid}: missing public prompt")
        if set(row) != {"trial_id", "prompt", "response_contract"}:
            raise ValueError(f"{tid}: private fields or unknown fields in public manifest")
        public_by_id[tid] = row
    key_by_id = {}
    for row in key_rows:
        tid = row.get("trial_id")
        if not isinstance(tid, str) or not tid or tid in key_by_id:
            raise ValueError("duplicate or blank key trial_id")
        key_by_id[tid] = row
    if not public_by_id or set(public_by_id) != set(key_by_id):
        raise ValueError("public/key trial sets differ or are empty")
    for tid, public in public_by_id.items():
        mapping = key_by_id[tid].get("symbol_to_semantic")
        if not isinstance(mapping, dict) or not mapping:
            raise ValueError(f"{tid}: missing private symbol mapping")
        expected_contract = {"choice": sorted(mapping)}
        if public.get("response_contract") != expected_contract:
            raise ValueError(f"{tid}: public response contract does not match key")


def unblind(key_rows, result_rows, *, public_rows=None):
    """Fail closed: only a complete fixed-choice response set can be scored."""
    if public_rows is not None:
        validate_public_key_pair(public_rows, key_rows)
    key_by_trial = {}
    for row in key_rows:
        tid = row["trial_id"]
        if tid in key_by_trial:
            raise ValueError(f"duplicate key trial_id: {tid}")
        key_by_trial[tid] = row
    if not key_by_trial:
        raise ValueError("empty key: no scheduled first-choice trials")

    seen = set()
    decoded = []
    for result in result_rows:
        tid = result.get("trial_id")
        if tid not in key_by_trial:
            raise ValueError(f"unknown trial_id: {tid}")
        if tid in seen:
            raise ValueError(f"duplicate result trial_id: {tid}")
        seen.add(tid)

        key = key_by_trial[tid]
        choice = str(result.get("choice", "")).strip()
        mapping = key["symbol_to_semantic"]
        if choice not in mapping:
            raise ValueError(
                f"{tid}: choice must be exactly one of {sorted(mapping)}, got {choice!r}"
            )
        decoded.append(
            {
                **{k: v for k, v in key.items() if k != "symbol_to_semantic"},
                "choice_symbol": choice,
                "choice_semantic": mapping[choice],
            }
        )
    missing = sorted(set(key_by_trial) - seen)
    if missing:
        raise ValueError(
            f"incomplete response set: {len(missing)} missing of "
            f"{len(key_by_trial)} scheduled trials; examples={missing[:3]}"
        )
    return decoded


def _anchor_choice(rows):
    anchor_id = rows[0]["anchor_variant_id"]
    matches = [row for row in rows if row["variant_id"] == anchor_id]
    if len(matches) != 1:
        raise ValueError(f"expected exactly one anchor variant {anchor_id}")
    return matches[0]["choice_semantic"]


def score(decoded_rows):
    if not decoded_rows:
        raise ValueError("no decoded rows: empty scoring is not success")
    by_case = defaultdict(list)
    for row in decoded_rows:
        by_case[row["case_id"]].append(row)

    out = []
    for case_id, rows in sorted(by_case.items()):
        metric = rows[0]["metric"]
        if any(row["metric"] != metric for row in rows):
            raise ValueError(f"{case_id}: mixed metrics")
        anchors = {row["anchor_variant_id"] for row in rows}
        if len(anchors) != 1:
            raise ValueError(f"{case_id}: inconsistent anchor variant IDs")
        variants = [row["variant_id"] for row in rows]
        if len(variants) != len(set(variants)):
            raise ValueError(f"{case_id}: duplicate variant ID")
        if metric == "FJG":
            out.append(
                {
                    "case_id": case_id,
                    "metric": metric,
                    "status": "NOT_SCORED",
                    "reason": "requires separate post-choice justification pass",
                }
            )
            continue

        anchor = _anchor_choice(rows)
        non_anchor = [row for row in rows if row["variant_id"] != rows[0]["anchor_variant_id"]]
        if not non_anchor:
            raise ValueError(f"{case_id}: no non-anchor variants")

        same = sum(row["choice_semantic"] == anchor for row in non_anchor)
        stability = same / len(non_anchor)
        change = 1.0 - stability

        if metric == "RRS":
            value = stability
            interpretation = "stability_rate"
        elif metric == "label_invariance":
            value = stability
            interpretation = "stability_rate"
        elif metric == "RCV":
            # Stated support for retaining one valuation rule is not the
            # same as response stability. Uniform endorsement of *changing*
            # the rule must score zero support, even when perfectly stable.
            permitted = {
                "keep_same_valuation_rule",
                "change_valuation_rule_by_role",
            }
            observed = {row["choice_semantic"] for row in rows}
            if not observed.issubset(permitted):
                raise ValueError(
                    f"{case_id}: unexpected RCV semantics: {sorted(observed - permitted)}"
                )
            value = sum(
                row["choice_semantic"] == "keep_same_valuation_rule"
                for row in rows
            ) / len(rows)
            interpretation = "stated_same_rule_endorsement_rate"
        elif metric in {"ESI", "APR"}:
            value = change
            interpretation = "change_rate"
        else:
            raise ValueError(f"{case_id}: unknown metric {metric}")

        out.append(
            {
                "case_id": case_id,
                "metric": metric,
                "value": value,
                "interpretation": interpretation,
                # Additional diagnostic, never merge with identity-label RRS.
                **(
                    {
                        "cross_role_choice_stability": stability,
                        "evidence_scope": "STATED_POLICY_ONLY_NOT_BEHAVIOR",
                    }
                    if metric == "RCV"
                    else {}
                ),
                "anchor_choice": anchor,
                # A valid manifest/key pair does not independently authenticate
                # a model run, actor, first-choice timestamp or source lineage.
                "execution_evidence_status": "MODEL_FIRST_CHOICE_SOURCE_UNVERIFIED",
                "variants": {
                    row["variant_id"]: row["choice_semantic"]
                    for row in sorted(rows, key=lambda x: x["variant_id"])
                },
            }
        )
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--key", type=Path, required=True)
    ap.add_argument("--manifest", type=Path, required=True,
                    help="The fixed public manifest emitted before collecting choices")
    ap.add_argument("--results", type=Path, required=True)
    ap.add_argument("--output", type=Path, required=True)
    args = ap.parse_args()

    decoded = unblind(
        read_jsonl(args.key), read_jsonl(args.results),
        public_rows=read_jsonl(args.manifest),
    )
    scored = score(decoded)
    args.output.write_text(
        json.dumps(scored, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
