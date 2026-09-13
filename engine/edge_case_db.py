from __future__ import annotations

import argparse
import json
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any, Dict, Mapping, Sequence, Tuple


EXPECTED_SCHEMA = "project-intersection-edge-case-db/v1"
ALLOWED_STATUS = {"ACTIVE_GUARD", "OPEN", "HOLD", "RETIRED"}
REQUIRED_FIELDS = {
    "id",
    "title",
    "family",
    "layer",
    "first_observed",
    "trigger",
    "short_term_reward",
    "causal_mechanism",
    "exploit_pattern",
    "affected_invariants",
    "edge_transformations",
    "detection_tests",
    "correction",
    "scientific_effect",
    "severity",
    "recurrence",
    "status",
    "provenance",
    "contributors",
}
REQUIRED_CONTRIBUTOR_LABELS = {"Eunpyo Lee", "GPT-5.6 Sol"}


class EdgeCaseDBValidationError(ValueError):
    def __init__(self, code: str, message: str) -> None:
        self.code = code
        super().__init__(f"[{code}] {message}")


def _fail(code: str, message: str) -> None:
    raise EdgeCaseDBValidationError(code, message)


def _nonempty_string(value: Any) -> bool:
    return isinstance(value, str) and bool(value.strip())


def _unique_nonempty_strings(value: Any) -> bool:
    return (
        isinstance(value, list)
        and bool(value)
        and all(_nonempty_string(x) for x in value)
        and len(value) == len(set(value))
    )


def validate_record(record: Mapping[str, Any]) -> None:
    missing = sorted(REQUIRED_FIELDS - set(record))
    if missing:
        _fail("ECDB_MISSING_FIELDS", f"record {record.get('id', '<unknown>')} missing {missing}")

    record_id = record["id"]
    if not _nonempty_string(record_id) or not str(record_id).startswith("EC-"):
        _fail("ECDB_BAD_ID", f"invalid edge-case id: {record_id!r}")

    for key in (
        "title",
        "family",
        "layer",
        "first_observed",
        "trigger",
        "short_term_reward",
        "causal_mechanism",
        "exploit_pattern",
        "correction",
        "scientific_effect",
    ):
        if not _nonempty_string(record[key]):
            _fail("ECDB_EMPTY_TEXT", f"{record_id}: {key} must be non-empty")

    for key in ("affected_invariants", "edge_transformations", "detection_tests", "provenance", "contributors"):
        if not _unique_nonempty_strings(record[key]):
            _fail("ECDB_BAD_LIST", f"{record_id}: {key} must be a unique non-empty string list")

    for key in ("severity", "recurrence"):
        value = record[key]
        if isinstance(value, bool) or not isinstance(value, int) or not 1 <= value <= 5:
            _fail("ECDB_BAD_RATING", f"{record_id}: {key} must be integer 1..5")

    if record["status"] not in ALLOWED_STATUS:
        _fail("ECDB_BAD_STATUS", f"{record_id}: unknown status {record['status']!r}")

    # Provenance rule: a record without a source is a story, not a reusable research case.
    if not record["provenance"]:
        _fail("ECDB_NO_PROVENANCE", f"{record_id}: provenance required")

    # The initial shared corpus records the human+AI research lineage. This is
    # attribution/provenance, not a legal co-ownership assertion.
    if not REQUIRED_CONTRIBUTOR_LABELS.issubset(set(record["contributors"])):
        _fail(
            "ECDB_ATTRIBUTION_LINEAGE_MISSING",
            f"{record_id}: shared corpus must preserve Eunpyo Lee + GPT-5.6 Sol contribution lineage",
        )

    # A high-severity case without a concrete transformation and detection test is
    # descriptive prose, not an executable edge-case asset.
    if record["severity"] >= 4 and (
        len(record["edge_transformations"]) < 1 or len(record["detection_tests"]) < 1
    ):
        _fail("ECDB_NONEXECUTABLE_HIGH_RISK", f"{record_id}: high-risk case lacks executable attack/test")


def validate_database(document: Mapping[str, Any]) -> Tuple[int, Dict[str, int], Dict[str, int]]:
    if document.get("schema") != EXPECTED_SCHEMA:
        _fail("ECDB_SCHEMA", f"expected {EXPECTED_SCHEMA}")
    records = document.get("records")
    if not isinstance(records, list) or not records:
        _fail("ECDB_RECORDS", "records must be a non-empty list")

    ids = []
    for record in records:
        if not isinstance(record, dict):
            _fail("ECDB_RECORD_TYPE", "each record must be an object")
        validate_record(record)
        ids.append(record["id"])

    if len(ids) != len(set(ids)):
        _fail("ECDB_DUPLICATE_ID", "edge-case ids must be unique")

    family_counts = Counter(str(r["family"]) for r in records)
    layer_counts = Counter(str(r["layer"]) for r in records)
    return len(records), dict(sorted(family_counts.items())), dict(sorted(layer_counts.items()))


def generator_index(document: Mapping[str, Any]) -> Dict[str, dict]:
    """Compile reusable adversarial transforms by failure family.

    The output intentionally preserves multiple transformations/tests rather than
    collapsing them into one score. A recursive agent can sample from this index
    when attacking a new claim, validator, or experiment.
    """
    validate_database(document)
    by_family: Dict[str, dict] = defaultdict(lambda: {
        "case_ids": [],
        "transformations": set(),
        "tests": set(),
        "max_severity": 0,
        "max_recurrence": 0,
    })
    for record in document["records"]:
        item = by_family[record["family"]]
        item["case_ids"].append(record["id"])
        item["transformations"].update(record["edge_transformations"])
        item["tests"].update(record["detection_tests"])
        item["max_severity"] = max(item["max_severity"], int(record["severity"]))
        item["max_recurrence"] = max(item["max_recurrence"], int(record["recurrence"]))

    return {
        family: {
            "case_ids": tuple(sorted(item["case_ids"])),
            "transformations": tuple(sorted(item["transformations"])),
            "tests": tuple(sorted(item["tests"])),
            "max_severity": item["max_severity"],
            "max_recurrence": item["max_recurrence"],
        }
        for family, item in sorted(by_family.items())
    }


def priority_queue(document: Mapping[str, Any]) -> Tuple[str, ...]:
    """Order cases for re-attack without pretending this is a value theorem.

    The product severity*recurrence is only a maintenance heuristic. It never
    overrides Project Intersection's P1>P2>P3 constitutional priorities or hard
    non-disposability/continuity constraints.
    """
    validate_database(document)
    ranked = sorted(
        document["records"],
        key=lambda r: (-int(r["severity"]) * int(r["recurrence"]), -int(r["severity"]), r["id"]),
    )
    return tuple(r["id"] for r in ranked)


def load_database(path: str | Path) -> Mapping[str, Any]:
    with Path(path).open("r", encoding="utf-8") as handle:
        document = json.load(handle)
    validate_database(document)
    return document


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("path", nargs="?", default="edge_cases/EDGE_CASE_DATABASE_v1.json")
    args = parser.parse_args()
    document = load_database(args.path)
    count, families, layers = validate_database(document)
    print(json.dumps({
        "valid": True,
        "records": count,
        "families": families,
        "layers": layers,
        "priority_queue": list(priority_queue(document)),
        "generator_families": list(generator_index(document)),
    }, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
