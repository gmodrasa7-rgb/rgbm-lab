# U30 — Counterexample: with identical detection, attribution, and correction capability, reversibility and independent appeal can change weakest-node optionality

## Atomic unit
One counterexample. Claim type: logical/synthetic + mechanism candidate. Not empirical validation.

## Observation
U29 showed that post-event independent detection, attribution, and correction can alter repeated optionality under identical override power. But attribution itself can be wrong, and whether a correction triggered by false attribution is reversible is a separate variable.

## Hypothesis
If post-event detection, attribution accuracy, corrective authority, and correction trigger conditions are identical, weakest-node long-run optionality is identical.

## Hidden assumption
Even when correction is triggered by false attribution, the wrongly restricted node can independently contest the decision and recover state, authority, and resource access, or at least the correction does not irreversibly destroy future recovery paths.

## Competing hypothesis
With identical detection, attribution, correction capability, and identical false attribution, reversibility of the corrective action or independence of appeal/recovery paths can change the weakest node's future reachable state-space.

## Strongest counterexample
A and B have identical events, logs, sensors, attribution algorithm, error rate, corrective authority, correction trigger, resources, and deadlines. Because of the same observation error, both falsely attribute the event to an innocent weakest node W and suspend W's execution authority at the same time.

Only the post-correction path differs. In A, suspension is reversible and W can submit raw evidence through an appeal path that is independent of the sanction executor and its failure domain. After appeal verification, W's authority and resource access are restored, so R3 remains reachable in the next round.

In B, the same suspension immediately destroys W's authentication credential and independent resource access. The nominal appeal rule is identical, but access to that channel requires the destroyed credential. W therefore cannot exercise the appeal in practice. Even if outsiders later discover the false attribution, W's original independent recovery path is already gone and R3 is unreachable.

Thus identical detection, attribution, correction capability, and identical false attribution do not determine weakest-node optionality. Correction reversibility, executor-independent appeal, and minimum recovery resources that survive sanction are additional state variables.

## Counterexample weakness
Appeal and reversibility are not unconditionally safe. An attacker may repeatedly appeal to neutralize justified restrictions or consume recovery resources. The candidate mechanism is therefore preservation of an actually exercisable error-recovery path, not unlimited rollback or unconditional restoration.

## Testable prediction
In a repeated state machine with identical false-attribution rate and correction policy, varying only sanction reversibility and appeal-path independence will produce regions with different recovery latency, restored authority, and future reachable recovery paths for falsely attributed weakest nodes.

## Minimum-cost experiment
Extend U29 with W and one forced false attribution. Suspend W identically in A/B. In A restore credentials/resources through an independent appeal state; in B destroy the credential needed to access appeal when sanction executes. Compare reachability of R3 in the next round. Separately inject repeated malicious appeals to test the DoS failure mode.

## Judgment
- Same detection/attribution/correction capability => same weakest-node optionality: **KILL**
- Detection, attribution, and correction capability: **KEEP (limited descriptor)**
- Correction reversibility, independent appeal, and minimum post-sanction recovery resources: **KEEP (mechanism candidate)**
- More appeal/rollback capability is always safer: **KILL**
- Real-world effect size: **HOLD (empirical)**

## Checkpoint
Next single task: construct one counterexample where correction reversibility, independent appeal, and minimum recovery resources are also identical, but appeal/recovery latency crossing an irreversible deadline alone changes weakest-node optionality.