# Portfolio Snapshot — 2026-09-14

Source: user-supplied brokerage screenshots during the Market Reward Engine discussion. This file records the decision-relevant structure, not account identifiers.

## Holdings snapshot

### General account

- Holdings market value: KRW 81,242,670
- Displayed unrealized P/L: **-KRW 39,359,894 (-32.69%)**
- Hyundai Motor cash: 118 shares, avg KRW 410,229, live screenshot price KRW 371,250, P/L -KRW 4,599,545
- Hyundai Motor financed/margin position: 100 shares, avg KRW 718,810, live screenshot price KRW 371,250, P/L -KRW 34,755,969
- Daehan Fiber Optics: 21 shares, small relative exposure
- Displayed deposit balance: KRW 45,473,395; do not treat as freely deployable until financing/collateral obligations are reconciled.

### ISA

- Holdings market value: KRW 33,910,950
- Displayed unrealized P/L: **-KRW 7,015,701 (-17.17%)**
- SK Hynix: 18 shares, avg KRW 2,086,570, live screenshot price KRW 1,716,000, market value KRW 30,888,000, P/L -KRW 6,670,256
- Hyundai Motor: 4 shares, avg KRW 416,270, live screenshot price KRW 371,000, P/L -KRW 181,078
- Hyundai Glovis: 5 shares, avg KRW 221,890, live screenshot price KRW 208,000
- ACE K-Humanoid Robot Industry TOP2+: 51 shares, avg KRW 11,557, live screenshot price KRW 9,710
- Hwashin Precision: 1 share

## Concentration calculation

Across the two screenshots:

- total displayed securities market value: **KRW 115,153,620**
- Hyundai Motor market value: approx **KRW 82,416,500**
- SK Hynix market value: **KRW 30,888,000**
- Hyundai weight: **~71.6%** of securities value
- SK Hynix weight: **~26.8%**
- Hyundai + Hynix: **~98.4%** of securities value

Displayed unrealized losses across the two accounts total about **KRW 46,375,595**.

- Hyundai Motor loss across 222 shares: approx **KRW 39,536,592**
- SK Hynix loss: **KRW 6,670,256**
- These two names account for ~99.6% of displayed unrealized losses.

## Hyundai recovery arithmetic

Combined Hyundai Motor position:

- 222 shares total
- weighted average acquisition price: approx **KRW 549,338/share**
- live screenshot price used: **KRW 371,250**
- full combined break-even therefore requires roughly **+48.0%** from the screenshot price.

Important: the financed 100-share block has a KRW 718,810 average. Waiting for that block alone to return to its nominal acquisition price would require roughly +93.6% from KRW 371,250. It should not be used as the near-term decision anchor.

If Hyundai merely reaches KRW 450,000:

- gain versus KRW 371,250 on 222 shares: about **KRW 17.48M**
- combined Hyundai position would still be about **KRW 22.05M below acquisition cost**.

Therefore KRW 450k is a meaningful recovery event but **not** a portfolio break-even event.

## SK Hynix recovery arithmetic

- 18 shares
- avg KRW 2,086,570
- screenshot price KRW 1,716,000
- break-even requires about **+21.6%**.

## Operating conclusion

This portfolio is not primarily a stock-selection problem. It is a **concentration + financing + recovery-path problem**.

For the Market Reward Engine:

1. Do not add new leverage.
2. Do not use Hyundai's KRW 718,810 financed cost basis as a forecast target.
3. Separate `forecast quality` from `real-money recovery`.
4. Use Hyundai rebounds to evaluate staged de-risking of the financed block rather than requiring full nominal break-even.
5. Treat SK Hynix as a separate high-beta recovery thesis; do not assume Hyundai and Hynix diversify each other under macro/risk-off shocks.
6. Before any exact financed-share liquidation schedule, obtain the actual financing principal, interest rate, maturity, collateral/maintenance ratio and forced-liquidation threshold.

## Immediate research priority

The next market-reward task should optimize **survival-adjusted recovery**, not maximum upside:

`maximize expected recoverable equity + future option value - forced-sale risk - financing carry - concentration risk`.

This snapshot supersedes any earlier assumption that the portfolio had only ordinary unlevered Hyundai exposure.
