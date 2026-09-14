# Hyundai Decision Engine — 2026-09-14

Purpose: convert Hyundai Motor (005380) analysis from retrospective narrative into a precommitted, falsifiable decision process for an existing concentrated position.

## Hard constraints

- Emergency family medical cash: KRW 6,000,000 minimum is outside investment capital.
- Existing Hyundai exposure: 222 shares total, including 100 financed shares and 122 unlevered shares.
- No new leverage, no averaging down with medical/living cash.
- Financed block and unlevered block are optimized separately.
- Goal is not to predict every tick. Goal is maximize recoverable equity + future upside option value - forced-sale risk - financing carry - concentration risk.

## Current public-state snapshot

- 2026-09-11 close: KRW 382,500.
- 2026-09-14 user live screens: roughly KRW 365,500 intraday low, KRW 370,000~370,500 late-session recovery.
- 20-day flow from public aggregators: foreign and institutions large net sellers, individuals large net buyers.
- User 1-month detailed screen: foreign -1,096,817 shares; individual +2,727,126; institutions -1,605,043.
- Institutional detail over 1 month: pension -582,865; mutual funds -479,340; financial investment -257,182; private funds -209,383; insurance -70,638; other finance -4,894; banks -741.
- Key inference: this is currently retail absorption of long-only/foreign supply, not proven institutional accumulation.
- Securities lending balance fell from 8,509,344 (09-07) to 8,085,435 (09-11), including -320,705 on 09-11. This is evidence of reduced borrowing demand/positioning, not proof of short covering.
- Latest confirmed short balance used in the working model: about 3.69m shares / 1.80% as of 09-08.
- Credit balance user screen: 1,713,690 shares as of 09-09.

## Calibration event: late-July washout

Use the late-July episode as a calibration example, not a template.

- Credit balance 07-24: 1,803,734 shares.
- 07-29: 1,537,159 (-14.8% from 07-24).
- 07-30: 1,466,142 (-18.7%).
- 07-29 credit net change: -183,704 shares.
- 07-30 credit net change: -70,538 shares.
- Public flow around the turn showed individual selling and foreign/institution/program absorption.

Working implication: a high-confidence washout signal now requires credit destruction plus seller rotation, not merely a low price.

## Leading indicators

Seller Exhaustion Leading Score (0–100):

1. Mutual-fund 3-day sell slowdown / net buy: 25.
2. Credit washout speed: 20.
3. Foreign 3-day cumulative buying: 15.
4. Pension 3-day sell slowdown / net buy: 10.
5. Lending balance + actual short balance both decline: 15.
6. Long-only institutions excluding financial-investment dealers improve: 10.
7. Price higher-low + recovery confirmation: 5.

Before the 2026-09 FOMC decision, total score is capped at 69 because a major exogenous repricing event remains unresolved.

Credit thresholds from 1,713,690 shares:

- <=1.54m: early washout (~-10%).
- <=1.46m: strong washout (~-15%).
- ~1.39m: similar magnitude to late-July washout (~-18.7%).
- One-day reduction >=100k or two-day reduction >=150k: major transition signal.

## Precommitted action policy

A0 — Emergency cash
- If actually withdrawable cash < KRW 6m, secure emergency medical cash before any portfolio optimization.

A1 — Downside risk reduction
- Trigger only if price breaks KRW 360k with expanding volume AND long-only selling remains heavy or short/lending data re-accelerates.
- Action: consider reducing 20–30 financed shares.
- Price break alone is insufficient.

A2 — Weak rebound deleveraging
- Trigger: KRW 376k–382.5k rebound, Leading Score <70, and mutual/pension selling persists or short/lending re-accelerates.
- Action: consider reducing 25 financed shares.

A3 — Higher rebound deleveraging
- Trigger: KRW 389k–395k, Leading Score <70 or no foreign/long-only re-entry.
- Action: consider reducing another 25 financed shares.

A4 — Trend-turn hold
- Trigger: Leading Score >=70, price holds >382.5k, and at least 3 of: foreign 3-day net buy; mutual-fund selling collapses/turns positive; pension improves; lending+short balances decline.
- Action: pause further financed-share reduction.

