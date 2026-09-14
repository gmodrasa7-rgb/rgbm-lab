# Pure Node Execution Status — 2026-09-14

## Recheck completed
Fresh official-source checks reconfirmed:
- Buy Me a Coffee lists **South Korea** under Stripe Express payout countries.
- South Korea is not a normal standalone Stripe-account country; BMC's relevant route is its own Stripe Express / connected-account onboarding.
- Buy Me a Coffee states a 5% platform fee; Stripe processing is described as 2.9% + USD 0.30 per successful transaction plus a 0.5% payout-processing fee, with additional fees possible for some transaction types.
- BMC documents first-payout review/verification that may take roughly 7–14 days, so collected balance is not immediately spendable cash.
- GitHub Sponsors currently lists **South Korea** as a supported recipient region. Personal-account sponsorships have no GitHub sponsorship fee; eligibility/approval, bank, tax, 2FA, and open-source contribution requirements still apply.
- PayPal Korea states Korea-to-Korea PayPal payments are not processed, while international receipts remain possible.
- Korean Donation Act materials continue to show a KRW 10,000,000+ registration regime for covered public donation solicitation; the project will scale through the correct legal/tax rail rather than impose an arbitrary fundraising ceiling.

## Actions completed
1. Pure Node fundraising v0 package merged to `main` through PR #23.
2. Korean compliance gate changed from a fixed internal ceiling to **scale-through compliance**: no arbitrary 7.5M stop, but no collect-first/legalize-later behavior either.
3. NTS tax inquiry script exists at `fundraising/NTS_TAX_INQUIRY_SCRIPT.md`.
4. Pure Node campaign landing copy updated with a **15,000 PN / KRW 4.5M 30-day continuity bridge** target and a no-pay-to-control rule.
5. Buy Me a Coffee support inquiry sent, followed by a second clarification specifically asking whether a South Korea-based individual without a standalone Stripe account can complete BMC's Stripe Express/Connect onboarding and receive Korean-bank payouts.
6. Ko-fi support inquiry sent and followed up, asking for the exact PayPal-only path for a South Korean individual creator and domestic-vs-international limitations.
7. `fundraising/FUNDING_RAIL_REDUNDANCY_2026-09-14.md` added with BMC, GitHub Sponsors, Ko-fi/PayPal, and Patreon/Payoneer fallback architecture.
8. `fundraising/GITHUB_SPONSORS_PROFILE_DRAFT_2026-09-14.md` added with profile copy, PN-compatible tiers, and approval checklist.
9. `fundraising/BMC_KOREA_ONBOARDING_CHECKLIST_2026-09-14.md` added with the exact account-side onboarding test and first-payout verification package.
10. Attempted public Render deployment. Current Render workspace has no service and the available creation path requires a connected repository; deployment remains blocked by hosting/repository connection rather than page readiness.

## Current launch state
`Public copy: READY`
`Campaign target: READY — 15,000 PN / KRW 4.5M`
`Static landing page: READY IN REPO`
`Public hosted URL: NOT YET LIVE`
`Transparency ledger: READY`
`BMC country eligibility: OFFICIALLY LISTED`
`BMC South Korea individual onboarding: PENDING LIVE ACCOUNT TEST / SUPPORT CONFIRMATION`
`GitHub Sponsors: SOUTH KOREA SUPPORTED / APPLICATION NOT YET SUBMITTED`
`Ko-fi/PayPal: SUPPORT CONFIRMATION PENDING`
`Korean legal/tax operating classification: MUST BE DOCUMENTED FOR THE ACTUAL RAIL USED`
`Real payment activation: OFF`
`Money collected through Pure Node: KRW 0`

## Immediate conversion path
The fastest route to first external money is now:

`BMC live onboarding test -> payout destination confirmed -> live supporter URL -> one small real test payment -> ledger reconciliation -> public launch`

Run in parallel:

`GitHub Sponsors application -> approval -> one-time/monthly tiers mapped to PN`

Fallback:

`Ko-fi/PayPal international support` and, if needed, `Patreon/Payoneer` after live country verification.

## Scale policy
Do not cap successful demand at the first proof target.

Use:
`proof target -> growth trigger -> correct registration/tax/accounting/payment rail -> continue scaling`

Do not retroactively relabel money to avoid obligations.

## Phase-1 proof target
- 15,000 PN = KRW 4.5M gross reference value.
- Prefer broad supporter distribution over one dominant donor.
- Track Top-1 and Top-10 concentration, realized fee share, net runway, refunds, and any attempt to influence research conclusions.

## Success criterion
The first meaningful milestone is no longer another planning artifact. It is **one valid external payment that can actually settle to the researcher through a lawful South Korea-compatible rail, with the transaction reconciled into the Pure Node ledger.**

## Principle
**Move fast toward first money; keep the rail truthful, replaceable, and scalable.**