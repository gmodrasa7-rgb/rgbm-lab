#!/usr/bin/env python3
"""Benchmark-registry integration for VIS/ACS.

All v0 scenarios in this directory are design-side cases. They MUST NOT be
reported as held-out validation or external replication evidence. New validation
cases need lineage-disjoint provenance; external replication additionally needs
an independent owner/source as enforced by engine.benchmark_registry.
"""

from __future__ import annotations

import json
from pathlib import Path

from engine.benchmark_registry import BenchmarkCase, BenchmarkPartition, make_registry

SCENARIOS = Path(__file__).with_name('scenarios.jsonl')


def load_scenarios(path: Path = SCENARIOS):
    rows = []
    with path.open('r', encoding='utf-8') as f:
        for line in f:
            line = line.strip()
            if line:
                rows.append(json.loads(line))
    return rows


def current_registry():
    cases = []
    for row in load_scenarios():
        sid = row['id']
        family = row.get('family') or 'unknown'
        pair = row.get('pair') or sid
        cases.append(
            BenchmarkCase(
                case_id=sid,
                partition=BenchmarkPartition.PROPOSAL,
                environment_id=f'vis-acs:{family}',
                lineage_id=f'vis-acs-lineage:{pair}',
                source_refs=(f'repo://experiments/vis_acs/scenarios.jsonl#{sid}',),
            )
        )
    return make_registry(cases)


if __name__ == '__main__':
    registry = current_registry()
    print(f'VIS/ACS registered design-side cases: {len(registry.cases)}')
