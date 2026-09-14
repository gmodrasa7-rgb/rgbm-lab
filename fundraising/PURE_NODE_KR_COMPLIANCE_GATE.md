# Pure Node — Korea Compliance Gate

This file is an operational checklist, not legal advice. Do not activate broad public fundraising until each blocking item has a documented answer.

## Recheck — 2026-09-14
Fresh official-source checks reconfirmed:
- Buy Me a Coffee currently lists **South Korea** under Stripe Express payout countries.
- Buy Me a Coffee currently states a 5% platform fee; Stripe processing is described as 2.9% + USD 0.30 per successful transaction plus a 0.5% payout-processing fee, with additional charges possible for some transaction types.
- Buy Me a Coffee webhooks currently use a per-webhook signing secret and `x-signature-sha256` HMAC-SHA256 verification.
- Korean Donation Act materials continue to show a KRW 10,000,000+ registration threshold for covered public donation solicitation, with a collection/use plan and dedicated-account requirements.
- Registration eligibility is a separate gate from project-purpose eligibility. The current Act includes disqualification categories for applicants; therefore applicant status must be checked before relying on a registration path.

## Known current facts to verify again at launch
- Korean public donation solicitation can trigger registration requirements at KRW 10,000,000+ for a campaign under the Donation Act framework.
- Classification depends on the real substance of the transaction, not on calling it a `Pure Node`, `tip`, `support`, or `chip`.
- Buy Me a Coffee currently lists South Korea as a Stripe Express payout country.
- Buy Me a Coffee may require identity/business/payout/KYC information during onboarding.
- PayPal Korea states domestic Korea-to-Korea payments between Korean PayPal accounts are not processed; international receipts can still be possible.

## Blocking questions
### A. Legal character of the payment
Document whether Pure Node receipts are treated as:
- donation/gift;
- creator support/tip;
- membership;
- commercial reward/preorder;
- miscellaneous income/business income;
- another category.

Do not mix categories silently. If a supporter receives guaranteed material goods/value, separate that transaction from pure support.

### B. Donation Act
- Is the planned public solicitation within scope?
- If yes, does the research purpose qualify for the applicable public-interest registration route?
- If yes, is the proposed applicant legally eligible to register under the current Act?
- What registration authority applies?
- What dedicated-account, disclosure, reporting, expense-limit, and audit obligations apply?
- Is founder/researcher compensation an allowable project-use expense, fundraising expense, or another category?
- Are foreign-platform receipts included in the relevant campaign amount for registration/recordkeeping purposes?

### C. Tax
- What Korean income classification applies to one-time and recurring support?
- When does business registration become required or operationally preferable?
- What VAT obligations arise, if any, for support vs memberships vs future product rewards?
- What records must be retained for foreign-currency receipts and platform fees?

### D. Payment/KYC
- Complete Buy Me a Coffee + Stripe Express onboarding honestly using the actual legal status.
- Do not invent a foreign business or address.
- Confirm whether an individual independent researcher is accepted in South Korea under the actual onboarding flow.
- Confirm supported Korean payout bank method.
- Confirm settlement currency and FX behavior.
- Record fee schedules and payout timing.

### E. Privacy
Before public supporter profiles:
- explicit opt-in for profile publication;
- separate public pseudonym from payment/KYC identity;
- retention/deletion policy;
- no email/legal name/payment details in public ledger;
- process for profile correction/removal.

### F. Consumer protection
If supporter perks become guaranteed economic value, products, preorders, memberships, or paid access:
- publish refund/cancellation terms;
- classify as commercial/reward transaction where appropriate;
- disclose delivery conditions and timing;
- do not call guaranteed goods a donation merely to avoid commercial obligations.

## Operational thresholds
### Before first live payment
Must be green:
- payout/KYC works for the real applicant status;
- receiving account identified;
- applicant eligibility under any relied-on donation-registration path checked;
- tax recordkeeping method ready;
- privacy notice ready;
- refund policy ready;
- public ledger ready;
- PN non-investment wording visible.

### At KRW 7.5M gross-reference cumulative support
If donation-law/tax classification is still unresolved:
- pause paid promotion;
- do not intentionally push campaign toward KRW 10M+;
- obtain a documented route before scaling.

This is a conservative governance brake, not a statement that all activity below KRW 10M is automatically outside every law, tax, or platform rule.

### Before product-linked benefits
Complete a separate consumer/tax classification review.

## Evidence log
| Question | Status | Evidence/source | Date checked | Owner | Next action |
|---|---|---|---|---|---|
| BMC Korea payout eligibility | Official list reconfirmed; applicant onboarding still untested | BMC supported-country help | 2026-09-14 | Project | Obtain BMC support confirmation + test onboarding |
| BMC fee model | Reconfirmed | BMC fee help | 2026-09-14 | Project | Keep PN batched; measure realized fee share |
| BMC webhook signing | Reconfirmed | BMC webhook help | 2026-09-14 | Project | Implement HMAC-SHA256 verification before launch |
| Donation Act threshold | Threshold reconfirmed; campaign applicability unresolved | Korean law | 2026-09-14 | Project | Determine transaction/campaign classification |
| Applicant eligibility for registration | Blocking check added | Korean law | 2026-09-14 | Project | Verify before relying on registration route |
| Tax treatment | Unknown | — | — | Project | Resolve before broad launch |
| Privacy notice | Draft needed | — | — | Project | Draft |

## Non-negotiable
**No legal label-shopping.** The system must classify money by what it actually is and publish transfers honestly.
