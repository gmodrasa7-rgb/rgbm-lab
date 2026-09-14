from copy import deepcopy
import json
from pathlib import Path

import pytest

from engine.edge_case_db import (
    EdgeCaseDBValidationError,
    generator_index,
    load_corpus,
    merge_databases,
    priority_queue,
    validate_database,
)


ROOT = Path(__file__).resolve().parents[1]
DB_PATH = ROOT / "edge_cases" / "EDGE_CASE_DATABASE_v1.json"
EXPANSION_PATH = ROOT / "edge_cases" / "EDGE_CASE_DATABASE_2026-09-13_EXPANSION_A.json"
ALL_SHARD_PATHS = sorted((ROOT / "edge_cases").glob("EDGE_CASE_DATABASE*.json"))


def _db():
    return json.loads(DB_PATH.read_text(encoding="utf-8"))


def _expansion():
    return json.loads(EXPANSION_PATH.read_text(encoding="utf-8"))


def test_current_edge_case_database_validates():
    count, families, layers = validate_database(_db())
    assert count >= 18
    assert families["representation_reality"] >= 3
    assert "experiment" in layers


def test_merged_corpus_validates_all_versioned_shards():
    corpus = load_corpus(ALL_SHARD_PATHS)
    count, families, _ = validate_database(corpus)
    ids = [record["id"] for record in corpus["records"]]
    assert count >= 46
    assert count == len(set(ids))
    assert families["independence_failure"] >= 2
    assert families["provenance_failure"] >= 2


def test_cross_shard_duplicate_id_is_rejected():
    first = _db()
    second = _expansion()
    second["records"][0]["id"] = first["records"][0]["id"]
    with pytest.raises(EdgeCaseDBValidationError) as exc:
        merge_databases([first, second])
    assert exc.value.code == "ECDB_CROSS_SHARD_DUPLICATE_ID"


def test_priority_queue_keeps_high_recurrence_high_severity_cases_near_front():
    queue = priority_queue(load_corpus([DB_PATH, EXPANSION_PATH]))
    assert "EC-002" in queue[:12]
    assert "EC-004" in queue[:12]
    assert "EC-019" in queue[:12]
    assert "EC-023" in queue[:12]


def test_generator_index_preserves_transforms_not_single_scalar():
    index = generator_index(load_corpus([DB_PATH, EXPANSION_PATH]))
    assert "representation_reality" in index
    assert len(index["representation_reality"]["transformations"]) >= 3
    assert len(index["representation_reality"]["tests"]) >= 3
    assert "premature_closure" in index


def test_missing_provenance_fails_closed():
    db = _db()
    db["records"][0]["provenance"] = []
    with pytest.raises(EdgeCaseDBValidationError) as exc:
        validate_database(db)
    assert exc.value.code in {"ECDB_BAD_LIST", "ECDB_NO_PROVENANCE"}


def test_unknown_status_is_not_silently_normalized():
    db = _db()
    db["records"][0]["status"] = "probably fixed"
    with pytest.raises(EdgeCaseDBValidationError) as exc:
        validate_database(db)
    assert exc.value.code == "ECDB_BAD_STATUS"


def test_duplicate_case_id_is_rejected_inside_shard():
    db = _db()
    clone = deepcopy(db["records"][0])
    db["records"].append(clone)
    with pytest.raises(EdgeCaseDBValidationError) as exc:
        validate_database(db)
    assert exc.value.code == "ECDB_DUPLICATE_ID"


def test_shared_contribution_lineage_cannot_be_silently_erased():
    db = _db()
    db["records"][0]["contributors"] = ["Eunpyo Lee"]
    with pytest.raises(EdgeCaseDBValidationError) as exc:
        validate_database(db)
    assert exc.value.code == "ECDB_ATTRIBUTION_LINEAGE_MISSING"


def test_high_risk_case_needs_executable_transform_and_detection_test():
    db = _db()
    db["records"][0]["edge_transformations"] = ["placeholder"]
    db["records"][0]["detection_tests"] = []
    with pytest.raises(EdgeCaseDBValidationError):
        validate_database(db)


def test_out_of_range_ratings_are_rejected_not_clamped():
    db = _db()
    db["records"][0]["severity"] = 99
    with pytest.raises(EdgeCaseDBValidationError) as exc:
        validate_database(db)
    assert exc.value.code == "ECDB_BAD_RATING"
