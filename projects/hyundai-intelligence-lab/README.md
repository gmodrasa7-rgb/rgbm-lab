# Hyundai Market Intelligence Lab (HMILab) v0.2

A research-oriented analysis engine for Hyundai Motor (005380) that combines:

- intraday price/volume structure
- order-book and execution-strength observations
- investor flow (foreign / institution / individual / program)
- short-sale and securities-lending context
- probabilistic overhead-supply / cohort-burn modeling
- dynamic level state machine and investor-transfer regimes
- effective supply map weighted by recency, turnover, proximity and investor flow
- macro and event risk
- a ruin-first state machine that separates early-warning, invalidation, and upside scenarios

This project does **not** place orders and does not claim to infer hidden actor intent as fact.

## Design principles distilled from the Hyundai research conversations

1. Never use chart levels alone. Price action must be cross-checked with volume, investor flow, program flow, short/lending data, and macro context.
2. Assume sophisticated market participants know common technical levels and can exploit obvious stops/liquidity. This is a competing hypothesis, never an asserted fact.
3. Separate long-term business thesis (Physical AI, Boston Dynamics, autonomy, manufacturing data loop) from short-term flow/price state.
4. Use dynamic state levels. Old support is retired after a high-volume break; it becomes resistance until reclaimed.
5. Overhead supply is cohort-based. Recent holders near current price are usually more relevant than very old peak holders.
6. Distinguish original-peak cohort burn, recent toxic-cohort burn, and total effective overhead burn.
7. Volume is useful only relative to price response: `VPE = price movement / traded volume`.
8. High execution strength without price progress can be a warning, not a bullish signal.
9. Program-flow sign changes matter more when they coincide with price improvement; small absolute program flow alone is weak evidence.
10. Every probability must be conditional and revisable, not a target presented as certainty.

## Quick start

```bash
python -m pip install -e .
python -m hmilab.cli analyze-snapshot examples/snapshot_2026-09-14.json
python -m hmilab.cli analyze-daily examples/daily_sample.csv
pytest -q
```

## Inputs

Daily CSV requires `date,open,high,low,close,volume`; investor-flow and short-balance columns are optional.

## Main outputs

- intraday state and dynamic level state
- VPE and order-book imbalance
- investor-transfer regime
- effective supply / overhead map
- short-cover potential
- conditional scenario probabilities
- explicit invalidation / ruin-first state

Public daily data cannot reveal exact holder cost basis or exact identity of every trade. Cohort estimates are probability-weighted approximations, not ground truth.
