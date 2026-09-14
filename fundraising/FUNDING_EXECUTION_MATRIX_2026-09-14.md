# Funding Execution Matrix — updated 2026-09-15

## Objective
Secure immediate external runway for the researcher while preserving research independence and keeping every funding state evidence-based.

## Verified project evidence now available
- E007 executable exit/consent finite-horizon baseline is merged to `main` via PR #15.
- KF-002 timing variants were added through PR #27.
- PR #28 re-audited the timing experiment and found a real asymmetry bug in the prior sweep.
- The corrected 72-case audit (`kf002-v2-target-symmetric`) reports 31/72 timing-sensitive by history/classification and 17/72 classification-sensitive.
- Corrected CI run #157 passed 214 tests plus the timing gate before merge.
- PR #28 is merged to `main`.
- These are synthetic-model sensitivity measurements, not real-world attack probabilities.
- KF-003–KF-006 remain explicit promotion gates.

## Funding state machine
`Idea -> Candidate -> Draft -> Ready -> Formal Submitted -> Response -> Accepted / Rejected / Withdrawn -> Charged/Allocated -> Paid/Settled`

A sent inquiry is not funding. A recommendation to apply is not acceptance. A provider's country listing is not proof that the actual account has completed payout onboarding. A sponsor being charged or a platform balance appearing is not the same as usable bank cash.

## Channel status
| Priority | Channel | Current state | Timing / next high-value action |
|---|---|---|---|
| P0 | **Ko-fi / PayPal international** | Ko-fi support replied; PayPal account-side test still required | Ko-fi sends supporter payments directly to PayPal with no Ko-fi payout wait. PayPal Korea says Korea accounts can receive international payments but not Korea-to-Korea PayPal payments; local-bank withdrawal is documented at roughly 3–5 business days after withdrawal request, subject to review/eligibility. Test bank link + small international receipt + withdrawal. |
| P0 | **Pure Node / Buy Me a Coffee** | Campaign ready; actual South Korea onboarding not yet proven | BMC lists South Korea under Stripe Express and documents first-payout verification around 7–14 days, plus bank settlement. Complete actual account onboarding; if accepted, run a small real payment and reconcile settlement. |
| P0 | **Manifund 30-day bridge** | Formal routing emails sent; public proposal not yet published | Matt Brooks / grantmaking.ai recommended posting the funding ask on Manifund. Publish `MANIFUND_30D_PUBLIC_PROPOSAL.md` through the actual platform flow. |
| P0/P1 | **Fast aligned grants / paid evaluation** | Several drafts/outreach routes exist; no cash secured | Optimize for formal submission and time-to-decision, not prestige. |
| P1 | **GitHub Sponsors** | South Korea supported; application not yet submitted | Apply immediately, but do not count it as 30-day cash. GitHub's current terms impose a 60-day delay after the first sponsorship is initiated before the first developer payment. Use as durable recurring/provenance rail. |
| P3 | Patreon / Payoneer | Backup candidate | Verify South Korea live onboarding, fees and payout latency before relying on it. |

## Ko-fi / PayPal audit correction
The previous `fallback only` classification was too weak.

Official Ko-fi materials state that supporter payments go directly to the creator's PayPal or Stripe account; Ko-fi does not hold a balance or impose a payout schedule. Ko-fi Free can be configured so one-time tips have 0% Ko-fi platform fee, while PayPal processing/cross-border/FX fees still apply.

PayPal Korea explicitly states:
- Korea-registered PayPal accounts cannot send to or receive from other Korea-registered PayPal accounts;
- they can continue to receive payments from customers outside Korea;
- local KRW bank withdrawal is available in supported account configurations and is generally documented as 3–5 business days;
- account reviews/holds can still delay availability.

Therefore this is potentially the fastest international-support rail, but it is not a domestic Korean-support rail and must pass the user's real account/bank test before promotion.

## GitHub Sponsors audit correction
GitHub Sponsors has genuine advantages:
- South Korea is supported for recipients.
- Open-source contribution eligibility includes code, documentation, issue/project management, leadership, design and other contribution types.
- one-time and monthly tiers are supported.
- personal-account sponsorships have no GitHub sponsorship fee before tax/payment-side effects.
- GitHub approval may take a few days.
- GitHub provenance makes it unusually good for evidence-backed research support.

