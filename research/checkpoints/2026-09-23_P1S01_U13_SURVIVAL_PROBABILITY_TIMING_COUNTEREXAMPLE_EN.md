# P1S01-U13 Counterexample to Scalar Substitute-Path Survival Probability — English Original 2

Date: 2026-09-23
Evidence grade: logical/synthetic counterexample; not empirical validation.

## Completed atomic unit
One counterexample: tested the claim that adding a single future survival probability for substitute path Q is sufficient to represent deep-time optionality.

## Observation
U12 showed that present substitutability does not guarantee future substitutability. But supplementing it with one scalar survival probability still erases the relation between failure-time distribution and an irreversible deadline.

## Hypothesis
If two systems have the same `P(Q survives to T)=p` at evaluation time T, the optionality supplied by Q can be treated as equivalent.

## Hidden assumption
The same terminal survival probability is assumed to preserve the same recovery opportunity regardless of when failure occurs.

## Competing hypothesis
Optionality depends not only on terminal probability but on the position of the failure-time distribution relative to the deadline for recovery or migration.

## Strongest counterexample
A and B are synthetic systems with `T=10` and `P(Q survives to 10)=0.5`.

- A: on the failure branch, Q fails at `t=2`.
- B: on the failure branch, Q fails at `t=9`.
- Both have the same terminal survival probability, 0.5.
- Migration to independent substitute R takes 3 hours after Q failure is observed.
- The irreversible deadline for completing migration is `t=6`.

A's failure is exposed at t=2, allowing migration to finish by t=5. B's failure appears at t=9, after the deadline. Thus the reachable option set on failure branches differs despite identical terminal p. Scalar p is not a sufficient statistic for deep-time optionality.

## Weakness of the counterexample
The probability and failure times are synthetic. Real failure distributions, detection delays, migration times, and deadlines require empirical estimation. The counterexample does not rule out unobserved substitutes in an open world.

## Testable prediction
Holding terminal survival probability fixed while moving only the failure-time distribution across the deadline changes the fraction of failure branches on which migration can finish before irreversibility.

## Minimum-cost experiment
Use a discrete-time toy simulator with two equally weighted branches for each system: survive/fail. Set failure time A=2 and B=9, migration time=3, deadline=6. Evaluate `failure_time + migration_time <= deadline` on each failure branch. If only A passes, the scalar terminal-survival sufficiency claim fails.

## Verdict
- Use survival probability p at a specified evaluation time as a limited risk descriptor: **KEEP**
- `same p ⇒ same deep-time optionality`: **KILL**
- Preserve failure-time distribution, detection delay, migration time, and irreversible deadline jointly: **KEEP (mechanism candidate)**
- Real failure distributions and deadlines: **HOLD / empirical-operational unresolved**

## Confirmed evidence/counterexample
Synthetic systems with the same `P(Q survives to T)` can retain different recovery options when failure becomes observable early enough versus after an irreversible deadline. A terminal survival-probability scalar erases this temporal structure.

## Single task for next run
Test one counterexample in which the failure-time distribution is also identical but different failure-detection delays produce different optionality.