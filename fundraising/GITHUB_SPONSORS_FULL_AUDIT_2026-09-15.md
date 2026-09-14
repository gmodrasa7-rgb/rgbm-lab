# GitHub Sponsors Full Audit — 2026-09-15

Status: **VALID MEDIUM-TERM RAIL / NOT A 30-DAY EMERGENCY CASH RAIL**

## Executive correction
GitHub Sponsors is a strong fit for Project Intersection's long-run funding architecture because South Korea is a supported recipient region, individual sponsorships have no GitHub sponsorship fee, one-time and monthly tiers are supported, and the GitHub identity/provenance layer fits public research artifacts.

However, a critical timing constraint makes it unsuitable as the primary emergency-cash rail: GitHub's current Sponsors Additional Terms state that the **first Sponsored Developer Payment is remitted 60 days after the first sponsorship is initiated**. This probation period applies to all Sponsored Developer Accounts. After that, Stripe Connect payouts are generally sent on the 22nd of the month for the accrued balance, subject to country/cross-border variables.

Therefore:
- apply to GitHub Sponsors now;
- build it as the recurring/provenance rail;
- do **not** count any GitHub Sponsors amount toward the next 30 days of usable runway until money has actually settled;
- keep faster rails and grant routes running in parallel.

## Verified current GitHub facts

### Recipient geography
- South Korea is listed as a supported region for receiving GitHub Sponsors funds.
- A sponsor can be located in any region, subject to GitHub/payment restrictions.

### Eligibility
The sponsored-developer path is for people who contribute value to open-source projects. GitHub explicitly includes contributions beyond code: bug reports, issue triage, documentation, leadership, business development, project management, mentorship, design, and related work.

### Setup / approval
Personal-account setup requires:
- sponsored developer profile;
- sponsorship tiers if desired;
- bank or fiscal-host path;
- tax information;
- 2FA;
- approval request.

If using a bank account, residence region and bank-account region must match. Non-US residents are directed to W-8BEN. GitHub says review may take a few days after `Request approval`.

### Tiers
- Up to 10 one-time tiers and 10 monthly tiers.
- Tier prices are denominated in USD.
- Publishing tiers is optional; custom amounts are also available to sponsors.
- Tier prices cannot simply be edited after publication; retire/recreate instead.

### Fees
- GitHub states that sponsorships from personal accounts have no GitHub sponsorship fee; 100% of that sponsorship amount goes to the sponsored developer/organization before taxes, withholding, FX/bank/payment-side effects.
- Organization-account sponsorships can incur up to 6% GitHub/processing fees.

### First payout timing — critical
- First payment: **60 days after the first sponsorship is initiated**.
- Thereafter Stripe Connect payments are generally initiated on the 22nd for the balance accrued since the previous payout, subject to country/cross-border variables.
- Cross-border minimum payout amounts may apply.
- GitHub does not guarantee Stripe/bank settlement timing.

### Matching Fund
The historic GitHub Sponsors Matching Fund is **not available to new applications**; GitHub states that applications after January 1, 2020 are not eligible. It must not be used in forecasts.

## Current Project Intersection account reality
The connected GitHub account currently exposes only the private canonical repository `gmodrasa7-rgb/rgbm-lab` through the installed GitHub integration. That repository is private and currently has no repository license declared.

This does not prove the user has no other historical open-source contribution elsewhere, but it means the currently connected project evidence is not yet a strong public OSS Sponsors profile by itself.

### Recommended repository split
Do not make the canonical private research repository public merely to improve Sponsors eligibility.

Use:
- `rgbm-lab` — private canonical research, full lineage, private/sensitive operational material;
- a separate public reviewer-safe repository — reproducible E007 subset, selected failure ledger, public docs, minimal VIS/ACS/RICT artifacts, and sponsor/public-transparency material.

A public repo should have an intentional license. A public GitHub repository without a license should not be treated as fully open source merely because its source is visible.

## Pure Node semantics on GitHub Sponsors
Do **not** describe Pure Nodes as utility tokens, cryptocurrency, securities, tradable units, or purchased assets. GitHub Sponsors Additional Terms prohibit fundraising involving ICOs, utility tokens, cryptocurrency, securities/equity/investment offers and deceptive fundraising.

Use this language instead:

> Pure Node (PN) is a non-transferable recognition/accounting reference used by Project Intersection to summarize voluntary support. It has no market value, redemption right, governance right, profit claim, investment return, or product entitlement.

GitHub tier pricing should be direct USD support amounts. PN credit can be calculated afterwards using a published reference/FX rule. Avoid wording such as `buy 100 PN` or `PN token`.

Recommended tier labels:
- Small Support — USD 3 one-time/monthly
- Supporting Node — USD 10
- Research Continuity — USD 30
- Strong Continuity — USD 100
- Major Independent Support — USD 300

