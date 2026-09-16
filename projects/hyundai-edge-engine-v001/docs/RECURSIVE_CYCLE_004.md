# Recursive Improvement Cycle 004 — v0.01-r3 → v0.01-r4

Date: 2026-09-16

## Input from Cycle 003

Cycle 003 identified two weaknesses that can corrupt the learning loop itself:

1. revised upstream data could overwrite the historical value that was actually known at prediction time;
2. outcome scores were still supplied by an evaluator rather than derived from realized price paths.

Cycle 004 attacked both.

## R401 — append-only revision lineage

A new `observation_revisions` side table records revision group, sequence, and superseded observation ID without rewriting the original observation payload.

The important design decision is that lineage metadata does **not** require mutating the original observation. Direct UPDATE/DELETE of observations is blocked by SQLite triggers. Corrections are new observation rows plus append-only lineage edges.

Historical queries can therefore reconstruct:

- the original value before a correction became public;
- the revised value after its later `available_at` timestamp;
- the exact revision chain without branching.

This turns point-in-time data into a primitive bitemporal model: event time is preserved in the observation, knowledge/system evolution is represented by successive availability times and revision edges.

## R402 — deterministic forecast contract

`PredictionSpec` can now seal a machine-readable scoring contract inside the immutable evidence snapshot:

- reference price;
- expected direction (`up`, `down`, `range`);
- target low/high;
- scoring version.

The original narrative dominant path remains for human inspection, but scoring no longer needs to infer intent from prose.

## R403 — deterministic realized-path scoring

A new scorer consumes timestamped realized prices and calculates, without human-entered scores:

- direction progress;
- target-range hit/proximity;
- timing of first target hit;
- price-based invalidation;
- overall score;
- automatic error class.

Stored deterministic outcomes are append-only and include the raw realized path plus scoring-version identifier.

## Failure found by CI

The first Cycle 004 CI run was **not green**.

Regression result: **1 failed, 22 passed**.

The failing case had an explicit upside target beginning at 362,000 from a 360,000 reference. The realized path reached 362,500, but direction score was only `0.6944` instead of `1.0`.

### Root cause

The scoring formula used a generic 1% fallback move (3,600 KRW at a 360,000 reference) as a minimum denominator even when an explicit 2,000 KRW target distance existed. In other words, a convenience normalization silently overrode the ex-ante forecast contract.

This was not a test bug. The test exposed a model-definition bug.

### Fix

When an explicit directional target exists, its actual distance from reference is now the denominator. The generic fallback is used only when no valid explicit directional target exists.

For range forecasts, a close inside the target band now receives full directional/range-state credit; outside-band credit decays by fixed distance rules.

## Retest

GitHub Actions run `35062830379` completed successfully after the correction.

The workflow passed:

- environment setup;
- editable install;
- full regression suite;
- CLI smoke test.

The suite now contains the original invariants plus Cycle 004 tests for:

- historical reconstruction before/after a published revision;
- no branching revision chains;
- immutable source observations;
- target-hit deterministic scoring;
- wrong-direction scoring;
- price-invalidation detection;
- append-only deterministic outcomes.

## New reasoning lesson

**A generic normalization must never override an explicit ex-ante contract.**

This generalizes beyond scoring. If the model says a specific ETF rebalance size, support level, short-inventory threshold, or event window matters, later convenience transforms must not silently replace that scale.

The first CI failure was valuable because it showed that even a deterministic scorer can encode evaluator bias indirectly through its denominator.

## Weaknesses exposed by r4

### W401 — revision insertion is not yet one indivisible transaction
`add_revision` first inserts the revised observation and then appends lineage metadata. An unexpected lineage insertion failure could leave an orphan corrected observation. The operation should become atomic at a lower level.

### W402 — deterministic does not mean economically correct
The current scoring weights (40% direction, 40% target range, 20% timing) are fixed and auditable, but not empirically justified. They must eventually be evaluated against decision utility and not treated as truth merely because they are reproducible.

### W403 — price-only invalidation is incomplete
Complex invalidations such as `program_net_sell < -110000 for N minutes` or cross-asset confirmation cannot yet be scored automatically from the realized evidence stream.

### W404 — normalization provenance remains unenforced
Inference still accepts features named like `_z` without proving which baseline window, universe, transform, and version produced them.

### W405 — source snapshots are hashed but not archived
A hash can prove a payload changed but cannot reproduce a deleted or silently rewritten source page.

### W406 — confidence is still not calibrated
The ledger has deterministic outcome scores, but `confidence=0.6` is still a model statement, not an empirical 60% frequency. Calibration must remain explicitly disabled until enough out-of-sample predictions accumulate.

### W407 — realized path provenance is weak
The deterministic scorer stores prices supplied to it, but those prices are not yet linked to sealed observation IDs/source hashes. A corrupted or cherry-picked realized path could contaminate evaluation.

## Gate

Cycle 004 passes the **revision-history + deterministic-scoring gate**, including an intentionally preserved failed CI attempt followed by a successful correction.

Next priority: **W404 + W407**. Enforce feature-normalization provenance and require deterministic evaluation paths to be built from sealed market observations rather than arbitrary caller-supplied prices.