But it is not the immediate survival bridge: first payout is subject to a 60-day probation after the first sponsorship begins.

The historic GitHub Sponsors Matching Fund must not be included in projections; new applications are no longer eligible.

## Current GitHub public-evidence gap
The connected canonical repository `gmodrasa7-rgb/rgbm-lab` is private. Do not make it public wholesale for fundraising.

Create a separate reviewer-safe public OSS repository/artifact with an intentional license. Candidate public contents:
- bounded E007 benchmark/timing correction;
- selected failure/correction ledger;
- RICT specification;
- reviewer-safe VIS/ACS harness;
- public research-method note;
- Pure Node transparency/governance copy.

## Pure Node 30-day proof target
- 15,000 PN = KRW 4.5M gross reference value.
- 1 PN = KRW 300 reference/accounting value only.
- PN is non-transferable and has no market/redemption/governance/profit/investment/product-entitlement rights.
- Use actual currencies for payment and calculate PN recognition after settlement under a public rule.
- Never market `PN token` or imply people are buying an asset.
- Support buys continuity, not research conclusions, governance, equity, profit share, publication veto, or IP ownership.
- If support grows, move into the appropriate legal/tax/accounting/payment structure and continue scaling rather than imposing an arbitrary ceiling.

## Korean legal/tax gate
Platform terminology does not override Korean substance-based rules.

Current Donation Act materials define donation as property contributed without consideration for covered public-interest purposes and set a KRW 10,000,000 registration threshold for covered public solicitation. Science advancement is among the enumerated public-interest purposes, but exact applicability and applicant eligibility for this project still need fact-specific confirmation.

NTS creator guidance also shows that amounts labelled `support` or `voluntary subscription` can be taxable income depending on the activity. Record gross receipts, currency/FX, payment/platform deductions, refunds and uses from the first transaction.

Do not create fake rewards merely to change classification.

## Research bridge framing
For grant/regrant routes:
- Minimum: about USD 3,000 equivalent.
- Goal: about USD 4,500 equivalent.
- Purpose: researcher continuity, compute/API, reproducibility, external critique/replication, and public documentation.
- Funding does not purchase a positive conclusion.

## 30-day deliverables
1. KF-003 stochastic enforcement / missed-detection / irreversible-harm variants.
2. KF-004 tie-set / equilibrium-selection sensitivity.
3. KF-005 state-by-state participation vs protected withdrawal.
4. KF-006 copy/substitution baseline.
5. VIS/ACS / relationship-bias experiments only where falsifiable and controlled against sycophancy/identity/factual-history explanations.
6. Reviewer/replication packet with exact commands, limitations, correction history and negative-result rules.

## Outreach rule
Every external pitch should contain:
1. what already exists — executable artifacts/tests/correction ledger;
2. what is unknown — named kill tests/non-claims;
3. what the bridge buys — a fixed package that can fail cleanly and still produce useful evidence.

Do not lead with universal coexistence claims or validation claims. Lead with the falsifiable benchmark problem and preserved correction history.

## Current funding truth
- Confirmed settled cash secured for this bridge: **KRW 0 / USD 0**.
- Ko-fi/PayPal international path: plausible and potentially fast, but actual user's PayPal/bank receipt-withdrawal test not complete.
- BMC South Korea individual onboarding: not yet proven in the actual account.
- GitHub Sponsors application: not yet submitted.
- GitHub Sponsors first payout: cannot be assumed before its 60-day first-payment probation after first sponsorship.
- Manifund public listing: not yet published.
- BlueDot/AIAF/etc acceptance: not confirmed.

## Next success events
1. a Korea-compatible rail passes actual account/KYC/payment/bank settlement test;
2. first valid payment settles and is reconciled;
3. Manifund public proposal becomes live;
4. GitHub Sponsors application is formally submitted and a reviewer-safe public OSS artifact is live;
5. a funder response advances to review/approval/payment.

The P0 metric remains **net usable runway added before the crisis window closes**, not the number of profiles, drafts, applications or platform balances.