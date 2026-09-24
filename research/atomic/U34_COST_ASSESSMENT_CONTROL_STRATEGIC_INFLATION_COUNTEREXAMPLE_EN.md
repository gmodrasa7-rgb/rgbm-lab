# U34 — Counterexample: identical cost rules can yield different voluntary-coexistence incentives through assessment/billing control alone

## Atomic unit
One counterexample. Claim type: logical/synthetic + mechanism candidate. This is not empirical validation.

## Observation
U33 showed that asymmetric incidence of stay costs can break participation constraints. Even when incidence, compensation, and exit rules are identical, control over measurement and final billing may be a separate power variable.

## Hypothesis
If rights, procedures, cost-incidence rules, compensation, and exit are identical, voluntary cooperation incentives are identical regardless of who assesses the billable cost.

## Hidden assumption
The billed amount is exogenous and verifiable, so the assessor cannot manipulate inputs to inflate the counterparty's burden for strategic benefit.

## Competing hypothesis
When one party controls cost assessment and billing without independent verification, it can strategically select measurement inputs and increase the burden imposed on the other party under an unchanged rule. Rule symmetry and assessment-power symmetry are distinct.

## Strongest counterexample
A and B have identical W/X rights, stay procedure, true underlying cost `C*=2`, incidence rule `X pays 100% of the verified bill`, compensation `0`, exit payoff `0`, and next-round cooperation benefit `B=3`. The physical event and real cost are identical. Only control over bill finalization differs.

In A, the assessor cannot alter raw records and an independent verifier must reproduce `C*=2` before billing. X therefore bears 2 and receives cooperation payoff `3-2=+1`, which dominates exit 0.

In B, W alone controls assessment inputs and final billing, while X has no independent remeasurement or challenge path. The rule is unchanged, but W can add an unverified indirect cost of 2 and finalize `C_hat=4`. X then receives `3-4=-1`; with costless exit, `0>-1`, so X exits.

Thus identical rights, procedure, incidence formula, compensation, and exit do not guarantee identical voluntary-coexistence incentives. The cost rule must be distinguished from power over the inputs, measurement, and final bill to which the rule is applied.

## Weakness of the counterexample
`C_hat=4` is synthetic, chosen only to flip the participation constraint. Transparent raw records, independent audits, caps, refunds, or competing assessors may constrain inflation in real systems. Conversely, nominally independent verifiers can share data sources or be captured, so formal separation is not sufficient by itself.

## Testable prediction
Hold `B=3`, `C*=2`, incidence, compensation, and exit fixed in a deterministic repeated game. Reproducible independent assessment should yield bill 2 and cooperation; unilateral unverified assessment that permits bill 4 should yield exit. Adding only independent remeasurement plus automatic invalidation of amounts above the verified cost should restore cooperation in B.

## Minimum-cost experiment
Compare A=`immutable raw cost + independent reproduction` with B=`assessor controls inputs + no independent challenge`. Keep true cost 2 and all contractual rules fixed. When the assessor inserts indirect cost 2, record final bill, X's net payoff, and cooperate/exit choice. Then add only independent remeasurement to B and test whether the effect disappears.

## Judgment
- `identical rights + procedure + cost incidence + compensation + exit ⇒ identical voluntary-coexistence incentive`: **KILL**
- cost-incidence formula itself: **KEEP (limited descriptor)**
- assessment-input control × billing-finalization power × independent verification/challenge: **KEEP (mechanism candidate)**
- `independent audit always solves cost manipulation`: **KILL** — capture, common data sources, latency, and audit cost remain.
- magnitude/frequency of strategic cost inflation in reality: **HOLD (empirical)**

## Checkpoint
Next single task: hold rights, procedure, true cost, assessment rule, and independent verification fixed, and vary only who bears verification-request cost or burden of proof; construct one counterexample where the weakest node has a formal challenge right but cannot practically exercise it.