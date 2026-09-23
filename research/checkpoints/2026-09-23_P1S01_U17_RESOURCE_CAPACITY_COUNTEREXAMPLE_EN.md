# P1S01-U17 Resource Capacity Counterexample — English Original 2

Date: 2026-09-23
Evidence class: logical/synthetic counterexample; not empirical validation.

## Completed atomic unit
One counterexample tests the claim that equal information, recovery knowledge, execution authority, and resource accessibility imply equal deep-time optionality, varying only usable resource capacity.

## Observation
Access to a required resource does not establish that enough of it is available to finish recovery.

## Hypothesis
If two systems can access the required resource and have equal execution authority, their recovery optionality is equal.

## Hidden assumption
Accessible resource capacity is sufficient to complete recovery before the irreversible deadline.

## Competing hypothesis
Effective recoverability depends not only on resource accessibility but also on minimum required capacity and throughput before the deadline.

## Strongest counterexample
A and B have identical failure information, detection, recovery knowledge, independent execution authority, access to the same type of recovery resource R, and the same irreversible deadline. Recovery requires 6 units of R. A can use 6 units before the deadline; B can use only 4, with additional supply arriving after the deadline. A completes recovery; B cannot, despite having access to R.

## Weakness
The required and supplied quantities are synthetic. In reality compression, partial recovery, or reprioritization may change requirements. This does not support the claim that more capacity is always better.

## Testable prediction
Holding information, authority, resource type, and accessibility fixed, lowering pre-deadline usable capacity below the recovery threshold removes the completed recovery option.

## Minimum-cost experiment
Set `required=6`, A=`available_before_deadline=6`, B=`available_before_deadline=4`, and compare completion feasibility.

## Verdict
- Resource accessibility: **KEEP (limited descriptor)**
- `Equal access => equal effective optionality`: **KILL**
- Minimum pre-deadline resource capacity/throughput: **KEEP (mechanism candidate)**
- Real-world requirements and substitutability: **HOLD / empirical-operational unresolved**

## Confirmed evidence/counterexample
Resource accessibility and resource sufficiency are distinct variables. If accessible capacity is below the recovery threshold, a nominal option is not a completable option.

## Next single task
Test one counterexample where total pre-deadline resource quantity is equal but different resource arrival-time profiles produce different recovery optionality.