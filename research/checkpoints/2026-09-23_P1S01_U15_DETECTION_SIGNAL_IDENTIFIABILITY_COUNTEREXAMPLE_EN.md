# P1S01-U15 Detection-Signal Identifiability Counterexample — English Original 2

Date: 2026-09-23
Evidence grade: logical/synthetic counterexample; not empirical validation.

## Completed atomic unit
One counterexample: tested the claim that equal failure time and detection delay imply equal deep-time optionality while varying only identifiability of the detection signal.

## Observation
U14 showed that equal failure occurrence time does not imply equal recoverability when detection delays differ. But even when signals arrive at the same time, correct recovery may not start immediately if the signal does not identify which failure occurred.

## Hypothesis
If two systems have equal failure time, detection delay, migration time, and irreversible deadline, their optionality is equal.

## Hidden assumption
A detected signal sufficiently identifies the failure type and required recovery action, allowing the correct action to start immediately.

## Competing hypothesis
Effective recoverability depends not only on detection time but on identifiability along `signal → state/cause → recovery action`. An ambiguous signal can require additional diagnosis or induce a wrong action.

## Strongest counterexample
A and B share `t_fail=2`, detection delay 0, `T_migrate=3`, and irreversible deadline `t_deadline=6`. Both receive a signal at t=2.

- A: signal `s_A` uniquely identifies failure F. Correct migration starts immediately and completes at `2+3=5 <= 6`.
- B: signal `s_B` is identical under failures F and G. F requires migration while G requires staying. Distinguishing them requires 2 time units. When F is the actual state, correct migration completes at `2+2+3=7 > 6`.

Thus equal failure time and equal detection delay do not imply equal reachable option sets before the deadline.

## Weakness of the counterexample
The identifiability structure and diagnosis time are synthetic. Whether real signals are ambiguous, diagnosis duration, and costs of wrong actions require empirical measurement. A safe action common to all candidate states could also reduce the cost of ambiguity.

## Testable prediction
In a toy process with equal failure time, detection delay, migration time, and deadline, changing the signal-state mapping from one-to-one to many-to-one while requiring state identification for the correct action will remove a recovery option once diagnosis time exceeds `deadline - t_detect - T_migrate`.

## Minimum-cost experiment
Let A use a unique `signal→F` mapping and B use `signal→{F,G}`. Set actual state F, `t_detect=2`, `T_migrate=3`, `deadline=6`, and B diagnosis time=2. Compare A completion at 5 with B completion at 7.

## Judgment
- Failure time and detection delay as limited temporal descriptors: **KEEP**
- `equal failure time + equal detection delay ⇒ equal deep-time optionality`: **KILL**
- Preserve signal-to-state/action identifiability as a separate variable: **KEEP (mechanism candidate)**
- Real-world signal reliability, identifiability, and diagnosis-time distributions: **HOLD / empirical-operational unresolved**

## Confirmed evidence/counterexample
Even when failure is detected at the same time, inability of the signal to identify the required recovery action can add diagnosis delay and change the reachable option set before an irreversible deadline.

## Single task for next run
Test one counterexample where failure time, detection delay, and signal identifiability are equal, but optionality diverges solely because one system lacks independent authority to initiate the recovery action.