# U40 — Counterexample: independent classification can still fail when meta-governance expands exception boundaries

## Atomic unit
One counterexample. Claim type: logical/synthetic + mechanism candidate. This is not empirical validation.

## Observation
U39 showed that even with immutable raw logs and the same anti-retaliation rule, control over event classification can relabel retaliation as normal operation. But even when current classification authority is independent, the same failure can recur one level higher if future authority to modify classification rules or exception sets is not independent of the protected relationship.

## Hypothesis
If rights, procedures, AR, independent raw logs, and an independent classifier are identical, effective protection against retaliation is identical.

## Hidden assumption
The authority that changes future rules is also independent, and a potentially retaliating actor cannot use a formally valid rule-change process to exempt its own conduct prospectively or retrospectively.

## Competing hypothesis
Independent first-order classification is insufficient when meta-rule or exception-boundary control is concentrated in the potentially retaliating actor; the actor can legalize the same future conduct without altering either the physical event or its provenance.

## Strongest counterexample
Hold constant across A and B: W's challenge right, P's ability to revoke K, independent append-only raw logs, independent classifier V, current classifier C0, AR, and restoration/sanction upon a valid retaliation finding. Under C0, an adverse K revocation by P following W's challenge is classified as `retaliation`.

Only authority to transform C0 into C1 differs.

In A, changing exception boundaries requires approvals independent of P plus an objection path and delay accessible to W. P cannot unilaterally add a `capacity_rebalancing` exception. Event E therefore remains retaliation and AR triggers.

In B, P formally holds unilateral rule-amendment authority. Without altering the raw log or V's independence, P adds `capacity_rebalancing` to C1 as a `normal_operation` exception and then performs the same K revocation. V independently and correctly applies C1, but AR no longer triggers.

Thus `independent logs + independent classifier` does not imply independent governance over rule creation and amendment. Execution-layer independence and rule-change-layer independence are distinct control dimensions.

## Weakness of the counterexample
B depends on P having materially unilateral amendment power. Real institutions may distribute legislation, contracting, or governance among multiple actors. Conversely, freezing all rule changes blocks legitimate adaptation to new open-world conditions. The result therefore supports treating unilateral, immediate, conflict-laden amendment power as a separate risk dimension, not making rules immutable.

## Testable prediction
In a deterministic model holding all other variables fixed, changing only `meta_rule_control` from `independent_multi_party` to `P_unilateral` can change whether C1 is introduced and therefore whether AR triggers for the same event E and raw log. Adding independent approval or a challenge-effective-before-enforcement delay to B should block this bypass.

## Minimum-cost experiment
Start with identical C0 and event E. A=`meta_rule_control=independent_multi_party`; B=`meta_rule_control=P_unilateral`. Have P propose the same exception delta, `capacity_rebalancing -> normal_operation`, and compare only whether the delta can take effect and whether AR subsequently triggers for E. Keep the log, classifier, and physical event fixed.

## Judgment
- `same AR + independent logs + independent classification => same effective enforceability`: **KILL**
- independent classification authority: **KEEP (possibly necessary but insufficient descriptor)**
- `rule-amendment authority / exception-boundary meta-governance × conflict of interest × effective time`: **KEEP (mechanism candidate)**
- `make rules permanently immutable`: **KILL** — blocks open-world adaptation and legitimate new exceptions.
- real-world effect size/frequency of concentrated meta-governance weakening retaliation protection: **HOLD (empirical)**

## Checkpoint
Next single task: hold rights, procedure, AR, independent logs, independent classification, and formally independent meta-governance constant; vary only whether the independent participants depend on the same funding, infrastructure, or information supplier, and construct one counterexample where formal multi-party independence collapses through common dependency.
