# Hyundai Edge Engine v0.01

A falsifiable market-research subsystem for Hyundai Motor (005380). This line turns accumulated Hyundai analysis — including wrong calls — into code, a SQLite evidence database, edge-case rules, hidden-state inference, point-in-time provenance and a locked prediction ledger.

## Why this exists

The target is not post-hoc commentary. Each forecast must choose a dominant path, fix its invalidation before the outcome, and later record what was wrong. Hidden intent is never treated as fact; the engine reconstructs constraints and inventory from observable footprints.

## Architecture

- `schema.py` — SQLite evidence / prediction / forced-flow / short-inventory database and immutability triggers
- `features.py` — signed sell efficiency, absorption, VPE, flow deceleration, relative strength
- `inference.py` — latent-state support ranking with contradiction and evidence-mass checks
- `point_in_time.py` — event/effective time vs information-availability time, temporal semantics, evidence hashing and look-ahead prevention
- `ledger.py` — immutable ex-ante prediction + atomically sealed evidence + append-only outcome/corrections
- `edge_cases.py` — failures we have already encountered
- `data/seed_2026_09_hyundai.jsonl` — initial correct/wrong lesson registry
- `docs/MODEL_V0.01.md` — research protocol and next modules
- `docs/RECURSIVE_CYCLE_001.md` / `002.md` — adversarial self-test reports

## Quick start

```bash
# Standard environment
python -m pip install -e .

# Offline/container environment with setuptools already present
python -m pip install -e . --no-build-isolation

hyundai-edge init-db ./hyundai_edge.db
hyundai-edge flow-window \
  --price-start 365000 --price-end 361000 \
  --program-start -92356 --program-end -98008 --minutes 42
pytest -q
```

The known 2026-09-16 example yields roughly **+708 KRW of adverse price movement per additional 1,000 program-net-sell shares**. Because this metric is signed, a price rise under additional program selling produces a negative value instead of being misclassified as strong sell efficiency.

## Temporal semantics

Point-in-time data is no longer forced into one timestamp ordering:

- `realized` — information observed after or at the event, such as an executed price or officially reported balance.
- `scheduled` — information may be known before its effective event, such as an ETF deletion/rebalance announced days before execution.
- `reference` — static/reference information whose effective and publication ordering is not a realized-trade constraint.

Historical forecasts may use only records whose `available_at` was known by forecast creation time. Scheduled future constraints are therefore permitted when genuinely announced in advance.

## Non-negotiable rules

1. Same-feed deltas only; never mix KRX-only cumulative volume with integrated KRX+NXT totals.
2. Short turnover is not short inventory.
3. ETF/index forced flow is not discretionary institutional conviction.
4. A displayed wall is not proof of spoofing or actor identity.
5. News causality requires immediate event-window evidence and controls.
6. Forecast rows, evidence sets and outcomes are append-only/immutable; corrections are separate records.
7. Historical backtests may use only observations whose `available_at` was at or before prediction creation time.
8. Scheduled constraints can legitimately be known before their future effective `ts`; temporal semantics must be explicit.
9. Inference scores in v0.01 are **uncalibrated support scores**, not probabilities.
10. A miss changes the error model; it does not rewrite the old forecast.

## Current recursive-improvement state

- baseline suite: 4 tests
- cycle 001 after adversarial fixes: 10 tests
- cycle 002: 15 tests
- cycle 003 local suite: **18 tests passed**
- local editable install in an offline runtime succeeds with `--no-build-isolation`
- GitHub Actions regression + CLI smoke workflow is enabled on this branch/PR

## Status

**Research line: v0.01-r3 / package version 0.0.1.** No order execution. Not yet backtest-calibrated and not a claim of privileged/private market information.
