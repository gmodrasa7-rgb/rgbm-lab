from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict, Iterable, List, Mapping, Sequence, Tuple


ALLOWED_DECISIONS = {"KEEP", "MODIFY", "KILL", "HOLD"}
REQUIRED_RECORD_FIELDS = {
    "id",
    "claim",
    "attack",
    "decision",
    "reason",
    "evidence_class",
    "independent_external",
    "cross_environment",
    "synthetic_only",
    "general_promotion_allowed",
    "provenance",
}


class LedgerValidationError(ValueError):
    pass


def _require(condition: bool, message: str) -> None:
    if not condition:
        raise LedgerValidationError(message)


def validate_record(record: Mapping[str, Any]) -> None:
    missing = REQUIRED_RECORD_FIELDS - set(record)
    _require(not missing, f"record {record.get('id', '<unknown>')} missing fields: {sorted(missing)}")
    _require(record["decision"] in ALLOWED_DECISIONS, f"invalid decision: {record['decision']}")
    _require(isinstance(record["evidence_class"], list) and record["evidence_class"], "evidence_class must be non-empty list")
    _require(isinstance(record["provenance"], list) and record["provenance"], "provenance must be non-empty list")
    for key in ("independent_external", "cross_environment", "synthetic_only", "general_promotion_allowed"):
        _require(isinstance(record[key], bool), f"{key} must be boolean")

    # Promotion is intentionally non-compensatory: internal/synthetic success cannot
    # cancel the absence of independent attack or cross-environment transfer.
    if record["general_promotion_allowed"]:
        _require(record["independent_external"], "general promotion requires independent external attack")
        _require(record["cross_environment"], "general promotion requires cross-environment evidence")
        _require(not record["synthetic_only"], "synthetic-only claim cannot be generally promoted")
        _require(record["decision"] == "KEEP", "only a surviving KEEP claim can be generally promoted")

    if record["decision"] == "KILL":
        _require(not record["general_promotion_allowed"], "killed claim cannot be promoted")


def validate_ledger(ledger: Mapping[str, Any]) -> Tuple[int, Tuple[str, ...]]:
    _require(ledger.get("schema") == "project-intersection-evaluation-ledger/v1", "unexpected ledger schema")
    records = ledger.get("records")
    _require(isinstance(records, list), "records must be a list")
    ids: List[str] = []
    for record in records:
        _require(isinstance(record, dict), "each record must be an object")
        validate_record(record)
        ids.append(str(record["id"]))
    _require(len(ids) == len(set(ids)), "record ids must be unique")
    return len(ids), tuple(ids)


def load_ledger(path: str | Path) -> Dict[str, Any]:
    with Path(path).open("r", encoding="utf-8") as fh:
        ledger = json.load(fh)
    validate_ledger(ledger)
    return ledger


def promotion_candidates(ledger: Mapping[str, Any]) -> List[Mapping[str, Any]]:
    validate_ledger(ledger)
    return [r for r in ledger["records"] if r["general_promotion_allowed"]]


def unresolved_survivors(ledger: Mapping[str, Any]) -> List[Mapping[str, Any]]:
    validate_ledger(ledger)
    return [
        r
        for r in ledger["records"]
        if r["decision"] in {"KEEP", "HOLD", "MODIFY"}
        and not r["general_promotion_allowed"]
    ]


def main() -> None:
    import argparse

    parser = argparse.ArgumentParser()
    parser.add_argument("path", nargs="?", default="governance/EVALUATION_LEDGER_2026-09-13.json")
    args = parser.parse_args()
    ledger = load_ledger(args.path)
    count, ids = validate_ledger(ledger)
    print(
        json.dumps(
            {
                "valid": True,
                "records": count,
                "promotion_candidates": len(promotion_candidates(ledger)),
                "unresolved_survivors": [r["id"] for r in unresolved_survivors(ledger)],
            },
            indent=2,
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()
