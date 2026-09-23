# P1S01-U20 Resource-Use Right Enforceability Counterexample — English Original 2

Date: 2026-09-24
Evidence grade: logical/synthetic counterexample; not empirical validation.

## Completed atomic unit
One counterexample: tested whether recovery optionality can differ solely because of practical enforceability of a resource-use right while resource quantity, arrival profile, and stated persistence of the right are identical.

## Observation
Even when identical nominal use rights persist, the existence of a right can diverge from effective recoverability if an external blocker can make exercise of that right impossible and no independent path can restore access before the deadline.

## Hypothesis
If required resources and use rights over them are guaranteed for the same interval, recovery optionality is identical.

## Hidden assumption
A nominal right is actually exercisable when needed, and any external blocking can be independently bypassed or remedied before the deadline.

## Competing hypothesis
Effective optionality depends not only on persistence of nominal rights but also on physical, technical, or institutional enforcement paths and their independence.

## Strongest counterexample
A and B both have `R=6@t2`, use rights lasting `t2..t6`, recovery requiring continuous R=6 use over `t2..t6`, and deadline `t6`. Neither right is revoked. A can directly operate R using its own credential and local controller. B has the same nominal right, but the sole control gateway for R is controlled by external C; at t=3 C blocks only B's command delivery. B's right remains recorded and unrevoked, but there is no independent bypass or enforcement path before the deadline. A completes recovery at t6; B cannot exercise R after t3 and fails. Thus identical persistence of nominal use rights does not imply identical effective optionality.

## Weakness of counterexample
The blocking event and sole gateway are synthetic. Real systems may have multiple control paths, emergency legal relief, local overrides, or substitute resources. Mere susceptibility to blocking also does not establish that blocking actually occurs.

## Testable prediction
Holding nominal rights, resources, and work requirements fixed, blocking the only exercise path while removing deadline-feasible independent bypasses can erase a recovery completion path relative to a non-blocked condition.

## Minimum-cost experiment
Fix `R=6@t2`, `right_until=t6`, and `deadline=6`. Compare A=`local_control=true` with B=`sole_gateway=C, block_at=t3, bypass=false` for completion feasibility.

## Verdict
- persistence of nominal use rights: **KEEP (limited descriptor)**
- `same nominal-right persistence => same effective optionality`: **KILL**
- enforceability and independent exercise paths: **KEEP (mechanism candidate)**
- `susceptibility to external blocking => actual failure`: **KILL** — requires an actual blocking event or risk model
- real-world blocking frequency, bypass paths, and enforcement latency: **HOLD / empirical-operational unresolved**

## Confirmed evidence/counterexample
Existence of a right, persistence of a right, and practical ability to exercise it are distinct variables. In deadline-bound recovery, dependence of the enforcement path on a single external control point can change independent recovery paths.

## Single task for next run
Test one counterexample where resources, rights, and enforceability are identical, and exercise paths appear independently redundant, but optionality differs solely because those paths do or do not share a common-cause failure dependency.