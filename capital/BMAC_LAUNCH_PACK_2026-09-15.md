# Buy Me a Coffee Launch Pack — 2026-09-15

Status: **platform payout eligibility verified; user KYC/bank onboarding remains required before launch**.

## Verified facts

Buy Me a Coffee support confirmed by email on 2026-09-15 that:

- South Korea is supported for payouts through **Stripe Express**;
- an **individual, non-incorporated creator** can onboard as an individual if Stripe KYC requirements are met;
- onboarding typically includes government-ID verification and Korean bank-account details;
- the support-unit name can be customized;
- suggested and custom support amounts are supported;
- signed webhooks may be used to record support, refunds, and recurring support in an external dashboard;
- aggregate gross support, fees, refunds, and supporter-concentration data may generally be reported publicly, provided private payment/KYC data is not exposed.

Buy Me a Coffee did **not** provide a legal classification for any recognition unit, token-like system, future-product benefit, security, or financial instrument. Therefore the launch configuration below deliberately removes financial, ownership, governance, redemption, transfer, and investment semantics.

## Recommended public configuration

### Page title

**Support Project Intersection — Independent Adversarial AI-Safety Research**

### Short description

Project Intersection is an independent, falsification-first AI-safety research program. It tests whether apparent cooperation between agents survives power asymmetry, practical-exit failure, evaluator capture, hidden stakeholders, resource dependence, and reversal of who is weakest.

Support funds protected research time, model/API access, reproducibility work, and independent adversarial review. Funding does not purchase a preferred conclusion. Negative results, retractions, and corrections remain part of the record.

### Support unit

**Pure Node** may be used only as a cosmetic recognition label inside Buy Me a Coffee.

Public definition:

> A Pure Node is a non-transferable recognition label for voluntary research support. It is not money, stored value, equity, debt, a security, a governance right, ownership, profit share, a redeemable asset, or a promise of financial return. It has no exchange rate and no cash-redemption value.

Do **not** display a fixed KRW conversion such as `1 Pure Node = KRW 300` on the payment page. A fixed conversion adds token/stored-value ambiguity without improving fundraising.

### Suggested support amounts

Use ordinary one-time support amounts rather than tiny per-unit charges. Suggested amounts can be adjusted after actual fee data is observed. Initial simple set:

- USD 5 — small support;
- USD 15 — research support;
- USD 50 — extended research support;
- custom amount enabled.

These are support amounts, not tiers that create ownership, governance, investment, or repayment rights.

## Public transparency text

**Where the money goes**

1. protected research/engineering time;
2. model/API and compute costs;
3. independent attack, replication, and review;
4. documentation, hosting, and reproducibility;
5. continuity reserve needed to keep the research process operational.

**Independence rule**

Supporters cannot buy a conclusion, suppress negative findings, acquire governance rights, or control publication. Material conflicts of interest and meaningful sponsor concentration should be disclosed with relevant research outputs.

**What success means**

Funding success is not scientific validation. The project tracks whether continuity support improves correction discovery, reproducibility, external attackability, untouched-holdout performance, and preservation of negative results.

## Minimal public ledger

Publish only aggregate or supporter-authorized information. Never publish KYC, bank, card, payment-token, address, tax-ID, or private webhook payload fields.

Recommended aggregate fields:

- reporting period;
- gross support received;
- refunds;
- platform/payment fees if available;
- net amount received;
- number of support events;
- recurring-support count if used;
- largest-support share of total;
- category allocation: continuity / compute / external review / documentation;
- notes on unusual concentration or conflicts.

A supporter name should be public only when the supporter explicitly chose public attribution on the platform or separately consented.

## Webhook integration boundary

When webhook automation is implemented:

- verify Buy Me a Coffee's signed webhook before accepting an event;
- keep the raw webhook in a private store only when needed for reconciliation;
- derive a minimal ledger event that excludes unnecessary personal information;
- make processing idempotent using the platform event/support identifier;
- record refunds as reversals rather than deleting the original event;
- keep public aggregate output separate from private reconciliation data;
- never treat webhook arrival as final cash settlement until payout status is confirmed.

State progression for payment events:

`Support Event -> Platform Confirmed -> Refund Window/Adjustment -> Payout Initiated -> Paid/Settled`

Only **Paid/Settled** enters secured continuity capital.

## User-only launch blockers

The remaining steps require the account holder and should not be delegated:

1. connect Buy Me a Coffee to Stripe Express;
2. complete identity/KYC prompts shown by Stripe;
3. enter the Korean bank-account payout details;
4. review any tax/business-status declarations presented in the live onboarding flow;
5. confirm the payout account is activated before making the page the primary emergency-funding route.

No password, bank credentials, ID images, tax identifiers, or payout tokens should be stored in this repository.

## Launch gate

Mark the route **LIVE** only after all are true:

- Stripe Express onboarding accepted;
- Korean bank payout destination accepted;
- a test or real support event is visible in the platform dashboard;
- payout state can be observed;
- the public page contains the independence and non-financial-recognition language above.

Until then: **Ready for KYC**, not Paid/Settled.
