# Pure Node Funding Rail Redundancy — updated 2026-09-15

## Objective
Pure Node must not depend on one payout provider. The fundraising concept, PN accounting, transparency ledger, and supporter semantics should survive payment-rail failure.

A second distinction is now mandatory: **platform accessibility is not the same as time-to-usable-cash.**

## Emergency layer — 0 to 30 days

### Rail A — Buy Me a Coffee / Stripe Express
Status: **highest-priority emergency onboarding test**.

Current official BMC documentation lists South Korea under Stripe Express payout countries. This is distinct from opening a normal standalone Stripe merchant account in Korea.

Required proof before relying on it:
- South Korea individual creator onboarding completes in the actual account;
- Korean payout destination is accepted;
- research-support / Pure Node language is accepted;
- first payout actually reaches the bank.

Timing advantage: BMC currently documents that a first payout can take roughly 7–14 days because of verification, followed by bank transfer timing. This is materially faster than GitHub Sponsors' first-payment probation if actual Korean onboarding succeeds.

### Rail B — Manifund / rapid grant bridge
Status: **parallel emergency capital route**.

The public 30-day proposal should be published as a distinct route. Grants are not a payment processor and can fail on review, but a funded bridge can move more capital than micro-support and does not require waiting for GitHub Sponsors' 60-day first-payment probation.

## Durable layer — 30 to 90+ days

### Rail C — GitHub Sponsors
Status: **high-priority medium-term recurring/provenance rail; apply now**.

Verified strengths:
- South Korea is a supported recipient region.
- GitHub Sponsors is explicitly for open-source contributors, with contribution defined broadly beyond code.
- one-time and monthly support are available;
- personal-account sponsorships have no GitHub sponsorship fee before taxes/withholding/payment-side effects;
- GitHub identity, commits, PRs, CI and public artifacts create unusually strong provenance for research support.

Critical weakness for current emergency:
- GitHub Sponsors Additional Terms state that the **first Sponsored Developer Payment is remitted 60 days after the first sponsorship is initiated**.
- Therefore GitHub Sponsors must not be counted toward the next 30 days of usable runway.

Apply immediately anyway so review and the eventual first-sponsorship/60-day clock begin as early as possible.

Current project gap:
- the canonical `rgbm-lab` repository is private;
- do not make it public merely for Sponsors eligibility;
- create a separate reviewer-safe public OSS repository/artifact with an explicit license and preserve the private canonical source.

Pure Node fit:
- GitHub sponsorship amount is the actual payment unit;
- PN is only a non-transferable recognition/accounting reference computed after payment;
- never call PN a token, utility token, cryptocurrency, investment, or redeemable asset;
- no research conclusion control, governance, equity, publication veto, IP ownership or investment return.

Matching Fund: do not forecast it. New applications are not eligible for the historic GitHub Sponsors Matching Fund.

Private repo rewards: GitHub's automated tier-linked private-repository feature requires an organization-owned private repo. Do not promise automatic access to the current personal-account private canonical repo.

### Rail D — Ko-fi / PayPal
Status: **fallback awaiting support confirmation**.

PayPal Korea materials indicate constraints on domestic Korea-to-Korea PayPal payments while international receipts can be possible. Therefore Ko-fi/PayPal may be useful for international supporters but should not be the only rail until the actual South Korea creator configuration is confirmed.

### Rail E — Patreon / Payoneer
Status: **backup candidate, not yet selected**.

Use only after confirming the live South Korea onboarding path, fees, withdrawal latency, and tax/accounting implications.

## Pure Node invariant
Do not redesign Pure Node every time a payment provider changes.

Keep:
`supporter intent -> payment rail -> settled gross receipt -> FX/fee/refund reconciliation -> PN reference accounting -> public aggregate ledger -> no research-control rights`

The provider is transport. PN is recognition/accounting, not a financial asset.

## Korean legal/tax overlay
A payment provider's label (`sponsor`, `support`, `coffee`, `membership`) does not determine Korean legal/tax classification.

Current Korean Donation Act materials define donation by substance and set a KRW 10,000,000 registration threshold for covered public donation solicitation. Exact applicability, applicant eligibility, and the correct treatment for this research-support model still require fact-specific confirmation.

NTS guidance in the creator context also demonstrates that amounts labelled support can be taxable income depending on the underlying activity. Record gross receipts, FX, fees, refunds, and use of funds from day one.

Do not create fake consideration/rewards merely to change legal labels. Genuine future product/service transactions should be separately accounted for as commercial transactions.

## Launch order
1. Complete BMC South Korea Express onboarding test because it has the best currently documented time-to-first-payout among the candidate micro-support rails.
2. Submit GitHub Sponsors account-side application immediately in parallel; treat it as medium-term recurring runway.
3. Publish the Manifund 30-day bridge proposal.
4. Create a reviewer-safe public OSS repository/artifact for Sponsors eligibility/trust without exposing canonical private research.
5. Keep Ko-fi/PayPal and Patreon/Payoneer as redundancy after live-account verification.
6. As soon as any legal/compatible rail is proven, process a small real payment and reconcile gross -> fees/FX -> net -> PN -> ledger.

## Failure avoidance
- no fake foreign address/company;
- no standalone Korea Stripe assumption;
- no `PN token` or investment language;
- no counting approval/balance as settled cash;
- no fake rewards to evade classification;
- no publication of supporter/KYC/bank/tax data;
- no single provider becoming a permanent point of failure;
- no provider treated as usable merely because a country appears on a support list.