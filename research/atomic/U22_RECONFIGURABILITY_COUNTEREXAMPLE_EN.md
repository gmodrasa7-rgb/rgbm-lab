# U22 — Counterexample: reconfigurability separates optionality under the same static failure structure

## Atomic unit
One counterexample. Claim type: logical/synthetic + mechanism candidate. This is not empirical validation.

## Observation
Prior work showed that path count and normal-state function are insufficient; common-cause dependencies and minimum cut sets matter.

## Hypothesis
If common-cause dependencies and minimum cut sets are identical, deep-time recovery optionality is identical.

## Hidden assumption
The systems are implicitly assumed to have equal ability to recombine surviving components after failure.

## Competing hypothesis
Even with the same static failure structure, effective optionality can differ when post-failure reachable reconfiguration states and reconfiguration latency differ.

## Strongest counterexample
A and B have two normal execution paths G1/G2, the same shared mandatory component C, the same pre-failure minimum cut set {C}, and identical resources, authority, and deadline. C fails at t=2 and cannot itself be restored before the deadline. A can reconfigure surviving X,Y into a C-bypassing path G3=X→Y by t=3 and complete recovery by t=5. B has the same X,Y but fixed interfaces/policy prevent constructing G3, so it cannot restore an execution path before deadline t=6. Static common-cause structure and the pre-failure cut set are identical, but the post-failure reachable path sets differ.

## Weakness
Whether G3 is a pre-authorized rewrite or a newly invented path changes the capability required. Reconfigurability can also add attack surface and misconfiguration risk, so greater reconfigurability is not monotonically safer.

## Testable prediction
For two synthetic systems with identical pre-failure dependency graphs and cut sets, changing only the allowed post-failure graph-rewrite rules can change deadline-constrained recovery success.

## Minimum-cost experiment
Apply the same failure to two small directed graphs and allow a constrained graph-rewrite rule only in A. Compare deadline-constrained reachability of the recovery state.

## Verdict
- Same common-cause structure + same pre-failure minimum cut set ⇒ same optionality: **KILL**
- Static dependency/cut-set description: **KEEP (limited descriptor)**
- Post-failure reachable reconfiguration state-space + reconfiguration latency: **KEEP (mechanism candidate)**
- More reconfigurability ⇒ always safer: **KILL**
- Effect size in real systems: **HOLD (empirical)**

## Checkpoint
Next single task: construct one counterexample where reconfigurability and reconfiguration time are identical, but reversibility/rollback after a failed reconfiguration differs and therefore separates optionality.
