# Pure Node Execution Status — 2026-09-14

## Recheck completed
Fresh official-source checks reconfirmed:
- Buy Me a Coffee lists **South Korea** under Stripe Express payout countries.
- Buy Me a Coffee states a 5% platform fee; Stripe processing is described as 2.9% + USD 0.30 per successful transaction plus a 0.5% payout-processing fee, with additional fees possible for some transaction types.
- Buy Me a Coffee webhooks use a per-webhook signing secret and `x-signature-sha256` HMAC-SHA256 verification.
- Korean Donation Act materials continue to show a KRW 10,000,000+ registration threshold for covered public donation solicitation, and registration requires collection/use planning plus a dedicated-account structure.
- Applicant eligibility is a separate legal gate from whether the research purpose itself qualifies.
- NTS official materials treat online-platform viewer support as a potential income stream for one-person media creators; Project Intersection needs its own fact-specific classification rather than assuming identical treatment.

## Actions completed
1. Pure Node fundraising v0 package merged to `main` through PR #23.
2. Korean compliance gate rechecked and strengthened with an explicit applicant-eligibility gate.
3. NTS tax inquiry script added at `fundraising/NTS_TAX_INQUIRY_SCRIPT.md`.
4. **Buy Me a Coffee support inquiry sent** asking about:
   - South Korean individual independent-researcher onboarding;
   - Stripe Express/KYC requirements;
   - renaming/batching the support unit as `Pure Node`;
   - signed webhook usage;
   - public aggregate transparency reporting;
   - separation of future commercial perks/product sales from Pure Node support.

## Current launch state
`Public copy: READY`
`Static landing prototype: READY`
`Transparency ledger: READY`
`BMC platform eligibility: OFFICIAL COUNTRY SUPPORT CONFIRMED / INDIVIDUAL ONBOARDING CONFIRMATION PENDING`
`Korean donation-law classification: BLOCKING`
`Applicant registration eligibility: BLOCKING IF DONATION-REGISTRATION PATH IS REQUIRED`
`Korean tax/business-registration classification: BLOCKING`
`Real payment activation: OFF`
`Public fundraising promotion: OFF`
`Money collected through Pure Node: KRW 0`

## Next irreversible gate
Do not activate the payment button or broadly solicit money until:
1. BMC/Stripe Express accepts the actual applicant status;
2. Korean donation-law route and applicant eligibility are documented;
3. Korean tax/business-registration treatment is documented;
4. receiving account/recordkeeping/privacy/refund rules are ready.

## Phase-1 proof target after gates pass
- 15,000 PN = KRW 4.5M gross reference value.
- Prefer broad supporter distribution over one dominant donor.
- Track Top-1 and Top-10 concentration, realized fee share, net runway, refunds, and any attempt to influence research conclusions.

## Principle
**Move fast on evidence, infrastructure, and reversible preparation; do not move fast on legally ambiguous receipt of public money.**
