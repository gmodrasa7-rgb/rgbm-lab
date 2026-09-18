# Hyundai Credit Deleveraging Plan — 2026-09-14

## Verified from the user's screenshots

- Hyundai Motor credit-origin block: **100 shares**
- displayed BEP: **KRW 718,808/share**
- loan date: **2026-06-05**
- maturity: **2026-12-01**
- remaining time from 2026-09-14: **78 days**
- days already held: **101 days**
- credit-origin block weight shown in the general account: **45.70%**
- cash Hyundai block BEP: **KRW 410,228/share**, account weight **53.92%**
- same-day Hyundai market price shown: about **KRW 371,250**
- securities market value shown in the general account: **KRW 81,242,670**
- displayed cash/deposit: **KRW 45,473,395**; D+2: **KRW 39,402,355**

## Important correction: loan principal cannot be inferred from the screenshot alone

The UI appears consistent with Korea Investment & Securities and the label `자기융자` matches its credit-order terminology, but `자기융자` does **not** identify whether the account is `투자형` or `일반형`.

Under Korea Investment's current credit system:

- required credit deposit ratio is 45%;
- maintenance ratio is 140%;
- `투자형` may finance **100% of the purchase amount** (subject to automatic repayment settings);
- `일반형` is based on `1 - credit deposit ratio`, i.e. normally **55%** for a 45% deposit-ratio stock;
- `자기융자` vs `유통융자` refers to the funding/order type, not this account-type distinction.

Therefore the earlier single 55% principal assumption is withdrawn. Two branches must be carried until the exact current loan balance is visible.

Gross credit-lot purchase value from the displayed BEP:

`KRW 718,808 × 100 = KRW 71,880,800`

### Principal branch G — general-type / 55% equivalent

Approx principal if 55% was financed:

`KRW 39,534,440`

At the screenshot values:

- securities-value / loan ≈ **205.5%**
- (securities + D+2 cash) / loan ≈ **305.2%**

This branch has a large collateral buffer. If the broker's actual cash-repayment amount is close to KRW 39.5M, D+2 cash is almost enough to extinguish the loan without selling the 100 shares.

### Principal branch I — investment-type / up to 100% financing

Approx principal if the full purchase amount remained financed:

`KRW 71,880,800`

At the screenshot values:

- securities-value / loan ≈ **113.0%**
- (securities + D+2 cash) / loan ≈ **167.8%**

This branch is very different. The account can still be above the 140% maintenance line because cash and other securities contribute collateral, but withdrawing a large amount of cash can materially reduce the buffer.

Ignoring haircuts, fees, interest and other adjustments, a 140% line against a KRW 71.881M loan requires about **KRW 100.63M** of eligible collateral. With the screenshot securities value of KRW 81.24M, roughly **KRW 19.39M** of cash-equivalent collateral would be needed just to sit at 140%. That leaves only about **KRW 20.0M** of the D+2 cash above the bare minimum, and a prudent buffer would be materially larger.

Illustrative collateral-buffer targets in branch I, using simple securities + cash / principal arithmetic only:

| Target simple coverage | Required total collateral | Cash required given KRW 81.24M securities | Max D+2 cash removable |
|---:|---:|---:|---:|
| 140% | KRW 100.63M | KRW 19.39M | ~KRW 20.01M |
| 150% | KRW 107.82M | KRW 26.58M | ~KRW 12.82M |
| 155% | KRW 111.42M | KRW 30.17M | ~KRW 9.23M |
| 160% | KRW 115.01M | KRW 33.77M | ~KRW 5.63M |

These are **not** the broker's official collateral calculations; they are stress approximations showing why exact principal matters.

## Interest branch

The June 5 credit purchase predates the 2026-08-21 cutoff for Korea Investment's later rate change. Under the prior schedule, >15-day credit carried approximately:

- **9.1% p.a. VIP**
- **9.3% p.a. Gold / Prime / Family**

Korea Investment uses retroactive (`소급법`) calculation for credit interest. Interest is normally charged on the first business day monthly and when repaid.

Approx total interest through 2026-09-14 before subtracting already-collected monthly interest:

- Branch G (KRW 39.534M principal): **~KRW 1.00M–1.02M**
- Branch I (KRW 71.881M principal): **~KRW 1.81M–1.85M**

Approx additional interest for the remaining 78 days to Dec 1 if the same principal remained outstanding:

- Branch G: **~KRW 0.77M–0.79M**
- Branch I: **~KRW 1.40M–1.43M**

## Decision hierarchy

### 1. Do not wait for KRW 718,808 as the leverage-management target

The BEP of the credit-origin block is not the price the portfolio must wait for before reducing risk. A cash repayment changes financing, not stock ownership; a partial sale changes both.

### 2. Exact credit balance is the gating variable

Before any large cash withdrawal or full cash repayment, identify the broker's current `신용융자금/현금상환금액`.

- If actual principal is near **KRW 39.5M**, full cash repayment may be possible with almost all D+2 cash, but that would leave little life/research liquidity; a partial cash repayment is likely the more balanced choice.
- If actual principal is near **KRW 71.9M**, D+2 cash cannot fully repay the loan; cash also provides important collateral, so large withdrawals must be tested against the actual account collateral ratio first.

### 3. Preserve a survival reserve and preserve the collateral buffer

The user's living/research continuity is part of the objective. Do not spend cash to zero merely to avoid realizing a stock loss, and do not withdraw cash so aggressively that the credit account approaches the 140% line.

Until exact principal and official collateral ratio are visible, the operational state is **hold cash in-account / no new leverage / no new reward-stock purchase** rather than guessing a repayment amount.

## Conditional Hyundai recovery / deconcentration ladder

These are review zones, not automatic orders.

- **KRW 389k–395k:** first repair. If flow remains weak, reduce credit-origin exposure and/or repay principal.
- **KRW 405k–415k:** second repair. If no stronger earnings/flow evidence, use the recovery to reduce concentration further.
- **KRW 430k–450k:** major deconcentration zone. This is a recovery opportunity, not portfolio break-even.
- **Above KRW 450k with strong foreign/institutional participation and measurable robotics/autonomy commercialization:** retain only the core size justified by evidence; do not force complete exit solely because the price rose.

Downside:

- **below KRW 370k:** adverse state already reached; no averaging with leverage.
- **below KRW 350k with expanding volume and broad foreign+institutional selling:** if meaningful credit remains, prioritize principal reduction / size reduction over adding.

## SK Hynix role

SK Hynix is unlevered in the ISA and is not the first funding source for Hyundai credit cleanup.

- 18 shares
- average KRW 2,086,570
- screenshot price KRW 1,716,000
- recovery distance to average: ~21.6%

Treat it as a separate recovery thesis and review it on HBM4 execution, earnings revisions, FX and institutional/foreign flow. It does not diversify Hyundai well in a broad Korean risk-off shock.

## Market Reward Engine hard rules

1. No new margin/credit purchases.
2. No new cash reward-stock position until the Hyundai principal and collateral state are known.
3. Do not use the KRW 718,808 BEP as a forecast target.
4. Do not withdraw or repay a large amount based on the earlier 55%-principal guess.
5. Forecasts remain timestamped and falsifiable; bad moves are recorded rather than rationalized.
6. Every Hyundai forecast must state the financing state: full credit / partial repayment / fully cash-repaid.

## One missing screen that converts this from conditional to execution-grade

Find the broker screen showing:

- current `신용융자금` or `현금상환금액`
- applied interest rate
- account `담보비율`
- extension eligibility / current maturity treatment

Once these are visible, replace both branches with the exact principal and calculate the precise cash-repayment / share-sale frontier.
