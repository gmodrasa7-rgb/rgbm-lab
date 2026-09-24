# U31 — Counterexample: even with identical correction reversibility, independent appeal, and minimum recovery resources, appeal latency crossing an irreversible deadline can change weakest-node optionality

## Atomic unit
One counterexample. Claim type: logical/synthetic + mechanism candidate. Not empirical validation.

## Observation
U30 showed that correction reversibility, an independent appeal path, and preserved minimum recovery resources can change future optionality for a falsely attributed weakest node. But existence of a recovery path does not guarantee that recovery finishes before an irreversible event.

## Hypothesis
If correction reversibility, independent appeal, and minimum post-sanction recovery resources are identical, weakest-node optionality is identical.

## Hidden assumption
Appeal and recovery are sufficiently fast, or no external irreversible deadline permanently removes future recovery paths while the appeal is pending.

## Competing hypothesis
Even when reversibility, independent appeal, and minimum recovery resources are identical, future reachable state-space can differ depending on whether appeal-to-restoration latency falls before or after an irreversible deadline.

## Strongest counterexample
A and B have the same innocent weakest node W, false attribution, reversible suspension, sanction-executor-independent appeal body, evidence, credentials, minimum survival resources, restoration authority, and external deadline T=3. The state-machine rule fixes that at T=3, if W has not been restored, independent recovery slot L is permanently reassigned to another actor and an equivalent independent slot cannot later be recreated.

Only appeal-processing latency differs. In A, submission-to-restoration takes 2 units, so W is restored at T=2 and reclaims L before T=3; R3 remains reachable. In B, the same procedure takes 4 units because of queue delay. The appeal is eventually correctly granted and authority is restored at T=4, but L was irreversibly reassigned at T=3, making R3 unreachable.

Therefore existence, independence, reversibility, and minimum-resource preservation of a recovery path do not determine weakest-node optionality. Temporal slack between restoration completion and an irreversible deadline is an additional state variable.

## Counterexample weakness
Delay is not always dangerous. Without an irreversible deadline, or when an equivalent recovery path can still be created afterward, the same delay need not remove optionality. Unconditional acceleration can also reduce verification quality or enable abuse of emergency procedures. The candidate mechanism is therefore not maximum speed, but an irreversibility-sensitive verification/recovery time budget plus temporary preservation before deadlines.

## Testable prediction
In an otherwise identical state machine, varying only appeal-to-restoration latency should preserve R3 while latency remains within deadline slack and produce a discontinuous loss of R3 reachability once latency crosses the irreversible deadline. Temporarily freezing reassignment of L while appeal is pending should remove this difference.

## Minimum-cost experiment
Add deadline T=3 and recovery slot L to the U30 state machine. Hold all A/B conditions fixed and set appeal-processing times to 2 and 4 respectively. At T=3 permanently reassign any unrecovered L, then compare next-round R3 reachability. In a second condition, freeze T=3 reassignment until appeal completion and test whether the latency effect disappears.

## Judgment
- Same reversibility + independent appeal + minimum recovery resources => same weakest-node optionality: **KILL**
- Reversibility, independent appeal, minimum recovery resources: **KEEP (limited descriptor)**
- Appeal-to-restoration latency, irreversible deadline, deadline slack: **KEEP (mechanism candidate)**
- Faster appeal/recovery is always safer: **KILL**
- Real-world effect size: **HOLD (empirical)**

## Checkpoint
Next single task: with recovery latency, irreversible deadline, and temporal slack held equal, construct one strongest counterexample in which a temporary status-quo stay during appeal protects the weakest node but causes irreversible harm to a third party, testing the candidate rule `automatic pre-deadline stay always improves optionality`.