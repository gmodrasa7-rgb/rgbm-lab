# U27 — Counterexample: identical verifier error correlation can still yield different recovery optionality when independent fallback/veto paths differ

## Atomic unit
One counterexample. Claim type: logical/synthetic + mechanism candidate. This is not empirical validation.

## Observation
U26 showed that different verifier error correlation can change false-consensus risk despite equal verifier count, marginal accuracy, and nominal independence. But even with the joint error structure fixed, downstream action structure can differ.

## Hypothesis
If information, verifiers, joint error structure, and consensus rule are identical, recovery optionality is identical.

## Hidden assumption
The path from consensus to irreversible action, and any route able to block or independently remeasure a wrong consensus, are assumed equivalent across systems.

## Competing hypothesis
Even under the same false consensus, an independent pre-commit veto/fallback can block a wrong irreversible action while the system remains recoverable, changing optionality.

## Strongest counterexample
A and B have the same true state F3, observation e, verifiers v1/v2, verifier accuracy and joint error distribution, shared blind spot, 2-of-2 consensus rule, recovery actions R2/R3, resources, and deadline. In the focal event both systems produce the same false consensus v1=v2=F2.

Only A has a low-cost sensor q independent of verifier lineage that checks one safety condition z immediately before irreversible R2. When q observes z=false, it vetoes R2 and invokes fallback measurement. The fallback identifies F3 before the deadline and executes R3. B lacks this veto/fallback path, so the same false consensus commits directly to R2, which irreversibly removes the R3 path.

Thus even identical verifier error correlation and the identical realized false-consensus event do not imply identical post-failure reachable state-space when the independent barrier between decision and irreversible action differs.

## Weakness
Independent veto is not free. q can have its own error, common causes, and latency; excessive veto can delay valid recovery beyond the deadline. The result therefore does not imply that adding veto always improves safety.

## Testable prediction
In a synthetic model holding verifier joint-error process and false-consensus frequency fixed, varying only pre-commit veto/fallback sensitivity, specificity, and latency yields regions with different irreversible path loss and deadline recovery.

## Minimum-cost experiment
Build a small state machine with F2/F3, R2/R3, and two verifiers. Replay exactly the same verifier outputs and correlated errors to A and B. Add pre-commit veto+fallback only to A, sweep veto error and latency, and compare recovery success, false veto, and irreversible path loss. Do not promote synthetic results to empirical validation.

## Verdict
- Same verifier joint-error structure + same consensus ⇒ same optionality: **KILL**
- Verifier error correlation: **KEEP (limited descriptor)**
- Independent pre-commit veto/fallback, its independence and latency: **KEEP (mechanism candidate)**
- Veto/fallback always makes a system safer: **KILL**
- Real-system effect size: **HOLD (empirical)**

## Checkpoint
Next single task: construct one counterexample where verifier error structure and independent veto/fallback are identical, but actual enforceability of veto authority or asymmetric override power alone changes recovery optionality.