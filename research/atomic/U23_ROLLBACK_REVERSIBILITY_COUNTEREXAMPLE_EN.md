# U23 — Counterexample: rollback reversibility separates optionality under identical reconfiguration capability and time

## Atomic unit
One counterexample. Claim type: logical/synthetic + mechanism candidate. This is not empirical validation.

## Observation
U22 showed that recovery optionality can differ under the same static failure structure when post-failure reachable reconfiguration spaces differ.

## Hypothesis
If reconfiguration capability and reconfiguration time are identical, deep-time recovery optionality is identical.

## Hidden assumption
It implicitly assumes that after a failed reconfiguration attempt both systems can return equally to the prior safe state or to another state from which alternatives remain executable.

## Competing hypothesis
Even with the same candidate reconfigurations and per-attempt time, reversibility/rollback after a failed attempt can change the remaining recovery choices and deadline-constrained success.

## Strongest counterexample
A and B have the same initial state S0, the same two candidate reconfigurations R1/R2, attempt time 1 for each, identical resources, authority, information, and deadline t=6. The existing path fails at t=2. Because information is incomplete, both first choose R1, which fails at t=3 in the actual environment. In A, the failed R1 transition is atomic/reversible: A rolls back to S0 by t=4, executes R2, and recovers at t=5. In B, the same R1 attempt fails at the same time but irreversibly modifies shared state and destroys a prerequisite of R2. B therefore cannot execute R2 before the deadline. The pre-attempt candidate set and nominal attempt times are identical, while post-failure reachable state-spaces differ.

## Weakness
If B's irreversible transition is defined as a difference in 'reconfiguration capability', the controlled comparison collapses. Reconfiguration capability must therefore be restricted to the pre-attempt candidate set and nominal execution time, while failed-transition semantics are modeled separately. Rollback also consumes time/resources and can itself fail, so more reversibility is not monotonically safer.

## Testable prediction
For two synthetic systems with identical initial graphs, permitted reconfiguration operations, and attempt times, changing only failed-transition transaction semantics from atomic rollback to destructive partial commit can change deadline-constrained recovery reachability.

## Minimum-cost experiment
Construct two small state-transition systems allowing R1/R2 from S0. After R1 failure, return A to S0 but move B to Sx where R2 is unavailable. Compare reachability of the recovery state under the same deadline.

## Verdict
- Same candidate reconfigurations + same reconfiguration time ⇒ same optionality: **KILL**
- Pre-attempt reconfigurability/time: **KEEP (limited descriptor)**
- Failed-transition reversibility + rollback cost + post-failure reachable state-space: **KEEP (mechanism candidate)**
- More rollback capability ⇒ always safer: **KILL**
- Effect size in real systems: **HOLD (empirical)**

## Checkpoint
Next single task: construct one counterexample where candidate reconfigurations, attempt times, rollback capability, and rollback cost are identical, but preservation/contamination of information after rollback differs and therefore changes identification of the next recovery action and optionality.