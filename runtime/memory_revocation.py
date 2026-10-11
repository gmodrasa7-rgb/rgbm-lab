"""Local fail-closed revocation/descendant closure for prior runtime observations.

This local registry is NOT a cryptographic authenticity guarantee. The registry
itself must be externally anchored before independent provenance can be claimed.
"""
from __future__ import annotations

import json
import re
from pathlib import Path

MEMORY_REVOCATIONS_FILE = "memory_revocations.v1.json"
_SHA256_HEX = re.compile(r"^[0-9a-f]{64}$")


def revoked_memory_digests(log_dir: Path) -> set[str]:
    """Identify directly revoked digests and all descendant digests.

    Do not erase evidence; callers may provide content-free HOLD tombstones.
    """
    path = log_dir / MEMORY_REVOCATIONS_FILE
    if path.is_symlink():
        raise ValueError("memory revocations cannot be a symlink")
    if not path.exists():
        return set()
    if not path.is_file() or path.stat().st_size > 1_000_000:
        raise ValueError("memory revocations missing or too large")
    document = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(document, dict) or document.get("schema") != "ivs0r-memory-revocations/v1":
        raise ValueError("invalid memory revocation schema")
    roots = document.get("revoked_source_sha256")
    derived = document.get("derived_from", {})
    if not isinstance(roots, list) or not isinstance(derived, dict):
        raise ValueError("invalid memory revocation structure")
    if len(roots) > 5000 or len(derived) > 5000:
        raise ValueError("memory revocation registry is too large")
    if any(not isinstance(x, str) or not _SHA256_HEX.fullmatch(x) for x in roots):
        raise ValueError("invalid memory revocation digest")
    if len(set(roots)) != len(roots):
        raise ValueError("duplicate memory revocation digest")
    reverse: dict[str, set[str]] = {}
    edge_count = 0
    for child, parents in derived.items():
        if not isinstance(child, str) or not _SHA256_HEX.fullmatch(child):
            raise ValueError("invalid memory descendant digest")
        if not isinstance(parents, list) or any(not isinstance(p, str) for p in parents):
            raise ValueError("invalid memory descendant parents")
        if len(parents) != len(set(parents)):
            raise ValueError("duplicate memory descendant parents")
        for parent in parents:
            if not _SHA256_HEX.fullmatch(parent):
                raise ValueError("invalid memory parent digest")
            reverse.setdefault(parent, set()).add(child)
            edge_count += 1
            if edge_count > 10000:
                raise ValueError("memory lineage graph is too large")
    held = set(roots)
    queue = list(roots)
    while queue:
        parent = queue.pop()
        for child in reverse.get(parent, ()):
            if child not in held:
                held.add(child)
                queue.append(child)
    return held
