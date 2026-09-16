# Recursive Improvement Cycle 005 — v0.01-r4 → v0.01-r5

Date: 2026-09-16

## Input from Cycle 004

Cycle 004 left three integrity weaknesses with direct consequences for backtest honesty:

1. a revision could theoretically leave an orphan corrected observation if lineage insertion failed;
2. normalized `_z` features could still bypass provenance checks;
3. realized outcome paths could be supplied by a caller without proving which market observations produced them.

Cycle 005 attacked all three and then tried to break the new outcome-provenance layer.

## R501 — revision insertion is atomic

`add_observation` now supports `commit=False` for higher-level transactional operations. `add_revision` inserts the corrected observation and its append-only lineage edges inside one SQLite transaction.

An adversarial test deliberately creates a trigger that aborts the lineage insert. The expected result is strict rollback: no corrected observation and no partial lineage record remain.

This closes an important failure mode in which a value could exist in the database without a trustworthy temporal lineage.

## R502 — normalized feature provenance is enforced

A new `normalization.py` module creates immutable normalization definitions and requires every `_z` inference feature to identify its exact normalization version.

Each definition records:

- feature name;
- baseline window;
- comparison universe;
- transform definition;
- immutable version identifier.

A normalization version registered for `short_ratio_z` cannot be silently reused for `foreign_sell_z`.

`infer_with_provenance` also stores an append-only inference-run record containing feature JSON, normalization versions, model version, input SHA-256 and output JSON.

This changes normalized features from anonymous numbers into reproducible research objects.

## R503 — realized outcome paths are sealed to source observations

A deterministic outcome can now be constructed from exact observation IDs rather than arbitrary caller-supplied price points.

The evaluator validates:

- prediction symbol matches;
- metric is the requested realized-price metric;
- temporal semantics is `realized`;
- numeric values and content hashes exist;
- venue/feed is homogeneous by default;
- every event timestamp lies inside the prediction horizon.

The exact `(observation_id, payload_sha256)` set is sealed and hashed. This extends the same-feed rule to the evaluation target itself and prevents an apparently good forecast score from being manufactured by mixing incompatible KRX and KRX+NXT paths.

## Failure found by CI

The first Cycle 005 CI attempt failed: **1 failed, 27 passed**.

The adversarial test inserted an outcome observation whose event occurred inside the forecast horizon but whose `available_at` was in 2091. A historical evaluator at a 2090 cutoff incorrectly accepted it simply because the row already existed in the database.

### Root cause

Point-in-time discipline had been applied strongly to **model inputs**, but not symmetrically to **ground-truth labels**.

This is a subtle backtest leak: an evaluator can contaminate history using a later corrected/released label even when the prediction itself was created honestly.

### Fix

`store_deterministic_outcome_from_observations` now requires an explicit or current `evaluation_as_of` knowledge cutoff and enforces:

- final evaluation cannot occur before `horizon_end`;
- every outcome observation must have `available_at <= evaluation_as_of`;
- every outcome event must fall between prediction creation and horizon end;
- the evaluation cutoff itself is recorded with the sealed outcome evidence set.

A second adversarial test verifies that final scoring before the forecast horizon ends is rejected.

## Retest

GitHub Actions run `35063309935` completed successfully.

Final regression result: **29 passed in 0.98s**.

The same workflow also passed editable installation and the CLI smoke test. The smoke result for the known 2026-09-16 flow window remained approximately:

- signed sell efficiency: `+707.714 KRW / 1,000 additional program-net-sell shares`;
- absorption score: `0.0022357` for that specific falling-price window.

## New reasoning lesson

**Point-in-time integrity has two directions.**

It is not enough to ask, “Could the model know this input at prediction time?” A valid research system must also ask, “Was this exact outcome label available at the historical evaluation time?”

Otherwise revised short balances, corrected market data, changed ETF files or late official publications can leak future truth into the target variable even if the feature matrix is clean.

The stronger invariant is therefore:

`sealed inputs at prediction knowledge time + sealed outputs at evaluation knowledge time`.

## Weaknesses exposed by r5

### W501 — raw inference remains a bypass
`infer_with_provenance` enforces normalization definitions, but low-level `infer()` is still public and can accept `_z` values without registry validation. Research-grade execution needs a canonical integrity-gated runtime.

### W502 — unsafe caller-supplied outcome scoring remains available
`store_deterministic_outcome()` can still accept raw `RealizedPoint` objects. It is useful for unit tests and exploratory work but should be explicitly classified as low-trust/unsafe and excluded from promotion/calibration datasets.

### W503 — deterministic weights remain hypotheses
The 40/40/20 direction/range/timing weights are reproducible but not empirically justified. Determinism prevents evaluator drift; it does not prove economic utility.

### W504 — no research-integrity gate exists
The database needs one command that fails model promotion when it finds unsealed predictions, unsealed outcome labels, hash mismatches, normalization violations, premature finalization or other contamination.

### W505 — forced-flow reconstruction is still mostly conceptual
The database can store forced flows, but it does not yet estimate ETF/index forced notional, share count, ADV pressure or completion from structured inputs.

### W506 — short inventory reconstruction is still incomplete
Short turnover, borrow new/return, reported net short, uptick exemption and single-stock futures need a freshness-aware state model rather than isolated fields.

### W507 — source hashing is not source preservation
High-value source payloads can still disappear upstream. Hashing detects change but cannot reproduce vanished content.

### W508 — calibration remains disabled
No support score or confidence field should be called a probability until enough sealed, out-of-sample forecasts exist for reliability/Brier-style evaluation.

## Gate

Cycle 005 passes the **two-sided point-in-time provenance gate** with 29 regression tests and successful GitHub CI.

Next priority: build a **Research Integrity Gate** that eliminates bypasses, then use the stronger substrate for a real **Forced-Flow Atlas** and freshness-aware **Short Inventory Reconstruction**. Those modules move the project from audit infrastructure toward market edge discovery.
