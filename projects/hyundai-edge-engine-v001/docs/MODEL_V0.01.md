# Hyundai Edge Engine — Model v0.01

## Goal

Turn Hyundai Motor market analysis into a falsifiable research system that remembers both correct and incorrect calls. The engine does not try to "sound right" after the outcome. It stores an ex-ante dominant path, invalidation conditions, evidence state, and a separate ex-post outcome.

## Core state model

Observed data is separated from latent-state hypotheses.

**Observed:** price, volume, venue, program net flow, investor flow, short-sale turnover, borrow/lending, net short disclosure, single-stock futures, ETF constituents/AUM, order-book snapshots, macro and timestamped news.

**Latent hypotheses:** forced mechanical supply, new short build, short covering, absorption, bid-liquidity withdrawal, long liquidation, sector/group risk-off, immediate news causality.

The system never upgrades a latent hypothesis into actor identity without evidence.

## v0.01 edge functions

1. **Sell efficiency** — KRW price movement per additional 1,000 program-net-sell shares.
2. **Absorption score** — selling increases while price holds/rises.
3. **Forced-flow reconstruction** — ETF/index/rebalance estimates are stored separately from discretionary institutional flow.
4. **Short inventory reconstruction** — short turnover is not net short build; combine lending, net short disclosure, uptick exemptions and single-stock futures.
5. **Feed integrity** — KRX-only and integrated KRX+NXT cumulative totals are different measurement domains.
6. **Prediction ledger** — dominant path + horizon + target interval + fixed invalidation, locked before outcome.
7. **Error taxonomy** — every miss must change an assumption, feature weight, or data requirement.

## Error classes (initial)

- `causal_overattribution`: narrative/news credited without event-window evidence.
- `regime_change_underweighted`: prior regime persisted after evidence shifted.
- `feed_domain_mismatch`: incompatible venues/feeds mixed.
- `inventory_vs_turnover_confusion`: trading flow mistaken for outstanding position.
- `mechanical_vs_discretionary_confusion`: forced flow mistaken for directional conviction.
- `liquidity_withdrawal_missed`: price impact attributed to aggressive selling while bids vanished.
- `wall_identity_overreach`: displayed liquidity assigned to an actor without evidence.
- `post_hoc_rescue`: prediction redefined after outcome.

## Research loop

`collect -> normalize venue/time -> infer hidden state -> lock forecast -> observe -> score -> classify error -> revise model -> adversarial edge-case test`

A model version is promoted only when its out-of-sample prediction ledger improves without increasing ruin-relevant false confidence.

## Immediate next modules

- KRX/NXT normalized event store
- ETF PDF/AUM forced-flow estimator
- KRX short-sale uptick applied/exempt importer
- securities-lending new/return/balance importer
- single-stock futures OI/basis importer
- order-book wall lifecycle tracker (touch/refill/cancel)
- same-clock historical abnormal-volume comparator
- cross-sectional Hyundai/Kia/Mobis/KOSPI relative-flow model
