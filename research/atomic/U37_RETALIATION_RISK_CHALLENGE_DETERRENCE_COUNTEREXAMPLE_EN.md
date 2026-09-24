# U37 — Counterexample: Even an identical effective verification path can be rationally abandoned by the weakest node solely because of retaliation or loss of future access

## Atomic unit
One counterexample. Claim type: logical/synthetic + mechanism candidate. This is not real-world validation.

## Observation
U36 showed that the interaction between burden of proof and access to required information can change whether a formal challenge is effective. Yet even when the required information is actually obtainable, a right may be deterred before use if exercising it signals the challenger and causes loss of later resource, service, or cooperation access.

## Hypothesis
If rights, procedure, verifier, verification cost, available resources, burden of proof, and access to required information are identical, the weakest node has the same effective error-correction capability.

## Hidden assumption
The hypothesis assumes that post-challenge state transitions do not affect the present value of challenging, and that requesting verification does not become a signal that enables retaliation by the counterparty.

## Competing hypothesis
Even with a complete path for correcting the present error, the weakest node may rationally decline to challenge when exercising that path permits the counterparty to remove monopolized future access and the downstream loss exceeds the correction benefit.

## Strongest counterexample
Hold constant across A and B: W's challenge right, independent verifier V, verification cost `F=1`, sufficient resources, burden of proof, compelled access to required evidence `e`, and V's accuracy, latency, and correction effect. In both conditions, challenging reveals W's identity to P. Let the incremental benefit from correcting the current error be `G=2`. These numbers are synthetic sign-separation values, not empirical estimates.

In A, P cannot revoke W's separate future access K after a challenge, either because P lacks that authority or because an independently enforced anti-retaliation constraint blocks revocation. The incremental value of challenging is `G-F=+1`, so W challenges.

In B, keep every other condition fixed but allow P, after observing the challenge, to unilaterally revoke W's separate future access K. Let that loss be `L=3`. The incremental value becomes `G-F-L=-2`, so W is better off tolerating the current erroneous decision. The verifier remains independent, the evidence obtainable, and the fee affordable, yet the correction path is strategically unused.

Therefore, `same right + same independent verification + same cost/resources + same burden/information access` does not guarantee the same effective error-correction capability. Post-exercise dependency and retaliation power must also be represented.

## Weakness of the counterexample
The construction depends on K being sufficiently valuable to W and P actually being able to revoke it. Deterrence weakens if W has an independent substitute, challenge identity is concealed, or retaliation can be independently detected, reversed, and compensated. Real retaliation may also be probabilistic and its value uncertain, so the deterministic values here do not estimate empirical effect size.

## Testable prediction
In an otherwise fixed deterministic model, a rational W declines to challenge whenever `G-F>0` but `G-F-L<0`. If B removes only P's power to revoke K, or supplies an independent substitute that reduces `L` to zero, challenge behavior should reverse.

## Minimum-cost experiment
Compare two conditions. Common: `G=2,F=1`, same V, burden, compelled disclosure, correction effect, and identity disclosure. A=`retaliatory_revoke(K)=false`; B=`retaliatory_revoke(K)=true, L=3`. Record whether W challenges. Then remove only the revocation power in B and test for choice reversal.

## Verdict
- `same rights + independent verification + cost/resources + burden + required-information access ⇒ same effective error correction`: **KILL**
- Existing elements: **KEEP (limited descriptors)**
- `post-challenge retaliation capability × future dependency × independent substitute/recovery path`: **KEEP (mechanism candidate)**
- `anonymize every challenge and safety follows`: **KILL** — anonymity can damage accountability, evidence linkage, and abuse control, and some disputes are intrinsically re-identifiable.
- Real-world magnitude and frequency of retaliation deterrence: **HOLD (empirical)**

## Checkpoint
Next single task: hold rights, procedure, verification, cost, information access, retaliation risk, and future dependency fixed; vary only who controls the logs required to detect and prove retaliation, and construct one counterexample where formally identical anti-retaliation rules differ in practical enforceability.
