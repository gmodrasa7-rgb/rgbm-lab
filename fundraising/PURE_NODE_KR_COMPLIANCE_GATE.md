# Pure Node — Korea Compliance Gate

This file is an operational checklist, not legal advice. The objective is **scale-through compliance**: do not impose an arbitrary fundraising ceiling, but do not continue a solicitation on a legal/payment rail after that rail ceases to be valid.

## Recheck — 2026-09-14
Fresh official-source checks reconfirmed:
- Buy Me a Coffee currently lists **South Korea** under Stripe Express payout countries.
- Buy Me a Coffee currently states a 5% platform fee; Stripe processing is described as 2.9% + USD 0.30 per successful transaction plus a 0.5% payout-processing fee, with additional charges possible for some transaction types.
- Buy Me a Coffee webhooks currently use a per-webhook signing secret and `x-signature-sha256` HMAC-SHA256 verification.
- Korean Donation Act materials show that covered public donation solicitation with a **planned fundraising target of KRW 10,000,000 or more** requires registration before solicitation, with a collection/use plan and dedicated-account requirements.
- Registration eligibility and permitted purpose are separate gates. The current Act includes applicant disqualification rules and purpose requirements; do not assume eligibility from the threshold alone.

## Scale principle
**No arbitrary 7.5M stop. No "collect first, legalize later" either.**

If Pure Node grows rapidly, the project should change operational mode before the current legal/payment classification stops being valid:

`support rail -> compliance trigger -> registered/qualified rail or correctly classified commercial/creator-support rail -> continue scaling`

The goal is continuous acceptance through a lawful, documented route rather than intentionally suppressing successful demand.

## Known current facts to verify again at launch
- Korean public donation solicitation can trigger registration requirements at KRW 10,000,000+ for a covered campaign; official 1365 guidance frames the test around the planned campaign amount and says registration is required before fundraising when the target is KRW 10,000,000 or more.
- Classification depends on the substance of the transaction, not on calling it a `Pure Node`, `tip`, `support`, or `chip`.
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

## Operational transition triggers
### Before first live payment
Must be green:
- payout/KYC works for the real applicant status;
- receiving account identified;
- baseline tax recordkeeping method ready;
- privacy notice ready;
- refund policy ready;
- public ledger ready;
- PN non-investment wording visible;
- initial legal classification documented well enough to know which operating rail is being used.

### If growth trajectory could move the campaign into KRW 10M+ covered public solicitation
Do **not** use a fixed 7.5M fundraising brake. Instead immediately execute the scale-through path:
1. determine whether the existing Pure Node rail is legally a covered donation solicitation or another payment category;
2. if covered and the planned/continued campaign enters the registration regime, prepare and obtain the required registration before continuing that solicitation mode;
3. if not covered because the actual transaction is creator support/business income/another category, document that classification and satisfy the corresponding tax/consumer/accounting duties;
4. if the current platform/account cannot support the compliant structure, migrate new receipts to a compliant rail rather than disguising the transaction or silently exceeding the applicable regime;
5. keep the public ledger continuous across the transition.

The success criterion is **no avoidable interruption caused by our own arbitrary ceiling**, while still refusing illegal or misclassified collection.

### Before product-linked benefits
Complete a separate consumer/tax classification review and ledger the commercial transaction separately.

## Scaling architecture
Prepare in advance so fast growth is absorbed rather than rejected:
- dedicated receiving/accounting ledger;
- versioned campaign terms and purpose;
- supporter/refund/fee reconciliation;
- registration-ready collection/use plan if the donation-law route applies;
- business/tax route ready if support is classified as creator/business income;
- separate commercial ledger for guaranteed goods or paid access;
- public disclosure of any rail/classification change;
- no retroactive relabeling of prior receipts to dodge obligations.

## Evidence log
| Question | Status | Evidence/source | Date checked | Owner | Next action |
|---|---|---|---|---|---|
| BMC Korea payout eligibility | Official list reconfirmed; applicant onboarding still untested | BMC supported-country help | 2026-09-14 | Project | Obtain BMC support confirmation + test onboarding |
| BMC fee model | Reconfirmed | BMC fee help | 2026-09-14 | Project | Keep PN batched; measure realized fee share |
| BMC webhook signing | Reconfirmed | BMC webhook help | 2026-09-14 | Project | Implement HMAC-SHA256 verification before launch |
| Donation Act threshold/registration timing | Reconfirmed: covered campaign target KRW 10M+ requires registration before solicitation | Korean law + 1365 guide | 2026-09-14 | Project | Determine transaction/campaign classification and registration route before scale crosses into that regime |
| Applicant eligibility for registration | Blocking check added | Korean law | 2026-09-14 | Project | Verify before relying on registration route |
| Tax treatment | Unknown | — | — | Project | Resolve and document operating classification |
| Privacy notice | Draft needed | — | — | Project | Draft |

## Non-negotiable
**No legal label-shopping and no arbitrary success ceiling.** Classify money by what it actually is, migrate to the correct structure as scale grows, and publish transfers honestly.
