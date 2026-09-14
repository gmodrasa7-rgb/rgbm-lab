# Pure Node payment rail correction — 2026-09-14

## Correction
Do **not** rely on a standalone Korean Stripe merchant account or the direct Stripe plugin as the primary Pure Node rail.

Stripe's public global-availability page does not list South Korea as a standard country for opening a normal Stripe payments account. The earlier suggestion to connect a direct Stripe plugin was therefore not an appropriate Korea launch path.

## Current viable route to test
Buy Me a Coffee's current official payout-country documentation separately lists **South Korea under Stripe Express**. This is a platform/Connect payout route, not the same as independently opening a normal Korean Stripe merchant account.

Operational implication:

`Supporter -> Buy Me a Coffee -> BMC-managed Stripe Express onboarding -> linked Korean bank/card payout`

not:

`Supporter -> our standalone Korean Stripe account`.

## Launch rule
1. Use Buy Me a Coffee's own creator onboarding flow.
2. Select/confirm South Korea inside BMC's payout setup.
3. Complete the Stripe Express onboarding that BMC launches, using true Korean identity/bank details.
4. Do not attempt to create a foreign Stripe business/address to bypass country support.
5. Treat the route as unverified for this applicant until onboarding actually completes and a payout method is accepted.
6. Keep the standalone Stripe plugin out of the critical path.

## Evidence status
- BMC official help currently lists South Korea under Stripe Express payout countries.
- BMC official help says payouts are routed through Stripe Express to the linked bank account/card.
- BMC support inquiry has been sent; no reply has yet been received as of this check.

## Fallback if BMC onboarding rejects the applicant
Do not stop the Pure Node project. Re-evaluate other Korea-compatible creator/support/payment rails and preserve the same PN ledger, public transparency, refund, privacy, and anti-capture semantics while migrating only the payment layer.