All tiers: no conclusion control, publication veto, equity, IP ownership, governance vote, guaranteed access, or promised financial return.

## Private-repository reward caveat
GitHub's built-in ability to attach a private repository to a sponsorship tier requires the repository to be **private and organization-owned** with admin access. The current canonical `rgbm-lab` is a personal-account private repository, so do not promise automated private-repo tier access through this feature.

No private research access is needed for the Pure Node model anyway; public/reviewer-safe outputs are the correct default.

## Sponsor privacy / records
GitHub lets sponsors choose whether sponsorship is public. Do not promise publication of supporter identity by default. Node Constellation must remain opt-in and separate from GitHub's sponsor privacy choice.

Retain transaction/accounting records sufficient for tax and transparency reconciliation, while never publishing KYC, bank, tax-form, or private sponsor information.

## Korean legal/tax overlay
GitHub's word `sponsorship` does not itself decide Korean legal or tax classification.

Current Korean Donation Act materials define donation substantively as a contribution of property without consideration for listed public-interest purposes, including advancement of science. Covered public solicitation planned at KRW 10,000,000 or more requires registration under the current Act/Enforcement Decree. The exact applicability, applicant eligibility, and treatment of Project Intersection still require fact-specific confirmation.

NTS guidance for one-person media creators also shows an important substance-over-label principle: money called `support` or `voluntary subscription` can still be taxable income depending on the activity. Project Intersection should therefore record gross receipts, FX, platform/payment deductions, refunds, and use of funds from day one rather than assuming `sponsorship = tax free`.

Do not manufacture fake rewards merely to avoid donation classification. If a real paid product/service is later offered, account for it as a genuinely separate commercial transaction.

## Emergency vs durable funding architecture
### 0–30 day usable cash
Priority is speed to settlement, not platform prestige.

**Ko-fi / PayPal international — potentially fastest if actual account test passes**
- Ko-fi official guidance says payments go directly to the creator's PayPal/Stripe account with no Ko-fi payout wait.
- PayPal Korea says Korea-registered accounts cannot transact with other Korea-registered PayPal accounts, but can receive payments from customers outside Korea.
- PayPal Korea documents local-bank withdrawal generally in 3–5 business days, subject to account eligibility/review.
- Ko-fi/PayPal therefore cannot solve Korean domestic support, and PayPal can place new/unusual receipts on hold. Actual bank-link, receipt, and withdrawal must be tested.

**Buy Me a Coffee / Stripe Express — strong parallel route**
- BMC lists South Korea as a Stripe Express payout country.
- First payout verification may take roughly 7–14 days plus bank settlement.
- BMC has better card/Apple Pay/Google Pay reach and supports guest one-time support, but actual South Korea individual onboarding remains unproven in the user's account.

**Manifund / fast grants — parallel larger-capital route**
- Slower/less certain than direct payment if review is needed, but potentially much larger per decision.

### 30–90+ day recurring independence
1. GitHub Sponsors.
2. Diversified Pure Node rails.
3. Grants / paid evaluation / non-exclusive research contracts.

GitHub Sponsors should still be applied for immediately because approval + first-sponsor + 60-day clock can run while emergency channels operate.

## Launch decision
**KEEP GitHub Sponsors, change its role.**

Previous hypothesis: `GitHub Sponsors may be the best P0 emergency payment rail.`

Corrected conclusion: `GitHub Sponsors is probably the strongest medium-term recurring/provenance rail, but the mandatory first-payment probation makes it a poor solution for the immediate 30-day cash crisis.`

## Required account-side actions
These require the account holder and cannot safely be delegated:
1. Enable/confirm GitHub 2FA.
2. Start `GitHub Sponsors -> Get sponsored` for the personal account.
3. Enter accurate residence/contact information.
4. Select bank/fiscal-host path deliberately; if bank, use a bank account in the matching residence region.
5. Complete Stripe recipient/Connect onboarding presented inside GitHub.
6. Complete W-8BEN / other requested tax forms accurately.
7. Request approval.
8. Create at least one reviewer-safe public OSS repository/artifact with an explicit license before or during profile review.
9. In parallel, test Ko-fi/PayPal with the real Korean account/bank path and BMC Express with the real South Korea onboarding flow.

## Metrics
Do not count `application submitted`, `profile approved`, `sponsor charged`, or `GitHub balance` as usable runway.

Track separately:
- Sponsors application submitted date
- approval date
- first sponsor initiated date
- 60-day first-payout eligibility date
- gross sponsorship balance
- actual payout initiation date
- bank settlement date
- FX / deductions / withholding
- net usable cash
- sponsor concentration
- share of total runway provided by GitHub Sponsors

Success is **settled, usable, diversified runway**, not a sponsor-profile badge.