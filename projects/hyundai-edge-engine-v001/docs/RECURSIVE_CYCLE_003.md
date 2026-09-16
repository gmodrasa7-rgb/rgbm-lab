# Recursive Improvement Cycle 003 — v0.01-r2 → v0.01-r3

Date: 2026-09-16

## Why this cycle existed

Cycle 002's own report exposed a flaw in its point-in-time model: it assumed information could never be available before the event timestamp. That assumption rejects one of the most valuable market edge classes — **announced future constraints** such as ETF/index rebalances, scheduled corporate actions, known auction events and future effective rule changes.

The recursive rule was therefore applied literally: read the report, attack the report's strongest unresolved assumption, change the data model, then retest.

## Changes implemented

### R301 — temporal semantics are explicit
Every observation can now declare one of three meanings:

- `realized`: an event/measurement that cannot be known before it happens, such as a trade, close, or officially released realized balance;
- `scheduled`: a future effective event that may be announced before its event/effective timestamp, such as an ETF deletion effective September 15 but announced September 11;
- `reference`: static/reference information where event/publication ordering is not the same kind of realized constraint.

Only `realized` observations enforce `available_at >= ts`. `scheduled` data may legitimately have `available_at < ts`.

### R302 — point-in-time queries are based on knowledge, not event chronology
Historical evidence selection now orders/filters by `available_at`. This permits a September 12 model to know a September 15 ETF rebalance if it was actually announced on September 11, while still excluding a September 16 short-balance value that was not published until September 18.

### R303 — source payloads receive content hashes
Observations now store `payload_sha256`. JSON payloads are canonicalized by sorted keys before hashing, so irrelevant key ordering does not create a new identity. This creates the first reproducibility primitive for detecting changed upstream inputs.

### R304 — schema migrations preserve older v0.01 databases
`init_db` now adds `temporal_semantics` and `payload_sha256` when opening an older v0.01 database, rather than assuming only fresh databases will exist.

## Retest

The local adversarial suite increased from 15 to **18 tests**:

`PYTHONPATH=src pytest -q` → **18 passed**.

New regression tests prove:

1. a scheduled ETF-like constraint announced before its effective date is accepted and is visible to a point-in-time query before the effective date;
2. a realized observation is rejected if claimed to be known before its event;
3. semantically identical JSON with different key order receives the same payload hash.

GitHub Actions independently re-ran the branch after the r3 changes. **Run 35061663584 / run #18 completed successfully**: installation, the regression suite and the CLI smoke test all passed.

## What changed in the reasoning model

The important upgrade is conceptual, not merely schema-level:

**`event time != knowledge time != ingestion time`.**

For market prediction, the admissible information set is determined by **knowledge time**. Future events can be legitimate evidence if they were announced; past events can be illegitimate evidence if their data had not yet been published.

That distinction is central to reconstructing forced flows and avoids both forms of error:

- look-ahead leakage from delayed official data;
- accidental deletion of genuine edge from pre-announced future constraints.

## Recursive review: newly visible weaknesses

### W301 — bitemporal revisions are not yet modeled
`available_at` tells when a value first became known, but upstream data can later be revised. The engine needs `supersedes_observation_id` / revision lineage or a bitemporal valid-time + system-time model so a backtest sees the version that actually existed at the time.

### W302 — content hashing is not source archiving
A hash proves two payloads differ, but does not preserve the original source if a website later changes or disappears. High-value evidence needs immutable source snapshots or archived artifacts where licensing permits.

### W303 — normalization registry is still advisory
The database can name a normalization version, but inference does not yet reject `_z` features whose transform/window/universe is unknown or mismatched.

### W304 — outcome scoring remains partly subjective
Direction/range/timing scores still enter as evaluator-provided numbers. Recursive learning can be contaminated if the scorer unconsciously grades favored forecasts differently. The next scoring layer should derive metrics from structured forecast fields and realized paths automatically.

### W305 — predictive calibration still does not exist
The engine has strong audit invariants, not proven alpha. A large out-of-sample ledger is still required before support scores can be mapped to empirical probabilities or capital decisions.

### W306 — source-specific latency models are missing
KRX trade data, NXT data, short balances, securities lending, ETF PDFs and news each have different publication delays and revision rules. `available_at` must eventually be generated by source adapters, not manually trusted.

## Gate

Cycle 003 passes the **scheduled-information / point-in-time semantics gate** with 18 local tests and an independent successful GitHub Actions run. The next highest-value recursive target is **W301 + W304**: bitemporal revision lineage and deterministic outcome scoring. Those two changes protect the learning loop itself from contaminated history and evaluator bias.
