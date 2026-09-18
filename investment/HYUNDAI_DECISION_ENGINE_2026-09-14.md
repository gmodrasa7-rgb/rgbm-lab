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
- 2026-09-14 user screens: roughly KRW 365,500 intraday low and KRW 370,000~370,500 late-session/after-market area.
- 1-month user screen after 09-14 update: foreign -1,058,298 shares; individual +2,775,194; institutions -1,637,755.
- 09-14 final/late investor screen: foreign +38,519; individual +48,068; institutions -87,712.
- 09-14 institutional detail: financial investment -14,094; mutual funds (general) -20,652; private funds -32,019; pension -21,061; insurance +219; other finance -31; banks -74. These sum to institution total -87,712.
- Key inference: foreign supply turned positive on 09-14, but domestic institutional selling remained broad and long-only-heavy. This is not yet seller exhaustion.
- 09-10~09-14 3-session foreign cumulative: +139,487 shares. Foreign flow is therefore an improving leading signal.
- 09-10~09-14 3-session mutual-fund cumulative: -85,914 shares. Mutual funds remain a major residual seller despite 09-14 selling slowing versus 09-11.
- 09-10~09-14 3-session pension cumulative: -62,806 shares. Pension selling is lower than the 09-10 spike but not yet neutral.
- Securities lending balance fell from 8,509,344 (09-07) to 8,085,435 (09-11), including -320,705 on 09-11. This is evidence of reduced borrowing demand/positioning, not proof of short covering.
- Latest confirmed short balance used in the working model: about 3.69m shares / 1.80% as of 09-08.
- Credit balance user screen: 1,713,690 shares as of 09-09.

## 2026-09-14 short-sale microstructure update

User screen for 09-14:
- short-sale volume: 117,730 shares;
- short-sale share of trading volume: 16.99%;
- average short-sale price: KRW 369,286.

Displayed daily short-sale data 09-03~09-14 imply a volume-weighted average short-sale price of roughly KRW 382.5k across the shown 592,889 shares. This is not a current short-balance cost basis because daily short volume can include different actors and positions, but it gives a useful cohort reference.

Interpretation:
- 09-14 had the highest displayed short-sale ratio in the shown recent sequence and short selling intensified into weakness.
- The 09-14 flow itself was initiated near the current price, so a move to 373.5/376/378k would pressure that day's marginal short cohort much faster than older shorts entered near the high-380s.
- This still does not imply a squeeze unless long-only sell supply also falls. New short activity and seller exhaustion must be modeled separately.

## Calibration event: late-July washout

Use the late-July episode as a calibration example, not a template.

- Credit balance 07-24: 1,803,734 shares.
- 07-29: 1,537,159 (-14.8% from 07-24).
- 07-30: 1,466,142 (-18.7%).
- 07-29 credit net change: -183,704 shares.
- 07-30: -70,538 shares.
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

Current post-09-14 evidence score estimate: approximately 35/100.
- Foreign 3-day flow is positive and earns full credit in that component.
- Mutual and pension selling remain materially negative.
- Long-only domestic selling worsened in aggregate on 09-14 versus 09-11.
- No current credit washout evidence is available beyond 09-09.
- Lending fell, but actual short balance has not yet been confirmed declining.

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

Current action state after 09-14 update: no A1–A6 market trigger has fired. A0 remains a separate cash constraint until actual withdrawable medical cash is confirmed.

## Forecast windows fixed on 2026-09-14

These are precommitted and must be scored before being revised.

- 09-15~17 retest/break of KRW 365.5k: 45%.
- By 09-17 recover KRW 373.5k: 40%.
- By 09-17 recover KRW 376~378k: 25%.
- Seller-exhaustion early confirmation 09-17~18: 20%.
- Main exhaustion window 09-21~24: 45%.
- Delayed window 09-25~10-02: 25%.
- Structural selling into October: 10%.

Do not rewrite these probabilities because of the final 09-14 flow. The final flow is the last state input before the ticket starts and is recorded above. Score the ticket against subsequent data first.

## Market-state hypotheses

H1 Retail washout / accumulation: retail credit and cash buyers are gradually exhausted and stronger holders eventually absorb supply.
H2 Structural distribution / derating: long-only institutions are reducing exposure for fundamental/valuation reasons and retail is taking the other side.
H3 Macro/mechanical shock: oil, rates, index/derivative flows produce most of the weakness without a stock-specific strategic seller.

Current posterior after final 09-14 flow:
- H1: 30%.
- H2: 50%.
- H3: 20%.

Why H2 stays highest: foreign buying improved, but every major domestic institutional bucket except insurance remained a net seller on 09-14, while credit washout has not yet been observed.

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
- Daily short-sale volume != net new short position.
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
1. 09-10 onward credit-balance updates: this is now the single highest-value missing state variable.
2. 09-09 onward actual short-balance updates when disclosure lag clears.
3. 09-12 onward securities-lending new/return balances.
4. 09-15 onward mutual-fund and pension 3-day totals.
5. Stock-futures OI/basis if reliable exchange data becomes available.

## Decision principle

The engine is successful only if it does both:

1. materially lowers the probability that financing/margin/deadline forces a bad sale;
2. preserves enough unlevered exposure to benefit if Hyundai is re-rated toward KRW 500k–700k+.

A correct narrative with a bad decision is failure. A profitable outcome produced by bad process is also failure.