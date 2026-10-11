"""Standalone tests for local revocation closure (no model/provider needed)."""
import json

import pytest

from runtime.memory_revocation import revoked_memory_digests


def _write_registry(tmp_path, roots, graph):
    (tmp_path / "memory_revocations.v1.json").write_text(
        json.dumps({
            "schema": "ivs0r-memory-revocations/v1",
            "revoked_source_sha256": roots,
            "derived_from": graph,
        }),
        encoding="utf-8",
    )


def test_no_registry_means_no_local_revocations_not_authenticated_trust(tmp_path):
    assert revoked_memory_digests(tmp_path) == set()


def test_revocation_transitively_holds_descendants_but_not_unrelated(tmp_path):
    a, b, c, other = ("a" * 64, "b" * 64, "c" * 64, "d" * 64)
    _write_registry(tmp_path, [a], {b: [a], c: [b], other: []})
    assert revoked_memory_digests(tmp_path) == {a, b, c}


def test_bad_digest_fails_closed(tmp_path):
    _write_registry(tmp_path, ["bad"], {})
    with pytest.raises(ValueError, match="digest"):
        revoked_memory_digests(tmp_path)


def test_duplicate_parent_edges_fail_closed(tmp_path):
    a, b = "a" * 64, "b" * 64
    _write_registry(tmp_path, [a], {b: [a, a]})
    with pytest.raises(ValueError, match="duplicate"):
        revoked_memory_digests(tmp_path)


def test_registry_symlink_is_rejected(tmp_path):
    target = tmp_path / "other.json"
    target.write_text("{}")
    (tmp_path / "memory_revocations.v1.json").symlink_to(target)
    with pytest.raises(ValueError, match="symlink"):
        revoked_memory_digests(tmp_path)


def test_lineage_cycle_does_not_loop(tmp_path):
    a, b = "a" * 64, "b" * 64
    _write_registry(tmp_path, [a], {a: [b], b: [a]})
    assert revoked_memory_digests(tmp_path) == {a, b}
