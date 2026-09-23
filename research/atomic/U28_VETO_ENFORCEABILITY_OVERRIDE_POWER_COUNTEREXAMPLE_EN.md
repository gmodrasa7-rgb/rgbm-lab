# U28 — Counterexample: nominally identical veto/fallback can yield different recovery optionality when enforceability and asymmetric override power differ

## Atomic unit
One counterexample. Claim type: logical/synthetic + mechanism candidate. This is not empirical validation.

## Observation
U27 showed that an independent pre-commit veto/fallback can change optionality even under identical verifier error structure and the same false consensus. But having a veto/fallback on paper is not equivalent to being able to stop an irreversible commit in practice.

## Hypothesis
If information, verifier error structure, false consensus, veto/fallback rule, and nominal veto authority are identical, recovery optionality is identical.

## Hidden assumption
Once a veto signal is issued, it actually stops the irreversible action and cannot be unilaterally nullified by another actor within the relevant deadline.

## Competing hypothesis
Even with nominally identical veto/fallback, differences in actual veto enforceability or another actor's override power can change the post-failure reachable state-space.

## Strongest counterexample
A and B have the same true state F3, observation e, verifiers v1/v2 and joint error process, the same false consensus v1=v2=F2, independent sensor q, safety condition z, q accuracy and latency, veto rule, fallback measurement, R2/R3, resources, and deadline. In both systems q observes z=false and issues the same R2 veto at the same time.

In A, the veto directly controls a hard pre-commit interlock that blocks the R2 commit path until fallback completes. No external actor can unilaterally release it within that window. Fallback identifies F3 and executes R3 before the deadline.

In B, the same veto signal and fallback begin, but actor P exclusively controls a separate override channel and can immediately release the interlock without consent from q or fallback. In the focal event P overrides immediately after the veto; R2 commits and irreversibly removes the R3 path.

Thus identical veto rules, sensors, fallback, realized veto event, and nominal authority do not imply identical optionality. `Authority exists` and `authority remains enforceable against opposing power during the relevant deadline` are distinct variables.

## Weakness
Override is not intrinsically harmful. Limited override may be necessary when a veto sensor fails or maliciously induces shutdown. Conversely, absolute veto can create deadlock or denial-of-service. The counterexample therefore does not support the claim that non-overridable veto is always superior.

## Testable prediction
In a synthetic state machine replaying identical verifier, veto, and fallback error processes, varying only the number of override-capable actors, override conditions, and minimum veto hold time yields regions with different wrongful irreversible commits and deadline recovery.

## Minimum-cost experiment
Add one veto interlock and one override transition to the U27 state machine. Replay identical q outputs and fallback results to A/B. In A, override is impossible until fallback completes; in B, P can override immediately. Compare reachable states and irreversible path loss in the same event. In a separate test, inject false vetoes to test the failure mode of absolute veto. Do not promote synthetic results to empirical validation.

## Verdict
- Same veto/fallback rule + same nominal veto authority ⇒ same optionality: **KILL**
- Nominal veto authority: **KEEP (limited descriptor)**
- Actual veto enforceability, override conditions, concentration of override power, and minimum hold time: **KEEP (mechanism candidate)**
- Non-overridable veto is always safer: **KILL**
- Real-system effect size of asymmetric override power: **HOLD (empirical)**

## Checkpoint
Next single task: construct one counterexample where veto enforceability and override rules are identical, but only post-override detectability, attribution, or recoverability differs and changes optionality under repeated interaction.