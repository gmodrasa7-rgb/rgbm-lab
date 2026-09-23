# P1S01-U18 Resource Arrival Timing Profile Counterexample — English Original 2

Date: 2026-09-23
Evidence grade: logical/synthetic counterexample; not empirical validation.

## Completed atomic unit
One counterexample: tested the claim that equal total resources available before a deadline imply equal deep-time optionality, varying only the resource arrival-time profile.

## Observation
The same total resource can fail to preserve a recovery option if it arrives after a prerequisite stage needs it.

## Hypothesis
If all resources required for recovery arrive before the final deadline, the temporal supply profile does not affect optionality.

## Hidden assumption
Recovery can consume resources at arbitrary times and has no stage-specific minimum resource requirements or sequential processing durations.

## Competing hypothesis
Effective recoverability must preserve the coupling between stage-specific requirements and resource arrival times, not only total resources before the final deadline.

## Strongest counterexample
A and B have identical information, authority, resource type, total resource R=6 available before the final deadline, and final deadline t=6. Recovery consists of sequential stages X and Y. X requires 3 units of R and duration 2; Y can start only after X, requires another 3 units, and duration 2. A receives 3 units at t=2 and 3 at t=4, completing X at t=4 and Y at t=6. B receives all 6 units at t=4. Its total before the deadline is identical, but X finishes only at t=6 and Y must start afterward, missing the deadline. Thus equal total resources before the deadline do not imply equal optionality.

## Weakness of counterexample
Sequential dependency and processing durations are synthetic. Parallelization or substitutable resources could change a real system's result. This does not establish that earlier supply is universally superior.

## Testable prediction
Holding total resource and deadline fixed, shifting only the arrival of a prerequisite stage's minimum resource beyond its critical time can eliminate the completion option.

## Minimum-cost experiment
Set `deadline=6`, `X: need=3,duration=2`, `Y: need=3,duration=2, after=X`; A supply=`(t2,3),(t4,3)`, B supply=`(t4,6)`, and compare completion feasibility.

## Verdict
- Total resources before deadline: **KEEP (limited descriptor)**
- `equal total before deadline => equal effective optionality`: **KILL**
- stage requirements × arrival timing × processing duration: **KEEP (mechanism candidate)**
- real-world supply/dependency distributions: **HOLD / empirical-operational unresolved**

## Confirmed evidence/counterexample
Resource sufficiency is not solely a function of total quantity. Even with identical totals, failure to receive resources before a prerequisite stage can erase the time window for downstream stages.

## Single task for next run
Test one counterexample where total resources and arrival-time profiles are identical, but persistence/revocability of resource-use rights alone changes recovery optionality.
