# Hyundai Credit Deleveraging Plan — 2026-09-14

## New verified screenshot facts

From the user's 2026-09-14 brokerage screenshot:

- Hyundai Motor financed block: **100 shares**
- BEP shown: **KRW 718,808/share**
- loan date: **2026-06-05**
- maturity: **2026-12-01**
- days remaining from 2026-09-14: **78 days**
- financed block weight within securities shown in the general account: **45.70%**
- cash Hyundai block BEP shown: **KRW 410,228/share**, weight **53.92%**
- earlier same-day screenshot: Hyundai market price approx **KRW 371,250**, D+2 cash approx **KRW 39,402,355**

## Broker-rule branch — conditional

The app UI appears consistent with Korea Investment & Securities, but this has not been explicitly confirmed by the user. Therefore the following is a **conditional branch**, not a broker-confirmed fact.

If the account is Korea Investment & Securities and the June 5, 2026 credit purchase is governed by its post-2025-11-01 rules:

- credit deposit ratio: **45%**
- implied financed portion: **55%**
- maintenance ratio: **140%**
- a June 5 purchase held longer than 15 days would be under the pre-August-21 2026 long-duration rate schedule: roughly **9.1%–9.3% p.a.** depending customer tier.

### Implied loan principal

Gross financed-lot acquisition value:

`718,808 × 100 = KRW 71,880,800`

If 55% was actually financed:

`71,880,800 × 0.55 = KRW 39,534,440`

Compared with displayed D+2 cash:

`39,534,440 - 39,402,355 = KRW 132,085`

Therefore the displayed D+2 cash is **almost exactly enough to repay the estimated principal**. If interest is collected monthly, the current-month accrued interest would add only roughly KRW 0.13–0.14M by mid-September; if prior interest has not already been debited, the required cash could be higher.

This is the single most important new fact: **the credit risk may be removable without selling the 100 Hyundai shares**, by cash repayment / conversion to unlevered ownership, provided the broker-confirmed loan balance is close to this estimate and the D+2 cash is actually available for repayment.

## Decision hierarchy

### A. Full cash repayment

If the user can tolerate very low remaining cash liquidity:

- repay the full credit balance in cash;
- keep the 100 shares;
- eliminate maturity / forced-sale / financing-carry risk;
- do not realize the current share-price loss simply to remove leverage.

This is mathematically strongest for leverage removal but weakest for near-term living/research liquidity.

### B. Partial cash repayment — preferred balance

Because the user explicitly reports survival/runway pressure, preserve a cash reserve rather than spending every won on deleveraging.

Illustrative branches assuming the conditional KRW 39.534M principal:

| Cash reserve kept | Cash repayment | Remaining loan | Approx annual interest at 9.1% | Approx interest to Dec 1 (78d) |
|---:|---:|---:|---:|---:|
| KRW 5M | KRW 34.402M | KRW 5.132M | KRW 0.47M | KRW 0.10M |
| KRW 10M | KRW 29.402M | KRW 10.132M | KRW 0.92M | KRW 0.20M |
| **KRW 15M** | **KRW 24.402M** | **KRW 15.132M** | **KRW 1.38M** | **KRW 0.30M** |
| KRW 20M | KRW 19.402M | KRW 20.132M | KRW 1.83M | KRW 0.39M |

Operational default until monthly essential spending is explicitly reconciled: **keep KRW 10M–15M cash and repay roughly KRW 24.4M–29.4M**.

At the screenshot Hyundai price KRW 371,250, the 100-share financed-origin block is worth KRW 37.125M. A remaining loan of KRW 10.1M–15.1M would therefore have simple market-value/loan coverage of ~366% to ~245% before counting the account's other collateral. This is not the broker's official collateral ratio, but it shows how much leverage compression partial repayment creates.

## Why this dominates 'wait for 718,808'

Cash repayment does **not** remove the stock upside. It only changes how the position is financed.

Therefore:

- waiting for Hyundai to revisit KRW 718,808 merely because that is the financed-lot BEP is not a rational leverage-management objective;
- if cash repayment is available, the same 100 shares can remain exposed to a recovery while the financing clock is largely or fully removed.

## Recovery / deconcentration ladder after deleveraging

These are conditional decision zones, not automatic orders.

- **KRW 389k–395k:** first repair zone. If price rebounds here but foreign/institutional participation remains weak, consider reducing ~15–20 shares from the financed-origin block to rebuild cash.
- **KRW 405k–415k:** second repair zone. If recovery is not accompanied by stronger earnings/flow evidence, consider another ~20–30-share reduction.
- **KRW 430k–450k:** major deconcentration zone. Consider another ~30–40 shares, especially if Hyundai remains >50% of securities value.
- **Above KRW 450k with strong flows and measurable commercialization evidence:** retain a smaller core rather than forcing complete exit solely because the price rose.

### Downside branch

- **Below KRW 370k:** already an adverse state; do not add leverage.
- **Below KRW 350k on expanding volume / broad foreign+institutional selling:** if meaningful credit remains, prioritize additional cash repayment or size reduction over 'averaging down'.
- If credit has already been reduced to a small amount or zero, a price drop alone should trigger thesis re-underwriting rather than an automatic panic sale.

## SK Hynix role

SK Hynix is unlevered in the ISA and should not be treated as the immediate funding source for Hyundai deleveraging.

The position is still concentrated, but its recovery distance to the user's average price (~+21.6%) is materially smaller than Hyundai's combined 222-share break-even distance (~+48%). It also has current corporate support from the KRW 40T buyback/cancellation program and ongoing HBM4 ramp, while FX/estimate risk is a meaningful counterweight.

Therefore the current portfolio roles are:

- **Hyundai credit block:** remove financing risk first.
- **Hyundai cash blocks:** recovery / deconcentration candidate.
- **SK Hynix ISA:** separate unlevered recovery thesis; do not liquidate merely to rescue a leveraged Hyundai thesis unless the portfolio-level risk budget demands it.

## Hard rules for the Market Reward Engine

1. No new credit/margin purchases.
2. No new reward-stock cash position until Hyundai credit balance is verified and reduced.
3. Do not use living/research cash down to zero merely to preserve a stock thesis.
4. Forecast accuracy is the reward metric; real-money size does not increase until the record proves value.
5. Any future Hyundai prediction must state whether it assumes the credit has been repaid, partially repaid, or remains fully outstanding.

## Missing single field before execution-grade precision

Open the broker's credit/loan detail and capture:

- **current outstanding credit-loan principal / cash-repayment amount**
- current applied interest rate
- account collateral ratio
- any extension eligibility

The loan principal is the critical field. Once it is known, replace the conditional 55% estimate with the exact number and recalculate every branch.
