# Continuity Execution Update — 2026-09-15

This is an additive update to `capital/CONTINUITY_EXECUTION_BOARD_2026-09-14.md`. It does not overwrite the prior forecast tickets, portfolio rules, failures, or funding-state history.

## Priority reorder

Current execution priority:

1. **activate the shortest verified cash-receipt rails**;
2. **preserve reviewer-visible research integrity / green CI**;
3. **convert the Manifund draft into a real public proposal**;
4. **continue existing grant-response monitoring without duplicate cold outreach**;
5. **maintain Hyundai capital-defense rules without using new leverage or survival cash**.

The reason for the reorder is new evidence on 2026-09-15: Buy Me a Coffee explicitly confirmed South-Korea individual payouts through Stripe Express, while GitHub Sponsors/Stripe separately requested payout details. These may convert faster than institutional grant review, but neither counts as secured cash until payout is actually settled.

## Lane C1 — Buy Me a Coffee

State: **Ready for KYC**.

Evidence:

- Buy Me a Coffee support explicitly confirmed South Korea payout support through Stripe Express;
- individual/non-incorporated creator onboarding is allowed subject to Stripe KYC;
- Korean bank account details are part of the expected onboarding;
- custom support-unit naming and suggested/custom amounts are supported;
- signed webhooks and public aggregate funding reporting are allowed from the platform side.

Remaining blocker is user-only KYC/bank onboarding. No credentials or identity documents belong in the repository.

Launch artifact: `capital/BMAC_LAUNCH_PACK_2026-09-15.md`.

State rule:

`Verified Platform Eligibility -> KYC Started -> KYC Accepted -> Payout Destination Accepted -> Page Live -> Support Event -> Payout Initiated -> Paid/Settled`

Secured funding remains **0** until Paid/Settled evidence exists.

## Lane C2 — GitHub Sponsors

State: **Payout onboarding signal observed; actual sponsor revenue not yet evidenced**.

A Stripe email on 2026-09-15 requested payout information for GitHub Sponsors. The current mailbox search did not show a separate sponsorship-started or sponsor-payment message. Therefore do not infer that money is already owed merely from the onboarding email.

User-only next step: open the authenticated Stripe/GitHub Sponsors payout flow and complete the requested bank/KYC information. Then verify the GitHub Sponsors dashboard for actual sponsorship activity and settled/expected payout amounts.

State must remain separate from Buy Me a Coffee even if both use Stripe infrastructure.

## Lane C3 — Manifund

State: **Ready draft, not Formal Submitted**.

Public evidence checked 2026-09-15 confirms that Manifund currently allows anyone to create a public-benefit project proposal, specify a minimum amount/deadline, sign a grant agreement, and receive funding if the minimum is reached and the project is approved.

The current 30-day bridge draft is preserved in:

- `funding/MANIFUND_30_DAY_BRIDGE_2026-09-15.md`;
- `docs/CONTINUITY_CAPITAL_FUNDING_CONVERSION_PROTOCOL_2026-09-15.md`.

Hard state rule remains: no public Manifund project URL -> not Formal Submitted.

## Lane B — CI integrity

Two earlier 2026-09-15 `research-ci` runs failed during pytest collection because E023 imported `numpy` while those commits installed only `pytest`.

The current workflow now installs `pytest numpy`. Current main commit `690f5f7209ea1e9012a8f3cb73e70f84c76bc508` completed its GitHub Actions `pytest` check successfully on 2026-09-15.

Interpretation:

- earlier failure class: **HARNESS / dependency omission**, not scientific falsification;
- fix: dependency installation added;
- current green CI means the repository's configured software/governance checks pass; it does **not** promote synthetic research claims to scientific truth.

## External funding discovery update

The Manifund AI Safety Funder Bulletin updated 2026-09-01 indicates several still-relevant routes, but many major 2026 AI-safety RFPs have closed. The highest-value current strategy is therefore not broad new cold outreach. Prefer:

1. verified direct-support rails;
2. Manifund public proposal;
3. already-open/rolling pathways and existing applications;
4. new application only when a materially distinct open program with plausible fit and short decision time is verified.

## Anti-Goodhart / anti-self-justification rules

- A donation platform becoming available does not validate Project Intersection.
- A green CI run does not validate Project Intersection.
- An email saying 'update payout details' does not prove there is money to receive.
- A submitted proposal does not equal acceptance.
- Acceptance does not equal Paid/Settled.
- Continuity capital is measured only by actually available, legally usable funds.

## Immediate blockers requiring the account holder

Only these high-priority steps cannot be completed autonomously from the current tool surface:

1. Buy Me a Coffee Stripe Express identity/KYC + Korean bank onboarding;
2. GitHub Sponsors/Stripe payout identity/bank onboarding and dashboard check;
3. final external-form publication of the Manifund proposal, including any required agreement, KYC, tax, or bank fields.

Everything else should continue to be prepared, audited, and monitored without waiting for these actions.
