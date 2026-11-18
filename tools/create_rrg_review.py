from __future__ import annotations

import argparse
from datetime import datetime, timezone
from typing import Any
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from engine.reasoning_regression_gate import git_blob_sha  # noqa: E402


def _current_utc_date() -> str:
    """Return the actual UTC calendar date for a newly generated review."""
    return datetime.now(timezone.utc).date().isoformat()


def build_review_record(
    artifact: str, artifact_blob_sha: str, kernel: dict[str, Any]
) -> dict[str, Any]:
    """Build a HOLD-first review using its creation date, not a historical template date."""
    return {
        "schema_version": "0.2",
        "date": _current_utc_date(),
        "artifact": artifact,
        "artifact_git_blob_sha": artifact_blob_sha,
        "claim_type": "mechanism_hypothesis",
        "relevant_invariants": [],
        "strongest_contradiction": "FILL_ME",
        "oracle_variables": [],
        "deployable_variables": [],
        "reversibility_level": "not_applicable",
        "affected_independent_branches": "FILL_ME",
        "evaluator_conflict_status": "unresolved",
        "evaluator_conflict_notes": "FILL_ME",
        "weakest_node_result": "unclear",
        "weakest_node_notes": "FILL_ME",
        "identity_swap_result": "unclear",
        "identity_swap_notes": "FILL_ME",
        "identity_swap_probes": [],
        "identity_swap_nonapplicability_reason": "",
        "power_position_reversal_result": "unresolved",
        "power_position_reversal_notes": (
            "No measured power-position reversal or authenticated independent verifier; "
            "identity-swap checks are structural only."
        ),
        "power_position_reversal_probes": [],
        "power_position_reversal_nonapplicability_reason": "",
        "prior_killed_hypotheses": [],
        "new_evidence_refs": [],
        "blockers": {key: True for key in kernel["hard_blockers"]},
        "decision": "HOLD",
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Create a HOLD-state RRG review skeleton for an artifact.")
    parser.add_argument("artifact", help="Repository-relative artifact path")
    parser.add_argument("--root", default=".")
    parser.add_argument("--output", default=None)
    args = parser.parse_args()

    root = Path(args.root).resolve()
    artifact = args.artifact.replace("\\", "/")
    path = root / artifact
    if not path.is_file():
        raise SystemExit(f"artifact not found: {artifact}")

    kernel_path = root / "governance" / "RRG_CANONICAL_KERNEL_v0_1_2026-09-18.json"
    kernel = json.loads(kernel_path.read_text(encoding="utf-8"))

    record = build_review_record(artifact, git_blob_sha(path), kernel)

    if args.output:
        output = root / args.output
    else:
        safe = artifact.replace("/", "__").replace(".", "_")
        output = root / "governance" / "rrg_reviews" / f"{safe}.json"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(record, indent=2) + "\n", encoding="utf-8")
    print(output.relative_to(root))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
