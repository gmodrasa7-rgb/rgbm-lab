# Legacy Branch Policy — 2026-09-18

Status: active governance rule

The following branch families are **provenance only** and are not active sources of truth:

## Funding legacy
- `funding`
- `split/funding-ops`
- `p1-funding-execution-2026-09-15`
- `pure-node-fundraising-v0`

Canonical destination: `gmodrasa7-rgb/funding`.

## Stock / Hyundai legacy
- `split/hyundai-analysis`
- `project/hyundai-edge-v0.01`
- `project/hyundai-intelligence-lab`

Canonical destination: `gmodrasa7-rgb/Hyundai-`.

## Pre-split archive
- `archive/pre-domain-split-2026-09-18`

This exists for provenance and recovery only.

## Rule for agents and humans

Do not:
- resume operational work on a legacy branch;
- merge a legacy funding/stock branch into `main`;
- treat a newer commit on a legacy branch as canonical merely because its timestamp is newer.

If historical material from a legacy branch becomes relevant:
1. identify the exact commit;
2. extract only the domain-appropriate content;
3. migrate it to the dedicated canonical repository;
4. preserve the provenance pointer;
5. do not rewrite the original history.

Branch deletion is not required for correctness; explicit non-canonical status plus CI boundary enforcement is the active safeguard.
