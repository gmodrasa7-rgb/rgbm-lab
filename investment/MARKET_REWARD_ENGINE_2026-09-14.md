# Market Reward Engine — 2026-09-14

## Purpose

Use public-equity forecasting as a fast-feedback motivation loop for research progress without making basic living needs depend on leveraged trading.

The reward variable is **forecast quality first, money second**.

## Separation rule

- Existing Hyundai Motor credit/margin exposure is a separate risk problem.
- New reward trades must not add leverage.
- Living-expense capital is excluded.
- A forecast can be scored even when no real-money trade is placed.
- Position size only increases after a rolling record shows real predictive value.

## Research -> Market feedback loop

For each material RGBM/research milestone:
1. choose one liquid public equity or existing position;
2. timestamp a forecast before the outcome;
3. record horizon, probability, target region, invalidation and catalysts;
4. score direction, calibration and realized return afterward;
5. update the model and only then consider increasing real-money exposure.

Do not reward confidence, document count, or narrative coherence. Reward calibration and falsifiable predictions.

## Forecast Ticket H001 — Hyundai Motor (005380)

**Forecast timestamp:** 2026-09-14 12:57 KST

**Verified baseline used:** 2026-09-11 close KRW 382,500; recent low region KRW 376,000–378,000; first recovery region KRW 389,000–395,000. If the live 2026-09-14 price is already more than 3% away from this baseline when evaluated, re-anchor rather than pretending the stale baseline was live.

### Current structure

- recent correction from KRW 421,000 on 2026-08-25 to KRW 382,500 on 2026-09-11;
- KRW 376,000–378,000 is the first important downside defense zone from recent trading;
- KRW 389,000–395,000 is the first meaningful recovery/supply zone;
- KRW 400,500–408,000 is the second recovery region;
- KRW 414,000–421,000 is the next overhead supply region.

### Fresh fundamental/narrative catalysts

- Hyundai Motor Group announced on 2026-09-13 that its autonomous-driving Data Flywheel had entered full operation.
- HMG Tech Talent Forum 2026 is scheduled for 2026-09-17–18 with a focus on Physical AI and robotics.
- 2026 CEO Investor Day already formalized manufacturing-AI robotics commercialization, including RMAC scaling and planned Atlas deployment at HMGMA from 2028.

These are real catalysts but should not be assumed to produce price gains; the market may already discount them.

### One-week scenario — through 2026-09-18

- **Bull 30%:** closes/holds above KRW 395,000 and trades into KRW 400,000–415,000.
- **Base 45%:** remains mostly in KRW 376,000–395,000 consolidation.
- **Bear 25%:** loses KRW 376,000 and explores roughly KRW 360,000–375,000.

**Key update trigger:** sustained reclaim of KRW 395,000 with materially stronger volume raises the bull branch. A clean loss of KRW 376,000 raises the bear branch.

### One-month scenario

- **Bull 25%:** KRW 430,000–460,000.
- **Base 50%:** KRW 380,000–430,000.
- **Bear 25%:** KRW 340,000–380,000.

### Three-month 450k test

Model estimate from the current state:
- probability of **touching KRW 450,000 at least once within ~3 months:** ~45%;
- probability of **ending the horizon above KRW 450,000:** ~30%.

These are research probabilities, not market-implied probabilities and not guarantees.

### Kill / revision conditions

Revise the bullish branch downward if:
- KRW 376,000 breaks on expanding volume and fails to recover;
- institutional/foreign selling broadens together for several sessions;
- robotics/autonomy announcements fail to translate into measurable commercialization evidence;
- auto earnings/margins deteriorate enough to dominate the Physical-AI rerating narrative.

Revise upward if:
- KRW 395,000 and then KRW 408,000 are reclaimed with stronger participation;
- foreign/institutional flow turns persistently positive;
- Hyundai discloses measurable orders, deployment economics, production scale or revenue linkage for robotics/autonomy.

## Alternative candidate A001 — Samsung Electronics (005930)

Research candidate, not a final trade recommendation.

Why it currently deserves comparison with Hyundai:
- HBM4 mix and estimated mixed yield have improved;
- LS Securities raised its target from KRW 400,000 to KRW 450,000 on 2026-08-31;
- the same report lowered SK Hynix's target because Samsung's HBM4 progress could normalize supplier competition.

This creates a different asymmetry from Hyundai: **HBM catch-up / valuation-discount compression** rather than Physical-AI conglomerate rerating.

For new unlevered reward capital, Samsung currently deserves deeper work before adding more Hyundai concentration or chasing SK Hynix after a large run.

## Scoring

For every ticket record:
- Brier score for binary probability calls;
- interval hit/miss;
- maximum adverse excursion;
- maximum favorable excursion;
- return versus KOSPI / relevant benchmark;
- whether the original invalidation rule fired before the outcome.

Only after at least 20 timestamped forecasts should real-money sizing be increased based on forecast performance.
