# U29 — Counterexample: identical override power can yield different repeated-interaction optionality when post-event detection, attribution, and recovery differ

## Atomic unit
One counterexample. Claim type: logical/synthetic + mechanism candidate. Not empirical validation.

## Observation
U28 showed that nominally identical veto/fallback arrangements can diverge when override enforceability differs. Even when override power and rules are identical, whether an override remains independently detectable, attributable, and correctable after the event is a separate variable.

## Hypothesis
If veto enforceability and override authority, conditions, and latency are identical, long-run optionality under repeated interaction is identical.

## Hidden assumption
After an override, its occurrence and actor can be detected and attributed well enough, and a mistaken override can trigger correction of authority, state, or recovery paths before the next round.

## Competing hypothesis
With identical override power and an identical first failure, different post-event detection, attribution, and recovery paths can change recurrence and future reachable state-space.

## Strongest counterexample
A and B have identical verifiers, veto, fallback, interlock, P's override authority, conditions and latency, resources, and per-round deadlines. In round 1, P overrides the veto at the same time in both systems and commits the same mistaken irreversible R2. Immediate damage and first-round optionality loss are therefore identical.

Only the post-event path differs. In A, the override command is preserved in an append-only external log that P cannot modify, together with an independent sensor. Combining R2's result and event ordering identifies P's override as a necessary causal step before round 2. A predefined correction procedure temporarily suspends P's unilateral override and restores the independent fallback. On recurrence, the R3 path remains reachable.

In B, P controls both the override path and the sole audit log. P deletes the override event, making `no veto occurred` observationally indistinguishable from `veto occurred and was overridden`. The same correction rule exists but lacks evidence needed to trigger, so P retains authority. Repeated recurrence removes additional recovery paths.

Thus identical veto enforceability plus identical override rules/power does not determine repeated-interaction optionality. Independent detectability, causal attribution, and independence of corrective authority are additional state variables.

## Counterexample weakness
Auditability does not guarantee correct attribution. Append-only evidence can still share sensor failures or be interpreted through a wrong causal model; automated sanctions can themselves become an attack path through false attribution. Accountability is therefore not an unconditional safety mechanism.

## Testable prediction
In a repeated-round synthetic state machine with identical override policy and identical first failure, varying only independent logging, actor/log failure-domain separation, and independence of corrective authority will produce regions with different later irreversible-commit counts and reachable recovery paths.

## Minimum-cost experiment
Extend U28 with two rounds and one audit state. Force the same override and R2 failure in round 1 for A/B. In A preserve the override event in an independent append-only state and suspend P's override in round 2 after confirmation. In B make the same event unobservable. Compare reachability of R3 in round 2. Separately inject false attribution to test the mechanism's failure mode.

## Judgment
- Same veto enforceability + same override rules/power => same repeated optionality: **KILL**
- Override power/rules: **KEEP (limited descriptor)**
- Independent post-event detection, causal attribution, and separation of corrective/recovery authority: **KEEP (mechanism candidate)**
- A complete audit log guarantees safety: **KILL**
- Real-world effect size of accountability paths on long-run optionality: **HOLD (empirical)**

## Checkpoint
Next single task: construct one counterexample where post-event detection, attribution, and correction capability are also identical, but reversibility of the corrective action or an independent appeal/recovery path under false attribution changes weakest-node optionality.