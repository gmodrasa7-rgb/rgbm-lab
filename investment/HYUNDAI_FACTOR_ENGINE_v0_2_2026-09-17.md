# Hyundai Factor Engine v0.2 — 2026-09-17

Status: additive upgrade to `HYUNDAI_DECISION_ENGINE_2026-09-14.md`.

## 1. Why v0.2 exists

The v0.1 decision engine is strong on capital defense, seller exhaustion, credit, lending, short-sale microstructure, and precommitted falsification. Its main blind spot is scope: it can correctly identify *who is selling* while still missing *why the market is changing the valuation function*.

v0.2 therefore does not replace the existing engine. It adds a slower, broader latent-state layer above it.

- Layer A — Capital defense / market microstructure: existing decision engine.
- Layer B — Fundamental and strategic factor state: this document + `engine/hyundai_factor_state.py`.
- Layer C — Forecast calibration: timestamped forecast tickets, Brier/range/direction scoring, and weekly falsification before any rule change.

A trade narrative is not a forecast. A forecast is not evidence. Evidence is not independent merely because multiple articles repeat it.

## 2. Nine latent factor clusters

### F1 Fundamentals
Revenue, operating margin, regional mix, ASP, incentives, warranty/recall cost, capex, FCF, ROIC, shareholder return, consensus revisions, valuation multiples.

### F2 Demand and production
Korea/US/Europe/India sales, retail vs wholesale, dealer inventory days, order backlog, hybrid/EV/ICE mix, factory utilization, strike/downtime, HMGMA/Pune/Georgia ramp, shipping and registration leading indicators.

### F3 AI and robotics
Boston Dynamics economics, Atlas unit output, external orders, internal fleet deployment, task cycle time, cost per useful hour, actuator/supply-chain capacity, capex, NVIDIA physical-AI integration, IPO/funding structure, value attribution to Hyundai Motor shareholders.

### F4 Autonomy and software
ADAS release milestones, internal-stack progress, Motional/Waymo/NVIDIA relationships, regulatory approval, fleet miles, intervention/disengagement evidence where comparable, OTA cadence, software hiring and release velocity.

### F5 Macro and policy
KRW/USD, oil, US/Korea rates, credit conditions, tariffs, tax credits, trade policy, emissions rules, Korea capital-market reform, geopolitical/logistics shocks.

### F6 Flows and microstructure
Foreign/institution/retail/program flow, institution subtype, credit balance, actual short balance, daily short volume, lending, futures OI/basis, options where reliable, relative strength, turnover, block flows, index/rebalance effects.

### F7 Governance and capital allocation
Board decisions, buybacks/cancellations, dividends, Hyundai/Mobis/Glovis/AutoEver ownership changes, Boston Dynamics ownership/value transfer, public Chung Euisun strategic meetings/travel, executive appointments, restructuring signals.

### F8 Competition and supply chain
Toyota hybrid economics, Tesla, BYD/Xiaomi/Chinese OEMs, GM/Ford, battery pricing, semiconductor/actuator constraints, supplier distress, model launch cadence, residual values, pricing power.

### F9 Positioning and expectations
Consensus revisions, target-price dispersion, media/narrative intensity, implied expectation versus actual delivery, event crowding, price response to good/bad news, gap between fundamental surprise and stock reaction.

## 3. Horizon-specific causality

One fixed factor weight across all horizons is prohibited.

- 1 day: microstructure, macro shock, positioning dominate.
- 5 days: microstructure remains important; demand/event surprise begins to matter.
- 21 days: fundamentals, production, strategic evidence gain weight.
- 63 days: fundamentals + AI/robotics + autonomy + governance dominate; daily flow is deliberately downweighted.

Reference implementation: `engine/hyundai_factor_state.py` uses 1/5/21/63-day weight maps and cluster-specific half-lives.

## 4. Evidence transformation

For every observation record:

`effective evidence = direction × confidence × source quality × surprise × (1-priced_in) × causal-distance penalty × freshness decay`

Mandatory fields:
- timestamp and timezone;
- source lineage / independence key;
- factor cluster;
- signed direction;
- confidence;
- surprise relative to prior expectation;
- estimated already-priced-in fraction;
- causal distance to Hyundai Motor equity cash flow or valuation;
- expected half-life;
- note describing what would falsify the interpretation.

### Independence rule
Ten articles quoting one company release are one evidence lineage, not ten observations. Multiple broker notes using the same monthly sales release are not fully independent either.

### Price-reaction rule
Good news + weak/negative relative price reaction increases the probability that the news was priced in, offset by a stronger negative latent factor, or lower-value than the market narrative assumed. Bad news + resilient relative price is symmetric positive evidence.

## 5. Separate value engines

Do not compress Hyundai into one P/E story. Maintain at least three conceptual value engines:

