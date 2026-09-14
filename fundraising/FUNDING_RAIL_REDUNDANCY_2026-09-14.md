# Pure Node Funding Rail Redundancy — 2026-09-14

## Objective
Pure Node must not depend on one payout provider. The fundraising concept, PN accounting, transparency ledger, and supporter semantics should survive payment-rail failure.

## Rail A — Buy Me a Coffee / Stripe Express
Status: **highest-priority onboarding test**.

Current official BMC documentation explicitly lists **South Korea** under Stripe Express payout countries. This is distinct from opening a normal standalone Stripe account in Korea.

Required proof before launch:
- South Korea individual creator onboarding completes;
- Korean bank/debit payout destination is accepted;
- first-payout verification path is understood;
- support page terms are compatible with research support / Pure Node semantics.

Important timing: BMC documents that first payouts can take 7–14 days because of verification; later transfers are generally faster.

## Rail B — GitHub Sponsors
Status: **parallel fallback / application candidate**.

GitHub's current Sponsors documentation lists **South Korea** as a supported region for receiving sponsorship funds. GitHub also states that sponsorships from personal accounts have no GitHub fee, so 100% of those sponsorship amounts go to the sponsored developer/organization before any taxes or payout-side obligations.

Eligibility caveat: the sponsored developer route is intended for people contributing to open-source projects. Contributions can include code, documentation, project management, issue triage, design, mentoring, and related work, but approval is not automatic.

Pure Node fit:
- one-time or monthly tiers can map to batched PN reference values;
- GitHub identity provides strong provenance for research artifacts;
- sponsorship does not need to grant research control;
- a public-facing open-source component may materially improve eligibility and supporter trust.

Do not expose private repository contents merely to satisfy Sponsors. Publish only reviewer-safe/open-source components that are independently acceptable for public release.

## Rail C — Ko-fi / PayPal
Status: **fallback awaiting support confirmation**.

PayPal Korea states that Korea-to-Korea PayPal payments are not processed, while Korean accounts can continue to receive international sales/transaction payments. Therefore Ko-fi/PayPal may work for international supporters but should not be the only rail for Korean supporters.

Need confirmation from Ko-fi on:
- whether a South Korea individual creator can operate with PayPal-only payout;
- whether one-time and recurring support are allowed under this configuration;
- exact limitations for Korean supporters.

## Rail D — Patreon / Payoneer
Status: **backup candidate, not yet selected**.

Patreon currently offers creators outside the US payout methods including bank transfer via Payoneer, with country-specific availability shown during payout setup. Use only after confirming South Korea is accepted in the live onboarding flow and after comparing platform/processing fees and withdrawal latency.

## Operating rule
Do not redesign Pure Node every time a payment provider changes.

Keep invariant:
`supporter intent -> PN reference accounting -> fee/refund reconciliation -> public aggregate ledger -> no research-control rights`

Payment providers are replaceable transport layers.

## Launch order
1. Finish BMC South Korea Express onboarding test.
2. In parallel, prepare GitHub Sponsors eligibility/application path using public reviewer-safe/open-source artifacts only.
3. Keep Ko-fi/PayPal as international fallback if confirmed.
4. Use Patreon/Payoneer only if A/B/C are unavailable or materially inferior.
5. As soon as one rail is proven, activate first live Pure Node payments and keep other rails as redundancy.

## Failure avoidance
- no fake foreign address/company;
- no relabeling investment/reward sales as donations;
- no publication of private supporter/KYC data;
- no single provider becoming a permanent point of failure;
- no promise that a provider is available until onboarding succeeds in the actual account.