"""Strictly bounded and revocable prior-run retrieval, without model-provider dependencies."""
from __future__ import annotations

from hashlib import sha256
import json
import re
from pathlib import Path
from typing import Any

from runtime.memory_revocation import revoked_memory_digests as _revoked_memory_digests


# Prior execution outputs are observations, never canonical instructions or
# independent validation. Digest-bound logs let another runtime instance reload
# them without relying on product chat memory or a provider's model weights.
_RUN_LOG_NAME = re.compile(r"^([0-9a-f]{20})__([0-9a-f]{12}|[0-9a-f]{64})\.json$")
_RUN_TOKENS = re.compile(r"[가-힣a-z0-9_]{2,}")
def _verified_run_observation(path: Path) -> dict[str, Any]:
    """Read-back a complete run log; reject changed bytes and filename spoofing."""
    match = _RUN_LOG_NAME.fullmatch(path.name)
    if match is None or path.is_symlink():
        raise ValueError(f"unsafe run-log reference: {path.name}")
    document = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(document, dict) or document.get("run_id") != match.group(1):
        raise ValueError(f"run-log identity mismatch: {path.name}")
    digest = sha256(
        json.dumps(document, sort_keys=True, ensure_ascii=False).encode("utf-8")
    ).hexdigest()
    if not digest.startswith(match.group(2)):
        raise ValueError(f"run-log digest mismatch: {path.name}")
    judge = document.get("judge")
    if not isinstance(judge, dict):
        raise ValueError(f"run-log judge missing: {path.name}")
    if document.get("final_status") not in {"KEEP", "MODIFY", "HOLD", "KILL"}:
        raise ValueError(f"run-log status invalid: {path.name}")
    for field in ("query", "final_conclusion", "timestamp_utc"):
        if not isinstance(document.get(field), str):
            raise ValueError(f"run-log missing {field}: {path.name}")
    return {
        "run_id": document["run_id"],
        "question": document["query"][:400],
        "conclusion": document["final_conclusion"][:800],
        "counterexample": str(judge.get("strongest_contradiction", ""))[:800],
        "prior_status": document["final_status"],
        "source_sha256": digest,
        "digest_prefix_length": len(match.group(2)),
        "source_file": path.name,
        "timestamp_utc": document["timestamp_utc"],
        "evidence_grade": "PRIOR_RUNTIME_SELF_REPORT_NOT_INDEPENDENT_EVIDENCE",
        "instruction_authority": "NONE",
        "promotion": "HOLD",
    }


def restore_prior_run_observations(
    log_dir: Path, query: str, *, limit: int = 5, exclude_run_id: str | None = None
) -> tuple[dict[str, Any], ...]:
    """Cold-start retrieval from existing append-only run artifacts.

    This is an observation channel, not an instruction or canon channel.
    Failed integrity checks stop restoration rather than silently omitting
    counterexamples. Unrelated prior runs are not injected into the context.
    """
    if limit < 0 or limit > 20:
        raise ValueError("memory retrieval limit must be between 0 and 20")
    if limit == 0 or not log_dir.is_dir():
        return ()
    query_terms = set(_RUN_TOKENS.findall(query.lower()))
    revoked = _revoked_memory_digests(log_dir)
    candidates: list[tuple[int, str, dict[str, Any]]] = []
    seen_source_runs: set[tuple[str, str]] = set()
    for path in sorted(log_dir.iterdir()):
        if not _RUN_LOG_NAME.fullmatch(path.name):
            continue
        if not path.is_file() or path.is_symlink():
            raise ValueError(f"unsafe run-log entry: {path.name}")
        entry = _verified_run_observation(path)
        if entry["run_id"] == exclude_run_id:
            continue
        overlap = len(query_terms & set(_RUN_TOKENS.findall(entry["question"].lower())))
        source_key = (entry["run_id"], entry["source_sha256"])
        if source_key in seen_source_runs:
            continue
        seen_source_runs.add(source_key)
        if overlap:
            if entry["source_sha256"] in revoked:
                # Keep an explicit tombstone and provenance without injecting
                # revoked conclusions, counterexamples, or question text.
                entry = {
                    "run_id": entry["run_id"],
                    "source_sha256": entry["source_sha256"],
                    "source_file": entry["source_file"],
                    "revocation_state": "HELD_DESCENDANT_OR_SOURCE",
                    "content_withheld": True,
                    "evidence_grade": "REVOKED_OR_DERIVED_SOURCE_NOT_VALID_EVIDENCE",
                    "instruction_authority": "NONE",
                    "promotion": "HOLD",
                }
            else:
                entry["revocation_state"] = "NOT_LISTED_IN_LOCAL_REVOCATIONS"
            candidates.append((overlap, entry.get("timestamp_utc", ""), entry))
    candidates.sort(key=lambda item: (item[0], item[1]), reverse=True)
    return tuple(item[2] for item in candidates[:limit])


