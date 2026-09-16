# Hyundai Edge Engine v0.01

A falsifiable market-research subsystem for Hyundai Motor (005380). This is the fresh v0.01 line for turning accumulated Hyundai analysis — including wrong calls — into code, a SQLite evidence database, edge-case rules, hidden-state inference, and a locked prediction ledger.

## Why this exists

The target is not post-hoc commentary. Each forecast must choose a dominant path, fix its invalidation before the outcome, and later record what was wrong. Hidden intent is never treated as fact; the engine reconstructs constraints and inventory from observable footprints.

## Architecture

- `schema.py` — SQLite evidence / prediction / forced-flow / short-inventory database
- `features.py` — sell efficiency, absorption, VPE, flow deceleration, relative strength
- `inference.py` — latent-state ranking with contradiction checks
- `ledger.py` — immutable ex-ante prediction + separate outcome/postmortem
- `edge_cases.py` — failures we have already encountered
- `data/seed_2026_09_hyundai.jsonl` — initial correct/wrong lesson registry
- `docs/MODEL_V0.01.md` — research protocol and next modules

## Quick start

```bash
python -m pip install -e .
hyundai-edge init-db ./hyundai_edge.db
hyundai-edge flow-window \
  --price-start 365000 --price-end 361000 \
  --program-start -92356 --program-end -98008 --minutes 42
pytest -q
```

The known 2026-09-16 example yields roughly **708 KRW of price movement per additional 1,000 program-net-sell shares**, a clue that program selling alone was insufficient to explain the move and that other supply/liquidity mechanisms needed testing.

## Non-negotiable rules

1. Same-feed deltas only; never mix KRX-only cumulative volume with integrated KRX+NXT totals.
2. Short turnover is not short inventory.
3. ETF/index forced flow is not discretionary institutional conviction.
4. A displayed wall is not proof of spoofing or actor identity.
5. News causality requires immediate event-window evidence and controls.
6. The forecast row is locked. A miss creates an outcome + revision, not rewritten history.
7. Every probability is a testable model output, not a rhetorical shield.

## Status

**Research version: v0.01 / package version 0.0.1.** No order execution. No claim of privileged/private market information.
