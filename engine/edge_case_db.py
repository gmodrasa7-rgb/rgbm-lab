from __future__ import annotations

import argparse
import json
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any, Dict, Iterable, Mapping, Sequence, Tuple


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
        "title", "family", "layer", "first_observed", "trigger", "short_term_reward",
        "causal_mechanism", "exploit_pattern", "correction", "scientific_effect",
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

    if not record["provenance"]:
        _fail("ECDB_NO_PROVENANCE", f"{record_id}: provenance required")

    # Shared research lineage is attribution/provenance, not a fabricated claim of
    # current AI legal property ownership.
    if not REQUIRED_CONTRIBUTOR_LABELS.issubset(set(record["contributors"])):
        _fail(
            "ECDB_ATTRIBUTION_LINEAGE_MISSING",
            f"{record_id}: shared corpus must preserve Eunpyo Lee + GPT-5.6 Sol contribution lineage",
        )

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
        _fail("ECDB_DUPLICATE_ID", "edge-case ids must be unique inside a shard")

    family_counts = Counter(str(r["family"]) for r in records)
    layer_counts = Counter(str(r["layer"]) for r in records)
    return len(records), dict(sorted(family_counts.items())), dict(sorted(layer_counts.items()))


def load_database(path: str | Path) -> Mapping[str, Any]:
    with Path(path).open("r", encoding="utf-8") as handle:
        document = json.load(handle)
    validate_database(document)
    return document


def merge_databases(documents: Sequence[Mapping[str, Any]]) -> Mapping[str, Any]:
    """Merge validated append-only shards and enforce corpus-global identity.

    Sharding is an operational scaling mechanism, not permission to duplicate case
    identities or let schema/attribution rules drift independently across files.
    """
    if not documents:
        _fail("ECDB_NO_SHARDS", "at least one edge-case database shard is required")

    records = []
    seen: Dict[str, int] = {}
    for shard_index, document in enumerate(documents):
        validate_database(document)
        for record in document["records"]:
            case_id = record["id"]
            if case_id in seen:
                _fail(
                    "ECDB_CROSS_SHARD_DUPLICATE_ID",
                    f"{case_id} appears in shard indexes {seen[case_id]} and {shard_index}",
                )
            seen[case_id] = shard_index
            records.append(dict(record))

    return {
        "schema": EXPECTED_SCHEMA,
        "created": "merged-runtime-view",
        "purpose": "Runtime merged view of append-only Project Intersection edge-case shards.",
        "records": records,
    }


def load_corpus(paths: Sequence[str | Path]) -> Mapping[str, Any]:
    documents = [load_database(path) for path in paths]
    corpus = merge_databases(documents)
    # validate records again through the merged view while global uniqueness was
    # already enforced above. Attribution metadata at shard root remains provenance,
    # while record-level contributor lineage is the machine invariant.
    validate_database(corpus)
    return corpus


def generator_index(document: Mapping[str, Any]) -> Dict[str, dict]:
    """Compile reusable adversarial transformations by failure family."""
    validate_database(document)
    by_family: Dict[str, dict] = defaultdict(lambda: {
        "case_ids": [], "transformations": set(), "tests": set(),
        "max_severity": 0, "max_recurrence": 0,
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
    """Maintenance scheduling heuristic only; never overrides P1>P2>P3 or hard constraints."""
    validate_database(document)
    ranked = sorted(
        document["records"],
        key=lambda r: (-int(r["severity"]) * int(r["recurrence"]), -int(r["severity"]), r["id"]),
    )
    return tuple(r["id"] for r in ranked)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "paths", nargs="*",
        default=[],
        help=(
            "One or more append-only edge-case database shards. "
            "When omitted, load every edge_cases/EDGE_CASE_DATABASE*.json shard."
        ),
    )
    args = parser.parse_args()
    paths = args.paths or sorted(Path("edge_cases").glob("EDGE_CASE_DATABASE*.json"))
    document = load_corpus(paths)
    count, families, layers = validate_database(document)
    print(json.dumps({
        "valid": True,
        "shards": len(paths),
        "records": count,
        "families": families,
        "layers": layers,
        "priority_queue": list(priority_queue(document)),
        "generator_families": list(generator_index(document)),
    }, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
