# Hyundai Edge Engine v0.01

A falsifiable market-research subsystem for Hyundai Motor (005380). This line turns accumulated Hyundai analysis — including wrong calls — into code, a SQLite evidence database, edge-case rules, hidden-state inference, point-in-time provenance, forced-flow reconstruction, short-inventory reconstruction and a locked prediction ledger.

## Why this exists

The target is not post-hoc commentary. Each forecast must choose a dominant path, fix its invalidation before the outcome, and later record what was wrong. Hidden intent is never treated as fact; the engine reconstructs constraints and inventory from observable footprints.

## Architecture

- `schema.py` — core SQLite evidence / prediction / market-flow schema and immutability triggers
- `features.py` — signed sell efficiency, absorption, VPE, flow deceleration, relative strength
- `inference.py` — latent-state support ranking with contradiction and evidence-mass checks
- `normalization.py` — immutable normalization definitions and provenance-enforced `_z` inference
- `point_in_time.py` — event/effective time vs information-availability time, temporal semantics, evidence hashing and look-ahead prevention
- `revisions.py` — append-only observation revision lineage / historical version reconstruction
- `ledger.py` — immutable ex-ante prediction + atomically sealed evidence + append-only outcome/corrections
- `scoring.py` — deterministic scoring plus sealed realized-path source observations
- `integrity.py` — research-integrity gate and promotion eligibility
- `forced_flow.py` — ETF/index mechanical flow constraint ranges, ADV pressure and completion bounds
- `short_reconstruction.py` — freshness-aware new-short / cover / hedge-like support reconstruction
- `runtime.py` — canonical provenance-aware research runtime
- `edge_cases.py` — failures we have already encountered
- `data/seed_2026_09_hyundai.jsonl` — initial correct/wrong lesson registry
- `docs/RECURSIVE_CYCLE_001.md` ... `007.md` — adversarial recursive-improvement reports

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

# Research-grade inference requires a DB plus JSON containing
# {"values": {...}, "normalization_versions": {...}}
hyundai-edge infer ./hyundai_edge.db ./features.json

# Exploratory bypass is explicitly marked unsafe
hyundai-edge infer-unsafe ./raw_features.json

# Fail on provenance / sealing violations
hyundai-edge integrity ./hyundai_edge.db

pytest -q
```

The known 2026-09-16 example yields roughly **+708 KRW of adverse price movement per additional 1,000 program-net-sell shares**. Because this metric is signed, a price rise under additional program selling produces a negative value instead of being misclassified as strong sell efficiency.

## Temporal semantics

Point-in-time data is not forced into one timestamp ordering:

- `realized` — information observed after or at the event, such as an executed price or officially reported balance.
- `scheduled` — information may be known before its effective event, such as an ETF deletion/rebalance announced days before execution.
- `reference` — static/reference information whose effective and publication ordering is not a realized-trade constraint.

The admissible information set is determined by **knowledge time**. Final evaluation is also point-in-time: outcome labels must have been available by the historical evaluation cutoff.

## Market-edge modules

### Forced-Flow Atlas v0

Turns AUM + constituent weight changes + execution uncertainty into low/mid/high mechanical notional and share constraints. Optional ADV scaling estimates how large the requirement is relative to normal liquidity. These are constraint ranges, never claims that every implied share printed in the open market.

### Short Inventory Reconstruction v0

Separates short trading activity from inventory. Lending balance/returns, reported net short, uptick exemptions and single-stock-futures signals are combined with explicit freshness decay. Outputs are **uncalibrated support states**, not probabilities.

## Non-negotiable rules

1. Same-feed deltas only; never mix KRX-only cumulative volume with integrated KRX+NXT totals.
2. Short turnover is not short inventory.
3. ETF/index forced flow is not discretionary institutional conviction.
4. A displayed wall is not proof of spoofing or actor identity.
5. News causality requires immediate event-window evidence and controls.
6. Forecast rows, evidence sets, observations and outcomes are append-only/immutable; revisions/corrections are separate records.
7. Prediction inputs may use only evidence known by prediction knowledge time.
8. Scheduled constraints can legitimately be known before their future effective timestamp.
9. Outcome labels may use only realized observations known by evaluation knowledge time.
10. Normalized `_z` features must name immutable baseline/universe/transform versions.
11. Inference and short-state scores are **uncalibrated support scores**, not probabilities.
12. A miss changes the error model; it does not rewrite the old forecast.

## Current recursive-improvement state

- baseline suite: 4 tests
- cycle 001: 10
- cycle 002: 15
- cycle 003: 18
- cycle 004: 23 after a deliberately preserved failing CI exposed a scoring-definition bug
- cycle 005: 29 after a failing CI exposed output-side look-ahead leakage
- cycle 006: 35
- cycle 007: **40 tests passed**
- GitHub Actions installation + regression suite + CLI smoke tests are green on the working branch/PR

## Status

**Research line: v0.01-r7 / package version 0.0.1.** No order execution. No empirical probability calibration yet. No claim of privileged/private market information. The current target is reproducible edge discovery from public/licensed footprints, especially forced constraints and inventory exhaustion.
