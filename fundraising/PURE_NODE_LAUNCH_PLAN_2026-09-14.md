# Pure Node Fundraising Launch Plan — 2026-09-14

## Objective
Launch a global, low-friction support mechanism that preserves Project Intersection's research independence and makes every material fund flow auditable.

Core unit: **1 Pure Node (PN) = KRW 300 reference value**.

Pure Nodes are recognition/support units only. They are not equity, securities, governance votes, profit share, ownership, lottery entries, or claims on future revenue.

## Why this exists
The fundraising mechanism is itself an experiment in distributed independence:

`many small voluntary supporters -> lower funder concentration -> stronger research independence -> more credible falsification -> more public trust -> broader support`

The target is not maximum extraction from supporters. The target is a resilient funding graph with low capture risk.

## Payment rail decision
### Primary launch rail: Buy Me a Coffee + Stripe Express
Reason:
- Buy Me a Coffee currently lists **South Korea** as a supported Stripe Express payout country.
- One-time support is available without supporter login.
- Major cards / Apple Pay / Google Pay are supported.
- Creator webhooks exist for real-time support/refund events and include HMAC-SHA256 signatures.
- The platform allows the word "coffee" to be renamed and supports custom/suggested support amounts.

### Important fee constraint
Buy Me a Coffee currently states:
- 5% platform fee;
- Stripe processing commonly 2.9% + USD 0.30 per successful transaction;
- 0.5% payout fee;
- possible +1% international transaction fee.

Therefore **KRW 300 must not be a literal per-transaction charge**. The visible unit remains 1 PN = KRW 300, but checkout should batch multiple PN.

Recommended presets:
- 10 PN = KRW 3,000 reference
- 30 PN = KRW 9,000
- 100 PN = KRW 30,000
- 300 PN = KRW 90,000
- 1,000 PN = KRW 300,000
- custom amount

For non-KRW payments, PN credit should use the gross payment's KRW reference value under a published FX rule. Do not silently change the PN definition.

### Secondary/fallback rail
Ko-fi can accept PayPal or Stripe, but a Korean creator cannot rely on standard Stripe availability. PayPal Korea also states that Korea-registered PayPal accounts cannot send/receive domestic Korea-to-Korea payments, though international sales/trading receipts remain possible. Therefore Ko-fi/PayPal may be useful as an international fallback but is not the preferred single global rail.

## Launch target
### Phase 1 proof target
**15,000 PN = KRW 4.5M gross reference value**

Purpose:
- prove that distributed micro-support can generate one month of meaningful research runway;
- measure supporter concentration;
- measure fee drag and conversion;
- produce a public accounting artifact.

### Legal/compliance pause threshold
Until legal/tax classification is resolved, the public campaign must not be allowed to drift blindly toward the Korean public-donation registration threshold.

Operational rule:
- at **25,000 PN gross reference (~KRW 7.5M)**, if Korean classification is still unresolved, pause expansion/paid promotion and obtain a documented classification path before continuing toward KRW 10M+ public solicitation.

The threshold is a governance safety brake, not a claim that transactions below it are automatically exempt from every law or tax rule.

## Public profile / constellation
Supporters may opt in to a public **Node Constellation** profile:
- display name or pseudonym;
- avatar;
- optional country/region;
- short message;
- optional link;
- lifetime PN;
- current-year PN;
- first-support date.

Never publish legal name, email, payment credentials, exact address, bank data, or other private payment/KYC information.

## Ranking semantics
Ranking measures only **cumulative voluntary support signal**.
It does not rank human value, intelligence, morality, loyalty, or research authority.

Leaderboards:
- All-time PN
- Yearly PN
- 30-day PN

Anonymous support remains allowed.
Refunds/chargebacks reduce PN totals.

## Anti-capture rules
No amount of PN grants:
- research conclusion control;
- publication veto;
- access to private research participant data;
- ownership of research/IP by default;
- governance votes;
- product equity/profit share;
- privileged power over other nodes.

Large supporters are visible only as a concentration risk, not as owners.

## Transparency dashboard
Publish at least:
- gross support received;
- platform/payment fees;
- refunds/chargebacks;
- net support;
- total PN credited;
- unique supporter count;
- Top 1 / Top 10 supporter concentration;
- founder/researcher compensation amount and rule reference;
- compute/API spend;
- external replication/review spend;
- admin/legal/payment costs;
- transfers into commercial product work, if any, shown explicitly rather than netted away.

Personal household spending after compensation is paid is private.

## Separation from future product business
Pure Node support is not automatically a meal-replacement preorder.
Future product discounts, early-purchase windows, or supporter benefits must be bounded and separately classified.
If a payment guarantees specific goods/quantities/material value, account for that transaction as a commercial sale/preorder/reward transaction rather than disguising it as pure support.

## Launch sequence
1. Finalize public Korean/English copy.
2. Create Buy Me a Coffee creator page and complete Stripe Express/KYC onboarding.
3. Keep the page unpromoted until payout/KYC and legal/tax classification are confirmed.
4. Set support presets using batched PN quantities.
5. Create signed webhook endpoint; record support and refund events in append-only ledger.
6. Launch transparent public dashboard.
7. Soft-launch to a small audience; test checkout, refunds, anonymity, webhook idempotency.
8. Publish first weekly transparency report.
9. Scale outreach only if compliance and accounting gates remain green.

## Pre-launch blocking checklist
- [ ] Stripe Express onboarding for South Korea completes successfully.
- [ ] Receiving bank account is dedicated/separated as far as practical.
- [ ] Korean tax treatment is documented.
- [ ] Korean donation/fundraising-law classification is documented.
- [ ] Privacy notice and opt-in profile consent are drafted.
- [ ] Refund/chargeback policy is published.
- [ ] PN is described as a recognition unit, not an investment asset.
- [ ] Webhook signature verification and idempotency tests pass.
- [ ] Public ledger categories are live before broad promotion.
- [ ] Founder compensation follows Issue #21.

## Success metrics
- PN gross and net collected;
- number of unique supporters;
- repeat-support rate;
- fee share of gross support;
- Top 1 / Top 10 concentration;
- days of research runway created;
- % of spending publicly categorized;
- number of refund/chargeback/accounting discrepancies;
- evidence of funder pressure on research conclusions.

## Kill / redesign conditions
Redesign or pause if:
- payment fees consume an unreasonable share of typical support;
- legal/tax classification is unresolved near material scale;
- one supporter becomes operationally indispensable;
- ranking creates pay-to-control expectations;
- supporters are misled into thinking PN has financial value;
- money flows cannot be reconciled publicly;
- fundraising begins to distort research claims or suppress negative results.

## External wording principle
**Support an independent research node. Do not buy control over it.**
