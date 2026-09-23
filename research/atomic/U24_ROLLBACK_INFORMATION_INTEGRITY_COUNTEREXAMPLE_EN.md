# U24 — Counterexample: post-rollback information integrity separates optionality under identical rollback capability and cost

## Atomic unit
One counterexample. Claim type: logical/synthetic + mechanism candidate. This is not empirical validation.

## Observation
U23 showed that reversibility of a failed reconfiguration can change preservation of post-failure choices. Restoring physical/operational state, however, is not equivalent to restoring the information state needed to choose the next action.

## Hypothesis
If candidate reconfigurations, attempt times, rollback capability, and rollback cost are identical, deep-time recovery optionality is identical.

## Hidden assumption
Rollback is assumed to preserve not only execution state but also diagnostic logs, sensor provenance, and failure-cause markers needed to identify the next recovery action.

## Competing hypothesis
Even with identical physical state and rollback cost, different preservation/contamination of information after rollback can change identification of the next recovery action and therefore deadline-constrained optionality.

## Strongest counterexample
A and B have the same initial state S0, candidate reconfigurations R1/R2/R3, attempt time 1, resources, authority, and deadline t=6. A fault occurs at t=2; both try R1, which fails at t=3. Both fully restore S0 with identical rollback cost 1 by t=4, leaving R2 and R3 executable. Only the information state differs. A preserves an independent diagnostic marker d in an append-only log outside rollback scope. d identifies the actual hidden fault as F2, for which R2 succeeds and R3 fails. In B, rollback overwrites d with the previous normal-state value, so post-rollback observations cannot distinguish F2 from F3. Additional diagnosis requires 2 time units. A chooses R2 at t=4 and recovers at t=5. B cannot identify the correct action until t=6 and therefore cannot complete recovery before the deadline. Execution state, candidate set, rollback capability, and rollback cost are identical; post-rollback epistemic state differs.

## Weakness
If information preservation is defined as part of rollback capability, the controlled comparison collapses. Rollback capability must therefore be restricted to restoration of execution state while epistemic rollback semantics are modeled separately. Preserved logs can themselves be contaminated or manipulated, so more retained information is not monotonically safer.

## Testable prediction
For two synthetic systems with identical transition systems, rollback times, and recovery candidates, changing only whether a pre-rollback diagnostic marker survives rollback can change additional diagnosis time and deadline-constrained recovery reachability.

## Minimum-cost experiment
Construct a small POMDP/state-transition system with hidden faults F2/F3 and distinct correct actions R2/R3. Preserve diagnostic marker d outside rollback in A and delete it in B. Hold physical state, action set, and rollback cost fixed; compare reachability of the correct recovery state before the same deadline.

## Verdict
- Same candidates + time + rollback capability/cost ⇒ same optionality: **KILL**
- Execution-state rollback capability/cost: **KEEP (limited descriptor)**
- Post-rollback information integrity, provenance, and cause identifiability: **KEEP (mechanism candidate)**
- More retained information ⇒ always safer: **KILL**
- Effect size in real systems: **HOLD (empirical)**

## Checkpoint
Next single task: construct one counterexample where execution state, rollback cost, information integrity, and identifiability are identical, but independent verifiability/trust paths for preserved information differ, causing different adoption of an incorrect recovery action and different optionality.