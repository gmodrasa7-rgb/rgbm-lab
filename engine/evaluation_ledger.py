from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict, List, Mapping, Tuple


ALLOWED_DECISIONS = {"KEEP", "MODIFY", "KILL", "HOLD"}
ALLOWED_EVIDENCE_CLASSES = {
    "synthetic",
    "internal_code",
    "historical_transfer",
    "external_replication",
    "empirical_real_world",
}
NON_SYNTHETIC_EVIDENCE_CLASSES = {
    "historical_transfer",
    "external_replication",
    "empirical_real_world",
}
CROSS_ENVIRONMENT_EVIDENCE_CLASSES = {
    "historical_transfer",
    "empirical_real_world",
}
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


def _nonempty_string(value: Any) -> bool:
    return isinstance(value, str) and bool(value.strip())


def validate_record(record: Mapping[str, Any]) -> None:
    missing = REQUIRED_RECORD_FIELDS - set(record)
    record_id = record.get("id", "<unknown>")
    _require(not missing, f"record {record_id} missing fields: {sorted(missing)}")

    for key in ("id", "claim", "attack", "reason"):
        _require(_nonempty_string(record[key]), f"record {record_id}: {key} must be non-empty string")

    _require(record["decision"] in ALLOWED_DECISIONS, f"invalid decision: {record['decision']}")

    evidence = record["evidence_class"]
    _require(isinstance(evidence, list) and evidence, "evidence_class must be non-empty list")
    _require(all(_nonempty_string(x) for x in evidence), "evidence_class values must be non-empty strings")
    _require(len(evidence) == len(set(evidence)), f"record {record_id}: evidence_class contains duplicates")
    unknown_evidence = sorted(set(evidence) - ALLOWED_EVIDENCE_CLASSES)
    _require(not unknown_evidence, f"record {record_id}: unknown evidence classes: {unknown_evidence}")

    provenance = record["provenance"]
    _require(isinstance(provenance, list) and provenance, "provenance must be non-empty list")
    _require(all(_nonempty_string(x) for x in provenance), "provenance values must be non-empty strings")
    _require(len(provenance) == len(set(provenance)), f"record {record_id}: provenance contains duplicates")

    for key in ("independent_external", "cross_environment", "synthetic_only", "general_promotion_allowed"):
        _require(isinstance(record[key], bool), f"{key} must be boolean")

    evidence_set = set(evidence)
    has_non_synthetic = bool(evidence_set & NON_SYNTHETIC_EVIDENCE_CLASSES)
    expected_synthetic_only = not has_non_synthetic
    _require(
        record["synthetic_only"] == expected_synthetic_only,
        f"record {record_id}: synthetic_only flag disagrees with evidence_class",
    )

    # Evidence labels and boolean claims must be causally/auditably coupled.
    if record["independent_external"]:
        _require(
            "external_replication" in evidence_set,
            f"record {record_id}: independent_external requires external_replication evidence",
        )
    if "external_replication" in evidence_set:
        _require(
            record["independent_external"],
            f"record {record_id}: external_replication evidence requires independent_external=true",
        )

    if record["cross_environment"]:
        _require(
            bool(evidence_set & CROSS_ENVIRONMENT_EVIDENCE_CLASSES),
            f"record {record_id}: cross_environment requires historical_transfer or empirical_real_world evidence",
        )
    if evidence_set & CROSS_ENVIRONMENT_EVIDENCE_CLASSES:
        _require(
            record["cross_environment"],
            f"record {record_id}: transfer/real-world evidence requires cross_environment=true",
        )

    # Promotion is intentionally non-compensatory: independent external attack and
    # cross-environment transfer are separate requirements, not interchangeable
    # scores that can compensate for one another.
    if record["general_promotion_allowed"]:
        _require(record["independent_external"], "general promotion requires independent external attack")
        _require(record["cross_environment"], "general promotion requires cross-environment evidence")
        _require(not record["synthetic_only"], "synthetic-only claim cannot be generally promoted")
        _require(record["decision"] == "KEEP", "only a surviving KEEP claim can be generally promoted")
        _require(
            "external_replication" in evidence_set,
            "general promotion requires explicit external_replication evidence class",
        )
        _require(
            bool(evidence_set & CROSS_ENVIRONMENT_EVIDENCE_CLASSES),
            "general promotion requires explicit historical_transfer or empirical_real_world evidence class",
        )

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
