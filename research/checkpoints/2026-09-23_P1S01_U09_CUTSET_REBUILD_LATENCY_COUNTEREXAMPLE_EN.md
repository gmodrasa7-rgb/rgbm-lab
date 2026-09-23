# P1S01-U09 Cut-Set Size Counterexample via Rebuild Latency — English Original 2

Date: 2026-09-23
Evidence class: logical/synthetic counterexample; not empirical validation.

## Completed atomic unit
One counterexample: tested the claim that equal minimum cut-set size k is sufficient to treat independent recoverability and deep-time optionality as equivalent.

## Observation
U08 showed that recovery-path count N can hide common-cause dependence. Even after adding minimum cut-set size k, rebuild time and cost after disruption are not encoded by k.

## Hypothesis
Systems with the same minimum cut-set size k can be treated as equivalent in recovery optionality.

## Hidden assumption
Rebuild time and cost are negligible, or sufficiently equal across systems, relative to the available recovery window.

## Competing hypothesis
Even with equal k, effective optionality can differ when rebuild latency or cost exceeds the window before an irreversible state transition.

## Strongest counterexample
Let systems A and B both have minimum cut-set size k=1. Removing one critical component interrupts current service.

- A can rebuild an alternative component from an independent stored state within 1 hour.
- B requires 100 days to rebuild equivalent functionality, while the external environment irreversibly settles after 10 days, making later recovery ineffective.

Both systems have k=1, but A recovers within the window and B does not. Therefore k alone is not sufficient to represent deep-time optionality.

## Weakness of the counterexample
The 1-hour, 100-day, and 10-day values are synthetic and make no empirical distribution claim. Real optionality may additionally depend on recovery probability, resource access, and state fidelity. The counterexample establishes only the informational insufficiency of k.

## Testable prediction
For two structures with equal k, varying `T_rebuild` relative to `T_deadline` can separate effective recoverability: `T_rebuild < T_deadline` can preserve the option while `T_rebuild > T_deadline` can eliminate it.

## Minimum-cost experiment
Construct two identical k=1 topologies. Hold topology fixed, set rebuild latency to A=1 and B=100, and impose deadline=10. If recovery before deadline differs, the sufficiency claim for k fails.

## Disposition
- preserve k as a dependency-vulnerability descriptor: **KEEP (limited descriptor)**
- claim that k is sufficient for recoverability/deep-time optionality: **KILL**
- preserve rebuild latency/cost and irreversible recovery window separately: **KEEP (mechanism candidate)**
- real-world distributions of rebuild time/cost/deadlines: **HOLD / empirical unresolved**

## Confirmed evidence/counterexample
Equal k=1 does not imply equal effective recovery when one rebuild finishes before an irreversible deadline and another finishes after it. Topological vulnerability alone does not identify time-axis optionality.

## Next single task
Test whether adding rebuild time `T_rebuild` is itself sufficient, using one counterexample where `T_rebuild` is equal but recovery success probability or state loss makes optionality differ.
