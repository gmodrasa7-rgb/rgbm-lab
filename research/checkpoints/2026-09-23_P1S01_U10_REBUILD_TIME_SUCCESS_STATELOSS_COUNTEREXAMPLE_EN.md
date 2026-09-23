# P1S01-U10 Equal Rebuild Time Can Hide State-Loss Counterexample — English Original 2

Date: 2026-09-23
Evidence grade: logical/synthetic counterexample; not empirical validation.

## Completed atomic unit
One counterexample: tested the claim that systems with equal `T_rebuild` can be treated as sufficiently equivalent in recovery optionality.

## Observation
U09 showed that equal topology and minimum cut-set size `k` can still yield different optionality when rebuild time differs relative to an irreversible deadline. Equal rebuild completion time, however, does not imply equal reliability or state preservation.

## Hypothesis
Two systems with the same dependency structure and the same `T_rebuild` can be treated as equivalent in recovery optionality.

## Hidden assumption
Equal `T_rebuild` implicitly assumes sufficiently equal (1) recovery success and (2) preservation of decision-relevant state after recovery.

## Competing hypothesis
With equal `T_rebuild`, different recovery success or state loss can still produce different available option sets and correction capacity.

## Strongest counterexample
Let A and B have the same topology, `k`, `T_rebuild=5 days`, and `T_deadline=10 days`.

- A restarts after five days with critical prior state `S` preserved.
- B also restarts after five days, but critical state `S` is lost, making reversal, audit, or restoration of a prior branch impossible.

Both systems restart at the same time before the deadline, but only A retains a path to choose again from the prior state. Therefore `T_rebuild` is not a sufficient statistic for deep-time optionality.

The same structure could be constructed using differing recovery-success probabilities, but this atomic unit avoids invented probability values and uses state preservation only.

## Counterexample weakness
`S` is synthetic. Which real-world state is indispensable for preserving options requires separate empirical/operational definition. Open-world alternatives may sometimes reconstruct functional options even when the original state is not fully restored.

## Testable prediction
For two synthetic systems with equal `k`, `T_rebuild`, and `T_deadline`, deleting a state token required for rollback/branching in only one system will leave restart timing unchanged while changing rollback feasibility or the post-recovery option set.

## Minimum-cost experiment
Construct two identical snapshot-based toy state machines. Restart both after five steps, but delete from B the state token required to restore a prior branch. Request the same rollback. If A succeeds and B fails, the `T_rebuild` sufficiency claim fails.

## Disposition
- Preserve `T_rebuild` as a temporal recovery descriptor: **KEEP (limited descriptor)**
- Claim that equal `T_rebuild` implies sufficiently equal recovery/deep-time optionality: **KILL**
- Preserve critical-state retention / rollback feasibility separately: **KEEP (mechanism candidate)**
- Which real-world state is indispensable or substitutable: **HOLD / empirical-operational unresolved**

## Confirmed evidence/counterexample
Even with equal `T_rebuild=5 days < T_deadline=10 days`, A preserving critical state `S` and B losing it have different rollback feasibility. Fast restart and restoration of options are not the same concept.

## Next single task
Test whether even binary critical-state preservation is insufficient: construct one counterexample where equal preserved-state quantity yields different optionality because the preserved states differ in substitutability or semantic importance.
