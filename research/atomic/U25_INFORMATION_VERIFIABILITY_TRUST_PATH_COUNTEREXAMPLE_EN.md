# U25 — Counterexample: identical information and identifiability can yield different recovery optionality when independent verification paths differ

## Atomic unit
One counterexample. Claim type: logical/synthetic + mechanism candidate. This is not empirical validation.

## Observation
U24 showed that post-rollback information integrity can change identifiability of the next recovery action. Yet preserving identical information does not imply that an actor can safely rely on it.

## Hypothesis
If execution state, rollback cost, preserved information content, integrity, and identifiability are identical, deadline-constrained recovery optionality is identical.

## Hidden assumption
The trust path used to determine whether preserved diagnostic information is reliable is assumed identical across systems, and the information source is assumed not to share a failure or attack domain with its verifier.

## Competing hypothesis
Even with identical information content and identifiability, different independent verification paths can change verification delay or the risk of adopting an incorrect action, thereby changing optionality.

## Strongest counterexample
A and B have the same execution state S0, rollback cost, candidates R2/R3, and deadline t=7. After rollback both preserve the same diagnostic record d; d indicates F2, and R2 is correct for F2. The bit string, recorded provenance, and cause identifiability of d are identical. Only the verification path differs. A has an independent sensor v outside d's failure domain, which cross-checks d at t=4; A immediately executes R2 and recovers at t=5. B's only verifier v' depends on the same component C that generated d. While C remains a failure candidate, policy does not authorize an irreversible recovery action based solely on self-verification; an independent remeasurement requires 3 time units, so R2 cannot be safely authorized before the deadline. d is in fact true, so information content and identifiability are identical; independent verifiability alone changes the recovery state safely reachable before the deadline.

## Weakness
If the safety policy is removed and d is always trusted, B also succeeds. Thus the counterexample does not show that independent verification is universally necessary. It shows that under possible error/manipulation and a verification requirement for irreversible action, trust-path independence is a separate variable. More verification is also not monotonically safer because verification delay can consume the deadline.

## Testable prediction
For two synthetic systems with identical transition systems, diagnostic records, and recovery candidates, changing only verifier failure-domain independence changes authorization time and the recovery set reachable before a common deadline under the same safety rule.

## Minimum-cost experiment
Build a small state-transition model with F2/F3, d, and R2/R3. In A, place the verifier in a failure domain independent of d's generator; in B, share the domain. Hold information content fixed and vary only verifier dependency. Compare authorization latency and deadline reachability.

## Verdict
- Same information integrity + identifiability ⇒ same optionality: **KILL**
- Information integrity + identifiability: **KEEP (limited descriptor)**
- Verification-path independence, failure-domain separation, and verification latency: **KEEP (mechanism candidate)**
- More independent verification paths ⇒ always safer: **KILL**
- Effect size in real systems: **HOLD (empirical)**

## Checkpoint
Next single task: construct one counterexample where information content, identifiability, and nominal independent verifiability are identical, but verifier error correlation/shared training source differs, producing different false consensus and recovery optionality.
