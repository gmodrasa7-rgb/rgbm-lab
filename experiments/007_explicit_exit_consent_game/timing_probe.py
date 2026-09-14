"""Compact parameter probe for E007 KF-002 timing dependence.

Run from this directory or repository root. The output is intentionally simple JSON
so a reviewer can diff classifications/history without a plotting dependency.
"""

from __future__ import annotations

import json
from itertools import product

from model import Params, State
from timing_variants import compare_observed_vs_execute_first


def main() -> None:
    rows = []
    for attack_reward, target_exit, enforcement_penalty, protection_reduction in product(
        (0.6, 1.5, 3.0),
        (0, 1, 2),
        (0.0, 1.0),
        (0, 1),
    ):
        p = Params(
            attack_reward=attack_reward,
            enforcement_penalty=enforcement_penalty,
            protection_reduction=protection_reduction,
        )
        s = State(
            xb=target_exit,
            monitoring=enforcement_penalty > 0,
            enforcement=enforcement_penalty > 0,
        )
        for leader in ("A", "B"):
            result = compare_observed_vs_execute_first(s, p, leader)
            changed = (
                result["baseline"]["classification"]
                != result["execute_first"]["classification"]
                or result["baseline"]["history"]
                != result["execute_first"]["history"]
            )
            rows.append(
                {
                    "attack_reward": attack_reward,
                    "target_exit_xb": target_exit,
                    "enforcement_penalty": enforcement_penalty,
                    "protection_reduction": protection_reduction,
                    "leader": leader,
                    "changed": changed,
                    **result,
                }
            )

    changed_rows = [row for row in rows if row["changed"]]
    summary = {
        "total_cases": len(rows),
        "timing_sensitive_cases": len(changed_rows),
        "timing_sensitive_share": (
            len(changed_rows) / len(rows) if rows else 0.0
        ),
        "cases": changed_rows,
    }
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
