# U39 — Counterexample: even with independent logs, classification authority can relabel retaliation as normal operation

## Atomic unit
One counterexample. Claim type: logical/synthetic + mechanism candidate. Not empirical validation.

## Observation
U38 showed that independent generation and preservation of evidence can matter for enforceability of anti-retaliation rules. But even complete immutable logs may be insufficient if an interested actor controls the mapping from observed events to the category `retaliation`.

## Hypothesis
If rights, procedure, retaliation risk, anti-retaliation rule, independent append-only logs, adjudicator, and remedy are identical, effective protection against retaliation is identical.

## Hidden assumption
The classification rule that maps factual logs into normative event types (`retaliation`/`normal_operation`) and authority to apply it are independent, and the potentially retaliating actor cannot selectively alter classification boundaries.

## Competing hypothesis
Even with complete factual provenance, concentrated classification authority can relabel the same act into an allowed category and bypass the trigger of the anti-retaliation rule.

## Strongest counterexample
Hold constant in A and B: W's challenge, P's withdrawal of K, independent append-only raw logs of time/actor/target/reason-code, anti-retaliation rule AR, adjudicator V, and restoration/sanction after a proven violation. The physical event is identical: immediately after W challenges, P withdraws W's K.

AR triggers when an adverse withdrawal of K after a challenge is classified as `retaliation`.

In A, classifier C is precommitted and applied independently of P by V. The raw event satisfies the criteria, so it is classified as `retaliation` and AR triggers.

In B, raw logs and AR text remain identical, but P alone has authority to determine the operative meaning of reason codes. P labels the same withdrawal `capacity_rebalancing` and determines that this code falls under a `normal_operation` exception. No raw log is deleted or altered, yet V cannot trigger AR under the supplied classification mapping.

Therefore `independent complete logs + identical AR` does not guarantee identical effective enforceability. Independence of factual provenance and control over the semantic/classification layer are distinct variables.

## Weakness of the counterexample
It depends on AR passing through a classification layer rather than directly resolving intent or causation. Real institutions may use multiple criteria, circumstantial evidence, presumptions, or independent reclassification. Conversely, permanently freezing a classifier can misclassify novel legitimate operational reasons, so `fixed classification = safety` does not follow.

## Testable prediction
In an otherwise fixed deterministic model, if P alone can finalize the semantic mapping of exception reason codes, identical raw events can produce different AR activation. If only classification authority in B is made independent, reevaluation of the same logs should converge to A's result.

## Minimum-cost experiment
Feed the same event tuple `E=(challenge_before=true, adverse_K_revoke=true, actor=P, target=W)` into two conditions. A=`classifier_control=independent_precommitted`; B=`classifier_control=P_exception_mapping`. Hold raw logs and AR fixed and compare final `retaliation` classification and remedy activation. Then independently control only B's classifier and test whether the result is restored.

## Judgment
- `same AR + independent/complete logs => same effective enforceability`: **KILL**
- independent provenance: **KEEP (potentially necessary but insufficient descriptor)**
- `event definition / exception boundary / classification control × provenance`: **KEEP (mechanism candidate)**
- `permanently freeze classification rules and the problem is solved`: **KILL** — vulnerable to open-world novelty and distribution shift.
- real-world effect size/frequency of classification-control concentration on retaliation-rule evasion: **HOLD (empirical)**

## Checkpoint
Next single task: hold rights, procedure, AR, independent raw logs, and independent classification authority fixed, then vary only meta-governance authority to amend the classification rule; construct one counterexample where a powerful actor can legally expand future exception boundaries and thereby change effective anti-retaliation protection.
