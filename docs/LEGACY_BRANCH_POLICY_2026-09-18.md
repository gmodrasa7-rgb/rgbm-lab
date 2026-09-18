# Legacy Branch Policy — 2026-09-18

Status: active governance rule

Historical non-research operational branches are provenance only and are not active sources of truth.

## Pre-split archive

`archive/pre-domain-split-2026-09-18` exists for provenance and recovery only.

## Rule for agents and humans

Do not:
- resume operational work on a legacy non-research branch;
- merge a non-research legacy branch into `main`;
- treat a newer commit on a legacy branch as canonical merely because its timestamp is newer.

If historical material becomes research-relevant:
1. identify the exact commit;
2. extract only the research-appropriate abstraction;
3. keep private operational material in its dedicated private source;
4. preserve a research-safe provenance pointer when needed;
5. do not silently rewrite scientific history.

Branch deletion is not required for correctness; explicit non-canonical status plus full-tree CI boundary enforcement is the active safeguard.