1. Core automotive cash-flow value.
2. Technology option value: robotics, physical AI, autonomy/software.
3. Holding/governance/capital-allocation transfer value or discount.

The market can rerate any one of these while the others deteriorate. This is the principal reason a pure sales/EPS model can fail during a robotics/AI repricing regime.

## 6. State hypotheses

Retain existing H1-H3 microstructure hypotheses and add structural valuation hypotheses:

- V1 Auto recovery: earnings/mix/production normalization drives rerating with little additional technology premium.
- V2 Technology-option expansion: robotics/AI/autonomy probability or value attribution rises faster than auto fundamentals.
- V3 Technology-option compression: commercialization, IPO, autonomy, or value-attribution expectations are pushed out/down.
- V4 Governance/capital-allocation rerating: shareholder return or group-structure change alters discount rate/value attribution.
- V5 Macro multiple shock: rates/oil/FX/policy dominate otherwise stable company evidence.

Posteriors must sum to 1 within each hypothesis family. Do not force one family to explain both microstructure and long-horizon value.

## 7. Forecast ticket standard

Every material forecast must freeze before the outcome window:

- timestamp;
- as-of price;
- 1d / 5d / 21d / 63d horizon;
- event probability or price range;
- latent factor state by F1-F9;
- top 3 independent evidence lineages;
- key missing data;
- what is believed priced in;
- invalidation;
- expected sign and magnitude class;
- actual outcome after window closes.

Score before rewriting:
- Brier score for binary events;
- direction hit rate;
- range hit rate;
- calibration by probability bucket;
- max favorable/adverse excursion;
- relative return versus KOSPI and relevant global auto basket;
- opportunity-cost error;
- decision-utility error.

No model-strength claim based on fewer than 20 scored timestamped forecasts. No new position-size permission is created by this upgrade.

## 8. Highest-value missing data hierarchy

Tier 1 — direct and frequent:
- KRX investor/program/short/lending/credit/futures data;
- Hyundai IR monthly sales, production and financial releases;
- DART filings and board/shareholder-return disclosures;
- KRW, rates, oil and relevant equity/futures benchmarks.

Tier 2 — operating leading indicators:
- US retail registrations and dealer inventory/incentives;
- HMGMA/plant ramp and production disruption evidence;
- export/shipping/registration proxies;
- model mix and residual-value trends.

Tier 3 — technology commercialization:
- Atlas production capacity and external customer contracts;
- internal deployment count and measurable productivity;
- NVIDIA/Waymo/Motional contractual or production milestones;
- autonomy software release/regulatory milestones;
- Boston Dynamics funding/IPO/value-attribution structure.

Tier 4 — weak/noisy proxies, never promoted alone:
- anonymous rumors;
- repeated unsourced media claims;
- social virality;
- one-off demo impressions without production/economic evidence.

## 9. Adversarial checks

Before upgrading a bullish or bearish state, ask:

1. Is the signal independent or copied?
2. Was it already expected?
3. Did price confirm or reject the narrative relative to market/sector?
4. Is the causal path to Hyundai Motor equity direct or merely thematic?
5. Does another factor explain the same price move better?
6. Is the time horizon matched to the evidence half-life?
7. Did the model fail in a similar historical regime?
8. Would the conclusion survive removal of the single strongest datum?
9. Are we confusing lending repayment, daily shorts, and actual short balance?
10. Are we protecting a prior thesis rather than scoring it?

## 10. Automation integration

The existing weekday close task remains the primary scheduled Hyundai workflow. Do not create a redundant Hyundai automation while the same function can be merged.

Daily workflow order:
1. score previously frozen near-term forecasts whose windows closed;
2. update F1-F9 with only new independent evidence;
3. update H1-H3 microstructure posteriors and V1-V5 valuation posteriors separately;
4. estimate priced-in level from expectation + relative price reaction;
5. produce horizon-separated 1d/5d/21d/63d state;
6. apply existing capital-defense constraints and action gates;
7. report only material state changes, fired invalidations, or forecast-calibration results.

Friday workflow additionally:
- compute forecast calibration/error decomposition;
- identify the three largest model errors of the week;
- attribute each error to missing factor, wrong sign, wrong magnitude, wrong horizon, duplicated evidence, stale evidence, or regime shift;
- change at most five rules/weights;
- preserve the old rule and reason for change so improvements remain falsifiable.

## 11. v0.2 acceptance criteria

The upgrade is useful only if, over scored forecasts, it beats the existing microstructure-only baseline on at least one of these without materially worsening the others:
- probability calibration;
- direction accuracy;
- range coverage;
- earlier regime-change detection;
- decision utility under financing constraints;
- reduced false positives from repeated news.

If it does not, the added complexity is rejected or simplified.
