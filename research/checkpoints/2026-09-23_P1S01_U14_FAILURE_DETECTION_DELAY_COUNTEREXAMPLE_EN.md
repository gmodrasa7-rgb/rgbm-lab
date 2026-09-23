# P1S01-U14 Failure Detection Delay Counterexample — English Original 2

Date: 2026-09-23
Evidence grade: logical/synthetic counterexample; not empirical validation.

## Completed atomic unit
One counterexample: tested the claim that identical failure-time distributions imply equivalent deep-time optionality.

## Observation
U13 showed that failure-time distributions preserve more information than endpoint survival probability. But recovery action may begin only after failure is detected, not when failure physically occurs.

## Hypothesis
If two systems have identical failure-time distributions, migration time, and irreversible deadline, their optionality is equivalent.

## Hidden assumption
Failure occurrence and detection are effectively simultaneous, or detection delay is identical across systems.

## Competing hypothesis
Recoverability depends on the joint relation among failure time, `detection time = failure time + detection delay`, migration time, and deadline.

## Strongest counterexample
A and B have exactly the same failure-time distribution. Use a deterministic special case: both have `t_fail=2`, `T_migrate=3`, and irreversible deadline `t_deadline=6`.

- A: detection delay 0 -> `t_detect=2`; migration completes at `2+3=5 <= 6`.
- B: detection delay 2 -> `t_detect=4`; migration completes at `4+3=7 > 6`.

Despite identical failure occurrence and migration capability, detection delay alone lets A migrate to an independent path while B crosses the irreversible deadline. Failure-time distribution alone is therefore not a sufficient statistic for deep-time optionality.

## Weakness
Detection delays are synthetically fixed. Real detection-delay distributions, false positives/negatives, and post-detection action delays require empirical measurement. This counterexample does not establish any particular real-world delay.

## Testable prediction
With failure time, migration time, and deadline fixed, increasing detection delay removes the recovery option when `t_fail + T_detect_delay + T_migrate <= t_deadline` changes from true to false.

## Minimum-cost experiment
Set A/B to `t_fail=2`, `T_migrate=3`, `deadline=6`, changing only detection delay: A=0, B=2. Evaluate `t_fail + detection_delay + migration_time <= deadline`. If only A is true, failure-time-distribution sufficiency fails.

## Verdict
- Failure-time distribution as a limited risk descriptor: **KEEP**
- `same failure-time distribution => same deep-time optionality`: **KILL**
- Preserve detection delay as an independent variable in recovery-path timing: **KEEP (mechanism candidate)**
- Real detection-delay and false-positive/false-negative distributions: **HOLD / empirical-operational unresolved**

## Confirmed evidence/counterexample
Even with identical failure-time distributions, different detection delays can change the effective action time and therefore the reachable option set before an irreversible deadline.

## Single task for next run
Test one counterexample where failure time and detection delay are identical but different detection-signal reliability/identifiability changes action initiation and therefore optionality.