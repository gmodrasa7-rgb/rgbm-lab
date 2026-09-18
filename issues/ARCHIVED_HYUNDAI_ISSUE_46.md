# Archived Hyundai issue

This issue was removed from the RGBM research issue tracker on 2026-09-18 as part of domain separation and preserved for migration to a dedicated Hyundai analysis repository.

## Issue #46 — Hyundai Edge Cycle 004: bitemporal revisions + deterministic scoring

Original: https://github.com/gmodrasa7-rgb/rgbm-lab/issues/46

Generated directly from the recursive review in `projects/hyundai-edge-engine-v001/docs/RECURSIVE_CYCLE_003.md`.

## Priority 1 — bitemporal revision lineage

Current `available_at` prevents simple look-ahead, but upstream data can later be revised. Add revision lineage so a backtest sees the exact version that existed at prediction time.

Acceptance criteria:
- add revision/supersession fields or a valid-time + system-time model;
- query helper returns the version actually known at an `as_of` timestamp;
- revised short/lending/ETF data cannot overwrite the historically visible value;
- regression test demonstrates an initial value, later revision, and correct historical reconstruction.

## Priority 2 — deterministic outcome scoring

Current direction/range/timing scores are bounded but evaluator-supplied. Replace subjective grading with structured prediction fields and deterministic scoring.

Acceptance criteria:
- define structured direction/path/range/time targets;
- calculate direction, range and timing scores from realized price path automatically;
- preserve raw realized path inputs and scoring version;
- no human-provided score required for normal evaluation;
- adversarial tests for near-miss, wrong-direction and invalidation cases.

## Secondary findings
- enforce normalization-version compatibility for `_z` features;
- archive high-value source snapshots where licensing permits, not only payload hashes;
- source adapters must own publication-latency rules for KRX/NXT, short balances, lending, ETF PDFs and news;
- calibration/Brier evaluation begins only after enough out-of-sample ledger rows exist.

Gate: do not call v0.01 probabilities calibrated until this issue's scoring work and sufficient out-of-sample data are complete.
