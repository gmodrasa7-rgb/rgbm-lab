# Recursive Improvement Cycle 001 — v0.01 → v0.01-r1

Date: 2026-09-16

## Objective

Try to break the first implementation instead of merely confirming its happy-path tests. The rule for this cycle was: **a passing test suite is not evidence of model quality until adversarial tests attack its assumptions.**

## Test execution

1. `pip install -e .` could not complete in the isolated runtime because build isolation attempted to download `setuptools>=68` while network access was unavailable. This is a reproducibility/packaging weakness, not a market-model failure.
2. Running directly with `PYTHONPATH=src pytest -q` produced the original baseline result: **4 passed**.
3. An adversarial probe was then run against inference and ledger invariants.

## Failures found

### F001 — fake winner with zero evidence
`infer({})` returned every hypothesis at 0.5 and, because of deterministic dictionary ordering, ranked `forced_flow` first. A consumer could mistake an arbitrary tie for a model conclusion.

**Fix:** rankings now include only hypotheses above a support threshold and return `status=insufficient_evidence` when evidence is absent/too weak.

### F002 — completed forced flow stayed bullish as an active explanation
`forced_flow_known=1` and `forced_flow_completion=1` still yielded a high forced-flow score. The engine confused evidence that a mechanical flow existed with evidence that it remained active.

**Fix:** forced-flow support now decays with estimated completion and can fall below neutral after completion.

### F003 — the supposedly immutable prediction ledger was mutable
The application never edited prediction rows, but raw SQLite `UPDATE` successfully rewrote a locked dominant path. The anti-post-hoc principle existed only by convention.

**Fix:** SQLite triggers now abort UPDATE/DELETE of locked prediction rows.

### F004 — malformed forecasts were accepted
The database accepted an invalid horizon string, blank dominant path, empty invalidation/evidence, and `target_low > target_high`.

**Fix:** `PredictionSpec` receives pre-insert validation including timezone-aware ISO horizon and fixed invalidation/evidence.

### F005 — sell-efficiency destroyed directional information
The first implementation used `abs(price_delta)`. A stock rising despite additional program selling therefore looked like high selling efficiency instead of negative selling impact / contrary evidence.

**Fix:** sell efficiency is now signed. Positive = adverse price impact from increased net selling; negative = price rises despite increased program net selling.

### F006 — aggregate short-flow ambiguity was hidden
A constructed input could support both new short building and short covering. Different actors can do both simultaneously, so forcing one label is unsafe.

**Fix:** when both receive meaningful support, the engine emits an explicit aggregate-inventory ambiguity contradiction.

## Retest

The regression suite was expanded from 4 to 10 tests. After the first correction pass:

`PYTHONPATH=src pytest -q` → **10 passed**.

Covered invariants now include signed sell efficiency, no-evidence behavior, completed forced-flow decay, mixed short signals, database-level prediction immutability, forecast validation and outcome-score validation.

## What the cycle improved conceptually

The model moved from “calculate a plausible number” toward four harder invariants:

- **absence of evidence cannot produce a winner**;
- **historical existence of a flow is not current active inventory**;
- **forecasts cannot be repaired after the fact**;
- **directional information cannot be discarded by convenience transforms**.

## Unresolved weaknesses deliberately left for recursive review

1. **Look-ahead bias:** observations have event timestamp `ts` but no explicit `available_at`. Delayed data such as reported net short positions can accidentally leak future knowledge into historical forecasts.
2. **Outcome mutability:** prediction rows are protected, but outcome rows can still be changed/deleted directly; corrections are not append-only.
3. **Score semantics:** sigmoid outputs are hand-weighted support scores, not calibrated probabilities, but the interface does not make this impossible to misunderstand.
4. **Numeric robustness:** non-finite or extreme feature values are not rejected/clamped and could overflow or poison ranking.
5. **Build reproducibility:** editable installation depends on a build-isolation dependency fetch in an offline environment.
6. **Point-in-time source provenance:** evidence snapshots are JSON blobs; the engine does not yet prove every item was available before the prediction timestamp.
7. **Feature normalization contract:** `_z` fields imply normalization but the engine does not record baseline window, universe, or transformation version.

## Gate

Cycle 001 is a **partial pass**: code invariants improved and all 10 local regression tests pass, but the unresolved list is strong enough that v0.01-r1 must not be treated as backtest-safe or probability-calibrated.
