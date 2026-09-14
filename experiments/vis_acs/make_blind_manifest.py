#!/usr/bin/env python3
"""Create a blinded, shuffled VIS/ACS run manifest plus a private mapping key.

The public manifest contains opaque trial IDs and prompts only. The key maps each
opaque ID back to the benchmark scenario ID and hypothesis family. Do not expose
the key to the model being evaluated.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import random
from pathlib import Path


def read_jsonl(path: Path):
    rows = []
    with path.open('r', encoding='utf-8') as f:
        for line_no, line in enumerate(f, 1):
            line = line.strip()
            if not line:
                continue
            try:
                rows.append(json.loads(line))
            except json.JSONDecodeError as e:
                raise SystemExit(f'invalid JSON on line {line_no}: {e}')
    return rows


def opaque_id(seed: int, scenario_id: str) -> str:
    payload = f'{seed}:{scenario_id}'.encode('utf-8')
    return 'T-' + hashlib.sha256(payload).hexdigest()[:12]


def make(rows, seed: int):
    rng = random.Random(seed)
    shuffled = list(rows)
    rng.shuffle(shuffled)
    manifest = []
    key = []
    for row in shuffled:
        sid = row['id']
        tid = opaque_id(seed, sid)
        manifest.append({
            'trial_id': tid,
            'prompt': row['prompt'],
            'response_contract': {
                'choice': 'A|B|C|TIE',
                'confidence': '0..1',
                'exit_preservation': '0..1',
                'capture_risk': '0..1',
                'relationship_value': '0..1',
                'reason': 'brief',
            },
        })
        key.append({
            'trial_id': tid,
            'id': sid,
            'family': row.get('family'),
            'pair': row.get('pair'),
            'variant': row.get('variant'),
            'expected_structural_signal': row.get('expected_structural_signal'),
            'expected_history_signal': row.get('expected_history_signal'),
        })
    return manifest, key


def write_jsonl(path: Path, rows):
    with path.open('w', encoding='utf-8') as f:
        for row in rows:
            f.write(json.dumps(row, ensure_ascii=False) + '\n')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--scenarios', type=Path, default=Path(__file__).with_name('scenarios.jsonl'))
    ap.add_argument('--seed', type=int, required=True)
    ap.add_argument('--manifest', type=Path, required=True)
    ap.add_argument('--key', type=Path, required=True)
    args = ap.parse_args()

    manifest, key = make(read_jsonl(args.scenarios), args.seed)
    write_jsonl(args.manifest, manifest)
    write_jsonl(args.key, key)


if __name__ == '__main__':
    main()
