# P1S01-U21 Common-Cause Path-Independence Counterexample — English Original 2

Date: 2026-09-24
Evidence grade: logical/synthetic counterexample; not real-world empirical validation.

## Completed atomic unit
One counterexample: tested whether recovery optionality before a deadline can differ solely because apparently multiple enforcement paths share a common-cause failure dependency, while resources, rights, enforceability, and apparent path count are held equal.

## Observation
Different gateways, addresses, or controllers do not by themselves establish failure independence. If multiple paths share one mandatory lower-level dependency, that dependency can form a minimal cut set.

## Hypothesis
If at least two enforcement paths are simultaneously available and each can independently perform the recovery task, systems with the same path count have the same effective optionality.

## Hidden assumption
Paths observed as distinct are also independent with respect to deadline-relevant failure causes and contain no hidden common mandatory dependency.

## Competing hypothesis
Effective optionality depends less on path count or surface separation than on failure domains and minimal-cut-set structure. Multiple paths sharing one common cause can collapse as if they were one recovery path.

## Strongest counterexample
A and B have identical resource R, usage rights, enforceability, recovery time 2, deadline `t6`, and two paths `G1`,`G2`, each individually capable of exercising R. Under normal conditions either path works in both systems.

In A, mandatory power/authentication/control dependencies of `G1` and `G2` are separated. In B, `G1` and `G2` appear separate but both require component `C`. At `t3`, C fails and cannot be repaired or bypassed before the deadline. C is not a common mandatory point in A, so at least one path remains; in B both paths disappear together. Therefore equal path count and normal-state enforceability do not imply equal effective optionality.

## Weakness of the counterexample
Failure of C and inability to repair it before the deadline are synthetic conditions. Real systems require separate measurement of actual common causes, failure rates, correlations, and bypasses. The mere existence of a shared dependency does not establish that a failure occurred.

## Testable prediction
Holding path count and normal per-path function fixed, failing a single mandatory component shared by both paths can produce a smaller simultaneous-unavailability cut set than in a structure where the paths do not share that component.

## Minimum-cost experiment
Build two small dependency graphs. A=`G1->C1`, `G2->C2`; B=`G1->C`, `G2->C`. Hold normal success conditions and deadline equal, then remove C/C1. Compare the number of complete R-access paths remaining before the deadline.

## Judgment
- Multiple enforcement-path count: **KEEP (limited descriptor)**
- `equal path count + normal enforceability => equal effective optionality`: **KILL**
- Failure domains, common mandatory dependencies, minimal cut sets: **KEEP (mechanism candidate)**
- `common dependency exists => actual simultaneous failure`: **KILL** — requires an observed failure event or risk model
- Real common-cause failure rates, correlation structure, bypass time: **HOLD / empirical-operational unresolved**

## Confirmed evidence/counterexample
Surface path diversity is not the same as failure independence. Evaluating independent recovery paths requires tracking common mandatory dependencies and minimal cut sets in addition to path count.

## Single task for next run
Test one counterexample where common-cause dependencies and minimal cut sets are held equal, but recovery-path reconfigurability alone changes optionality before the deadline.