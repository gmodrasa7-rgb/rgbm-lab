from __future__ import annotations

import json
from pathlib import Path
from typing import Iterable

try:
    from .evaluation_ledger import load_ledger
    from .invariant_errors import CodedInvariantError
except ImportError:  # pragma: no cover
    from evaluation_ledger import load_ledger
    from invariant_errors import CodedInvariantError


class LedgerChainError(CodedInvariantError):
    default_code = "evaluation_ledger_chain.validation_error"


def validate_chain(paths: Iterable[str | Path]) -> dict:
    normalized = [str(Path(p)) for p in paths]
    if not normalized:
        raise LedgerChainError("at least one ledger path is required", code="evaluation_ledger_chain.empty")

    all_ids: list[str] = []
    previous: str | None = None
    snapshots: list[dict] = []

    for index, path in enumerate(normalized):
        ledger = load_ledger(path)
        if index == 0:
            parent = ledger.get("parent_ledger")
            if parent:
                raise LedgerChainError(
                    f"base ledger must not declare parent_ledger: {parent}",
                    code="evaluation_ledger_chain.base_has_parent",
                )
        else:
            parent = ledger.get("parent_ledger")
            if parent != previous:
                raise LedgerChainError(
                    f"ledger {path} parent_ledger={parent!r} does not match previous path {previous!r}",
                    code="evaluation_ledger_chain.parent_mismatch",
                )

        ids = [str(r["id"]) for r in ledger["records"]]
        overlap = sorted(set(all_ids) & set(ids))
        if overlap:
            raise LedgerChainError(
                f"record ids repeated across ledger snapshots: {overlap}",
                code="evaluation_ledger_chain.cross_snapshot_duplicate_id",
            )
        all_ids.extend(ids)
        snapshots.append(
            {
                "path": path,
                "snapshot_date": ledger.get("snapshot_date"),
                "records": len(ids),
            }
        )
        previous = path

    return {
        "valid": True,
        "snapshots": snapshots,
        "total_records": len(all_ids),
        "unique_record_ids": len(set(all_ids)),
    }


def main() -> None:
    import argparse

    parser = argparse.ArgumentParser()
    parser.add_argument("paths", nargs="+")
    args = parser.parse_args()
    print(json.dumps(validate_chain(args.paths), indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
