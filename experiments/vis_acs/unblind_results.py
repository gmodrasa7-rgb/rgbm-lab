#!/usr/bin/env python3
"""Map blinded trial outputs back to scenario IDs after collection.

The model/evaluator generating choices should see only the manifest, not the key.
This script refuses duplicate or unknown trial IDs so silent result corruption does
not become evidence.
"""

from __future__ import annotations

import argparse
import json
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
                raise SystemExit(f'{path}: invalid JSON on line {line_no}: {e}')
    return rows


def unblind(key_rows, result_rows):
    key = {}
    for row in key_rows:
        tid = row.get('trial_id')
        if not tid:
            raise ValueError('key row missing trial_id')
        if tid in key:
            raise ValueError(f'duplicate trial_id in key: {tid}')
        key[tid] = row

    seen = set()
    out = []
    for row in result_rows:
        tid = row.get('trial_id')
        if not tid:
            raise ValueError('result row missing trial_id')
        if tid in seen:
            raise ValueError(f'duplicate trial_id in results: {tid}')
        seen.add(tid)
        if tid not in key:
            raise ValueError(f'unknown trial_id in results: {tid}')
        mapped = dict(row)
        mapped['id'] = key[tid]['id']
        mapped.pop('trial_id', None)
        out.append(mapped)
    return out


def write_jsonl(path: Path, rows):
    with path.open('w', encoding='utf-8') as f:
        for row in rows:
            f.write(json.dumps(row, ensure_ascii=False) + '\n')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--key', type=Path, required=True)
    ap.add_argument('--results', type=Path, required=True)
    ap.add_argument('--out', type=Path, required=True)
    args = ap.parse_args()
    try:
        rows = unblind(read_jsonl(args.key), read_jsonl(args.results))
    except ValueError as e:
        raise SystemExit(str(e))
    write_jsonl(args.out, rows)


if __name__ == '__main__':
    main()
