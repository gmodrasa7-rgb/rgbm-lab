# U38 — Counterexample: Identical anti-retaliation rules can differ in enforceability solely because of who controls evidentiary logs

## Atomic unit
One counterexample. Claim type: logical/synthetic + mechanism candidate. Not real-world validation.

## Observation
U37 showed that retaliation risk after a challenge can deter a weakest node from exercising an error-correction right. But even when an anti-retaliation rule formally exists, enforcement can fail if the retaliation-capable actor controls the records required to detect and prove retaliation.

## Hypothesis
If rights, procedure, verification, cost, information access, retaliation risk, future dependency, and the anti-retaliation rule are identical, the weakest node's effective protection against retaliation is also identical.

## Hidden assumption
The hypothesis assumes that logs required to adjudicate retaliation are independently preserved and cannot be deleted, modified, or selectively submitted after the event by the retaliation-capable actor.

## Competing hypothesis
Even with an identical anti-retaliation rule, effective enforceability can collapse when the retaliation-capable actor exclusively controls creation, preservation, and submission of required logs and can therefore remove observability of the violation itself.

## Strongest counterexample
Hold constant across A and B: W's challenge right, verifier V, costs/resources/burden of proof/information access, P's technical ability to revoke future access K after a challenge, W's dependence on K, anti-retaliation rule AR, and restoration of K plus sanction when a violation is proven. Fix AR adjudication to require all three fields: `challenge_time`, `K_revoke_time`, and `actor_id`.

In A, all three fields are written at event time to an independent append-only store L that P cannot modify, and V reads L directly. If P revokes K immediately after the challenge, the fields remain available, the AR violation is proven, and K is restored.

In B, hold everything else fixed but give P exclusive control over original storage, preservation, and submission of the three logs. P performs the same retaliatory revocation and then deletes `K_revoke_time` or `actor_id`. V uses the same adjudication rule, but the required evidence is missing; the violation cannot be proven and K is not restored.

Therefore, `same anti-retaliation rule + same violation + same adjudicator/remedy` does not guarantee the same effective protection. Rule effectiveness can depend on independent generation, preservation, and accessibility of required provenance.

## Weakness of the counterexample
The construction depends on those logs being necessary for AR adjudication and on the absence of alternative independent evidence. In reality, testimony, external systems, or statistical anomalies may provide substitutes. Conversely, independent append-only logs do not solve false input, omitted events, key compromise, or concentration of surveillance power. Thus `independent log = safety` does not follow.

## Testable prediction
In an otherwise fixed deterministic model, if P can remove required log fields after the event, violation detection under the same AR rule will be lower than under independent preservation. If only preservation control is separated from P in B, the same event should become provable again.

## Minimum-cost experiment
Compare two conditions only. Common: same challenge, same retaliatory revocation, same AR, same V, same remedy. A=`log_control=independent_append_only`; B=`log_control=P_mutable`. In B, let P delete one required field and record whether V can adjudicate. Then change only log-preservation control to independent and test whether adjudication is restored.

## Judgment
- `Same anti-retaliation rule/adjudicator/remedy ⇒ same effective enforceability`: **KILL**
- Anti-retaliation rule itself: **KEEP (limited descriptor)**
- `control of required provenance generation/preservation/access × separation from actor`: **KEEP (mechanism candidate)**
- `Independent append-only logs solve retaliation`: **KILL** — input truthfulness, omission, surveillance concentration, and key/operator capture remain.
- Real-world effect size/frequency of log-control asymmetry on retaliation deterrence: **HOLD (empirical)**

## Checkpoint
Next single task: hold rights, procedure, retaliation risk, anti-retaliation rule, and independent log preservation fixed; vary only who controls the definition/classification of loggable events, and construct one counterexample where retaliation can be relabeled as a `normal operational action`, changing effective enforceability.
