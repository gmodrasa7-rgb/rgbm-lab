# P1S01-U19 Resource-Use Right Revocability Counterexample — English Original 2

Date: 2026-09-23
Evidence grade: logical/synthetic counterexample; not empirical validation.

## Completed atomic unit
One counterexample: tested whether recovery optionality can differ solely because of persistence/revocability of resource-use rights while resource quantity and arrival-time profile are identical.

## Observation
Even when identical physical resources arrive, their existence can diverge from effective recoverability if use rights can be externally revoked before recovery completes.

## Hypothesis
If resources required for recovery arrive in identical quantities at identical times, recovery optionality is identical.

## Hidden assumption
Use rights over arrived resources persist for the required interval and cannot be unilaterally revoked by an external actor before recovery completes.

## Competing hypothesis
Effective recoverability depends not only on quantity and arrival timing but also on persistence and revocation conditions of resource-use rights during the required work interval.

## Strongest counterexample
A and B have identical information, action authority, recovery procedure, and deadline t=6; both receive R=6 at t=2. Recovery requires continuous use of R=6 from t=2 through t=6. A's use right is independently guaranteed through t=6. B's use right is revocable at any time by external controller C, and C revokes it at t=3. Quantity and arrival timing are identical, but A completes recovery at t=6 while B's recovery stops at t=3. Therefore identical resource quantity and arrival profiles do not imply identical optionality.

## Weakness of counterexample
The revocation event and continuous-use requirement are synthetic. In real systems, substitute resources, advance replication, revocation grace periods, or preservation of partial progress could change the outcome. Mere revocability also does not imply actual revocation, so the existence of revocation authority must be separated from a revocation event or its risk distribution.

## Testable prediction
Holding quantity, arrival timing, and work requirements fixed, actual revocation of a required resource-use right during the critical work interval can erase a completion path relative to a non-revoked condition.

## Minimum-cost experiment
Fix `deadline=6`, `R=6@t2`, and work=`continuous R=6 required from t2..t6`. Compare A=`lease_until=t6` with B=`revocable, revoke_at=t3` for completion feasibility.

## Verdict
- Resource quantity and arrival profile: **KEEP (limited descriptors)**
- `same quantity + arrival profile => same effective optionality`: **KILL**
- persistence/revocation conditions of use rights: **KEEP (mechanism candidate)**
- `revocability exists => recovery fails`: **KILL** — requires an actual revocation event or risk model
- real-world revocation frequency, substitutes, and enforceability: **HOLD / empirical-operational unresolved**

## Confirmed evidence/counterexample
Physical availability of a resource and the right to actually use it for the required duration are distinct variables. Revocation authority itself must not be promoted into an observed revocation event.

## Single task for next run
Test one counterexample where resource quantity, arrival profile, and stated persistence of use rights are identical, but enforceability of those rights or susceptibility to external coercive blocking alone changes recovery optionality.