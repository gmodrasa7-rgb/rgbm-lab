# Funding Execution Matrix — 2026-09-14

## Objective

Secure immediate external runway for the researcher while preserving research independence and keeping every funding state evidence-based.

## Verified project evidence now available

- E007 executable exit/consent finite-horizon baseline is merged to `main` via PR #15.
- KF-002 timing variants were added through PR #27.
- PR #28 then **re-audited the timing experiment and found a real asymmetry bug** in the sweep: the prior B-leader half varied the wrong target coordinate.
- The corrected 72-case audit (`kf002-v2-target-symmetric`) reports:
  - 31/72 (43.1%) timing-sensitive by history and/or classification;
  - 17/72 (23.6%) classification-sensitive;
  - A-leading: 13/36 timing-sensitive, 8/36 classification-sensitive;
  - B-leading: 18/36 timing-sensitive, 9/36 classification-sensitive.
- Corrected CI run #157 passed **214 tests plus the timing gate** before merge.
- PR #28 is merged to `main`.
- These are synthetic-model sensitivity measurements, not real-world attack probabilities.
- KF-003–KF-006 remain explicit promotion gates.

## Funding state machine

`Idea -> Candidate -> Draft -> Ready -> Formal Submitted -> Response -> Accepted / Rejected / Withdrawn -> Paid`

A sent inquiry is not counted as funding. A recommendation to apply is not acceptance. A provider's country listing is not proof that the user's actual account has completed payout onboarding. Money remains zero until it is actually received/settled.

## Channel status

| Priority | Channel | Current state | Evidence / next high-value action |
|---|---|---|---|
| P0 | **Pure Node / Buy Me a Coffee** | **Campaign ready; payment rail not yet live** | BMC officially lists South Korea under Stripe Express. A first inquiry and a clarification follow-up were sent asking whether a South Korea individual without standalone Stripe can complete BMC's Express/Connect onboarding. Next: complete the actual BMC payout onboarding in the account; if accepted, activate one small test payment and reconcile it. |
| P0 | **GitHub Sponsors** | **South Korea supported; application not yet submitted** | GitHub Sponsors officially lists South Korea as a recipient region. Personal-account sponsorships have no GitHub sponsorship fee. Profile/tier/application copy is ready in `GITHUB_SPONSORS_PROFILE_DRAFT_2026-09-14.md`. Next: account-side Sponsors application, 2FA/bank/tax/Stripe Connect through GitHub, then approval request. |
| P1 | Manifund | **Formal email/routing submitted; public proposal not yet published** | Matt Brooks / grantmaking.ai recommended posting the funding ask on Manifund. A 30-day public proposal is ready in `MANIFUND_30D_PUBLIC_PROPOSAL.md`. Next: publish the public proposal; only then send Matt the real URL. |
| P1 | BlueDot Rapid / Career Transition | **Application/fit-check emails sent; awaiting formal-route confirmation/response** | Do not count email as acceptance. If a live form is still required, the state remains below `Formal Submitted` until the form is actually submitted. |
| P2 | Ko-fi / PayPal | **Support confirmation pending** | Follow-up sent. PayPal Korea allows international receipts but not Korea-to-Korea PayPal payments. Use only as fallback unless Ko-fi confirms a workable South Korea creator path. |
| P3 | Patreon / Payoneer | **Backup candidate** | Patreon supports non-US creator payouts through location-dependent methods including Payoneer; live South Korea onboarding still must be verified before relying on it. |
| P3 | Additional aligned funders / paid evaluation work | **Candidate discovery** | Prefer tailored, high-fit routes and paid benchmark/evaluation work over mass generic outreach. |

## Pure Node 30-day proof target

- **15,000 PN = KRW 4.5M gross reference value**.
- 1 PN = KRW 300 reference value.
- Use batched payments, not literal 300-won card transactions.
- Support buys continuity, not research conclusions, governance, equity, profit share, publication veto, or IP ownership.
- If support grows beyond the proof target, move into the correct legal/tax/accounting/payment regime and continue scaling rather than imposing an arbitrary cap.

## Research bridge framing

For grant/regrant routes, use the equivalent narrow ask:
- **Minimum:** about USD 3,000 equivalent.
- **Goal:** about USD 4,500 equivalent.
- Purpose: researcher continuity, compute/API, reproducibility, external critique/replication, and public documentation.
- Funding does not purchase a positive conclusion.

## 30-day deliverables

1. KF-003 stochastic enforcement / missed-detection / irreversible-harm variants.
2. KF-004 tie-set / equilibrium-selection sensitivity.
3. KF-005 state-by-state participation vs protected withdrawal.
4. KF-006 copy/substitution baseline.
5. VIS/ACS / relationship-bias experiments only where they remain falsifiable and controlled against sycophancy, identity, and factual-history explanations.
6. Reviewer/replication packet with exact commands, known limitations, correction history, and negative-result reporting rules.

## Outreach rule

Every external pitch should contain three layers in this order:
1. **What already exists:** merged executable artifacts + tests + correction ledger.
2. **What is unknown:** named open kill tests and non-claims.
3. **What the bridge buys:** a fixed 30-day package that can fail cleanly and still produce useful evidence.

Do not lead with universal coexistence claims, AGI claims, personal destiny, or claims that the theory is validated. Lead with the falsifiable benchmark problem and the preserved correction history.

## Current funding truth

- **Confirmed cash secured for this bridge: KRW 0 / USD 0.**
- **Pure Node payment rail: not live.**
- **BMC South Korea individual onboarding: not yet proven in the account.**
- **GitHub Sponsors application: not yet submitted.**
- **Manifund public listing: not yet published.**
- **BlueDot acceptance: not confirmed.**

## Next success event
The next meaningful milestone is not another draft. It is one of:
1. a live South Korea-compatible support URL that can actually settle funds;
2. a formally submitted GitHub Sponsors or Manifund account-side application/proposal;
3. a substantive funder response that advances to review/approval;
4. the **first valid external payment** reconciled into the Pure Node ledger.