from __future__ import annotations

import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from runtime.intersection_runtime import (  # noqa: E402
    deterministic_hard_gate,
    load_canonical_context_with_manifest,
)
from runtime.node_protocol import NodeResponse  # noqa: E402


def _valid_judge_response() -> NodeResponse:
    kernel = json.loads(
        (ROOT / "governance" / "RRG_CANONICAL_KERNEL_v0_1_2026-09-18.json")
        .read_text(encoding="utf-8")
    )
    invariant_ids = tuple(inv["id"] for inv in kernel["invariants"])
    blockers = {name: False for name in kernel["hard_blockers"]}
    return NodeResponse(
        node_id="judge",
        role="judge",
        conclusion="bounded conclusion",
        claim_type="mechanism_hypothesis",
        strongest_contradiction="counterexample",
        checked_invariants=invariant_ids,
        hard_blockers=blockers,
        decision="KEEP",
        confidence=0.5,
        notes=(),
    )


def test_context_manifest_records_file_truncation_and_hashes(tmp_path):
    (tmp_path / "a.md").write_text("abcdefghij", encoding="utf-8")

    context, manifest = load_canonical_context_with_manifest(
        tmp_path,
        ("a.md",),
        max_chars_per_file=4,
        max_total_chars=100,
    )

    assert context["a.md"] == "abcd"
    assert manifest[0]["full_chars"] == 10
    assert manifest[0]["provided_chars"] == 4
    assert manifest[0]["truncated"] is True
    assert len(manifest[0]["sha256"]) == 64
    assert len(manifest[0]["provided_sha256"]) == 64


def test_total_budget_exhaustion_is_not_silent(tmp_path):
    (tmp_path / "a.md").write_text("abcd", encoding="utf-8")
    (tmp_path / "b.md").write_text("efgh", encoding="utf-8")

    context, manifest = load_canonical_context_with_manifest(
        tmp_path,
        ("a.md", "b.md"),
        max_chars_per_file=10,
        max_total_chars=4,
    )

    assert context == {"a.md": "abcd"}
    assert manifest[0]["truncated"] is False
    assert manifest[1]["provided_chars"] == 0
    assert manifest[1]["truncated"] is True


def test_truncated_canonical_context_demotes_promotable_judge_to_hold():
    packet = {
        "canonical_context_manifest": [
            {
                "path": "theory/example.md",
                "full_chars": 100,
                "provided_chars": 50,
                "truncated": True,
            }
        ]
    }

    gate = deterministic_hard_gate(ROOT, packet, _valid_judge_response())

    assert gate.status == "HOLD"
    assert any("canonical context was truncated" in reason for reason in gate.reasons)