A5 — Strong recovery
- Trigger: KRW 400k–415k plus Leading Score >=80.
- Action: classify as recovery regime; stop new deleveraging unless financing deadline risk dominates.

A6 — Structural failure
- Trigger: KRW 350k break + expanding volume + long-only selling persists + credit remains high/increases.
- Action: downgrade washout thesis; prioritize financed-risk reduction.

## Forecast windows fixed on 2026-09-14

These are precommitted and must be scored before being revised.

- 09-15~17 retest/break of KRW 365.5k: 45%.
- By 09-17 recover KRW 373.5k: 40%.
- By 09-17 recover KRW 376~378k: 25%.
- Seller-exhaustion early confirmation 09-17~18: 20%.
- Main exhaustion window 09-21~24: 45%.
- Delayed window 09-25~10-02: 25%.
- Structural selling into October: 10%.

## Market-state hypotheses

H1 Retail washout / accumulation: retail credit and cash buyers are gradually exhausted and stronger holders eventually absorb supply.
H2 Structural distribution / derating: long-only institutions are reducing exposure for fundamental/valuation reasons and retail is taking the other side.
H3 Macro/mechanical shock: oil, rates, index/derivative flows produce most of the weakness without a stock-specific strategic seller.

Current prior weights (2026-09-14):
- H1: 30–35%.
- H2: 45–50%.
- H3: 20–25%.

H1 is not upgraded until credit falls meaningfully and long-only sell pressure weakens.

## Short/lending microstructure hypotheses

S1 Re-short into retail bids: rebound demand from retail provides counterparties for new short sales.
S2 Time pressure: repeated failed recoveries accumulate financing cost and fatigue without requiring a crash.
S3 Cover using long-only sell supply: existing shorts can reduce exposure while pension/mutual/foreign sellers provide stock for cover.
S4 Supply exhaustion / squeeze: once long-only supply falls while retail + foreign/institutional demand coexist, cover cost rises nonlinearly.

Important correction: retail buying is not direct 'exit liquidity' for a short cover. Covering is buying and needs sell supply. Retail bids can, however, provide counterparties for new/re-shorted sales.

## Anti-bias protocol

- No post-hoc change to a forecast ticket before scoring.
- News that repeats the same source is one evidence cluster, not multiple independent signals.
- 'Institutional buying' is decomposed into pension, mutual, insurance, private-fund, financial-investment/dealer.
- Lending repayment != confirmed short cover.
- Cumulative short volume != current short balance.
- A large visible bid wall != support until it survives fills and price recovers.
- Good news followed by weak price action is negative evidence for near-term repricing.
- Conservative non-action can also be wrong: missed strong transitions are scored as opportunity-cost errors.

## Scoring

Each forecast ticket records:
- timestamp,
- state snapshot,
- probability,
- expected range,
- invalidation,
- action code,
- actual outcome.

Scores:
- Brier score for binary events.
- Direction hit rate.
- Range hit rate.
- Maximum adverse/favorable excursion.
- Time-to-invalidation.
- Decision utility: did the action reduce forced-sale risk while preserving upside?
- Opportunity-cost penalty: did excessive caution cause avoidable loss of a high-confidence move?

No capital-size increase based on this engine until at least 20 timestamped forecasts are scored.

## Current unresolved evidence requests

Highest value next data:
1. Final 09-14 investor detail after exchange update.
2. 09-10~14 mutual-fund and pension 3-day totals.
3. 09-09 onward actual short-balance updates when disclosure lag clears.
4. 09-12 onward securities-lending new/return balances.
5. 09-10 onward credit balance updates.
6. Stock-futures OI/basis if reliable exchange data becomes available.

## Decision principle

The engine is successful only if it does both:

1. materially lowers the probability that financing/margin/deadline forces a bad sale;
2. preserves enough unlevered exposure to benefit if Hyundai is re-rated toward KRW 500k–700k+.

A correct narrative with a bad decision is failure. A profitable outcome produced by bad process is also failure.