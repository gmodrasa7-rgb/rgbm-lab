# U32 — Counterexample: an automatic status-quo stay during appeal can protect the weakest node while removing a third party's irreversible option

## Atomic unit
One counterexample. Claim type: logical/synthetic + mechanism candidate. Not empirical validation.

## Observation
U31 showed that even when a recovery path exists, weakest-node optionality can disappear if recovery latency crosses an irreversible deadline. A natural remedy is to automatically preserve the status quo until the appeal finishes. But preserving the status quo can itself consume another agent's deadline.

## Hypothesis
If an appeal is filed before an irreversible deadline, an automatic status-quo stay always improves total optionality.

## Hidden assumption
Besides W's option protected by the stay, no third party X forced to wait because of the stay has an earlier irreversible deadline or a non-substitutable option.

## Competing hypothesis
An automatic stay can preserve one recovery path for W while irreversibly removing X's independent recovery/exit path, so the stay cannot be generalized as an unconditional optionality improvement.

## Strongest counterexample
A and B have the same weakest node W, third party X, false attribution, reversible sanction on W, independent appeal body, appeal-to-restoration latency of 2, W deadline T=3, and temporal slack. In both, W's appeal triggers a stay that prevents reassignment of W's independent recovery slot L until T=3, and W is restored at T=2.

Additionally, X has a non-substitutable resource slot M usable only by T=1. M requires the same physical substrate Q as W's L, and both cannot be reserved simultaneously. If X cannot secure M by T=1, an external process permanently retires Q and X's independent exit path X_exit disappears.

In A, the stay freezes only reassignment of W's L while allowing temporary partitioning/substitute use of shared substrate Q, so X secures M at T=1. W is restored at T=2 and both W_R3 and X_exit remain reachable.

In B, `preserving the status quo` is defined as freezing the entire use-state of Q, preventing X from securing M by T=1. W is identically restored at T=2 and W_R3 is preserved, but X_exit is irreversibly lost at T=1.

Thus even with identical W recovery latency, deadline, temporal slack, and protective effect on W, total reachable state-space can decrease when the scope of an automatic stay conflicts with a third party's irreversible deadline. `automatic stay = increased optionality` does not hold.

## Counterexample weakness
The counterexample requires shared substrate Q and a non-substitutable deadline for X. If resources are separable or X has an equivalent alternative path, the conflict can disappear. Also, simply summing option counts across agents hides non-commensurable rights and harms. The candidate mechanism is therefore not abolishing stays, but checking the causal scope frozen by a stay together with third-party irreversible deadlines.

## Testable prediction
In the same state machine with W's appeal conditions fixed, changing only stay scope from `freeze L reassignment` to `freeze all Q use` should preserve W_R3 in both conditions but reduce X_exit reachability to zero only in the latter. Giving X an independent substitute substrate Q2 before its deadline should eliminate the difference.

## Minimum-cost experiment
Extend the U31 toy state machine with X, M, Q, and X deadline T=1. Hold W recovery time=2 and W deadline=3 fixed. Set condition A to narrow stay (freeze L only) and B to broad stay (freeze all Q), then compare the reachability vector `{W_R3, X_exit}` after T=3. Add Q2 and test whether third-party path loss disappears.

## Judgment
- `Automatic pre-deadline status-quo stay always improves optionality`: **KILL**
- Temporary preservation before an irreversible deadline: **KEEP (limited descriptor)**
- Stay causal scope × third-party irreversible deadline × substitute-path availability: **KEEP (mechanism candidate)**
- `Removing stays is safer`: **KILL**
- Real-world effect size: **HOLD (empirical)**

## Checkpoint
Next single task: hold W/X deadlines, stay scope, and substitute paths equal, then construct one counterexample where only who bears the stay cost and the asymmetry of cost transfer differ, causing voluntary appeal/cooperation incentives to collapse; attack `procedurally symmetric stays symmetrically preserve incentives for voluntary coexistence`.