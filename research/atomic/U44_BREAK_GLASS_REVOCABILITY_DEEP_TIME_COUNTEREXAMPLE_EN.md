# U44 — Counterexample: Present Independent Activation Authority Does Not Preserve Deep-Time Recovery if It Can Later Be Revoked

## Atomic unit
One counterexample. Claim type: logical/synthetic + mechanism candidate. This is not empirical validation.

## Observation
U43 showed that even a technically independent hot standby is not a practical recovery path when activation capability depends on an opposing power holder. But even when the weakest node currently holds independent credentials, keys, and quorum authority, present independence does not guarantee deep-time independence if another actor can later revoke those capabilities.

## Hypothesis
If the weakest node currently holds independent activation credentials, keys, and quorum and can successfully fail over, its recovery right remains preserved in the future.

## Hidden assumption
The hypothesis silently assumes persistence or non-revocability of currently valid capabilities. It evaluates capability only as present exercisability while ignoring who controls its lifetime, renewal, revocation, and reissuance.

## Competing hypothesis
Deep-time recovery depends not only on present possession of capability but on control over its future persistence. If credential expiry, certificate revocation, key rotation, account disablement, quorum-membership change, or firmware trust-root change is under unilateral external control and there is no independent reissuance/reconstruction path, present independent activation authority can disappear over time.

## Strongest counterexample
Hold constant across A and B: W's rights and procedures, hot standby F, independent failure domain, independent reserves, `T_switch < T_survive`, current activation credential K, current independent quorum Q, and a currently successful break-glass test. At t0 both A and B can activate F without P.

Only one dimension differs. In A, K/Q validity cannot be revoked without actors independent of W, and W has an independent reissuance/reconstruction path. In B, P can unilaterally revoke K in the trust-root/credential registry or change Q membership at t1, while W has no reissuance path independent of P.

P does not interfere with the t0 break-glass test. Instead P revokes K during normal operation and blocks primary path S at t2. A and B, observationally identical as 'holding independent activation authority' at t0, then diverge: A activates F; B cannot because the capability has already been extinguished.

Therefore `present independent activation authority` does not imply `preserved deep-time recovery`. Evaluation must include authority over capability creation, renewal, revocation, reissuance, and trust-root modification.

## Weakness of the counterexample
The revocation in B must affect the authorization layer actually required by the activation path. If W owns a fully independent trust root with sustainable self-renewal, or retains a reconstruction path independent of P after revocation, this specific counterexample weakens. Conversely, absolute non-revocability creates another failure mode: stolen keys or malfunctioning actors may become impossible to isolate.

## Testable prediction
In an otherwise identical state machine, keep t0 failover success fixed. Only the combination `revocation_authority=P` and `independent_reissuance=false` should make B fail after revocation at t1 and outage at t2. Adding independent reissuance or a threshold trust root that P cannot unilaterally modify should remove this specific failure.

## Minimum-cost experiment
Build a deterministic three-time-point (t0/t1/t2) state machine with only `credential_valid`, `revocation_authority`, `independent_reissuance`, `quorum_valid`, `S_available`, and `F_ready`. Verify successful failover for both at t0, vary only revocation capability at t1, and retest at t2. Do not promote synthetic success to empirical validation.

## Judgment
- `Present independent activation authority ⇒ preserved deep-time recovery`: **KILL**
- Present independent credentials/keys/quorum and break-glass testing: **KEEP (present-time descriptor, insufficient)**
- `capability-lifecycle independence × distributed revocation authority × independent reissuance/reconstruction × periodic future-time failover testing`: **KEEP (mechanism candidate)**
- `Recovery authority must be absolutely non-revocable`: **KILL** — safe revocation is also required for compromise, malfunction, and legitimate authority transition; the target is prevention of unilateral hostile revocation while preserving independent recovery.
- Real-world effect size/frequency: **HOLD (empirical)**

## Checkpoint
Next single task: hold capability lifecycle, distributed revocation authority, and independent reissuance constant, and vary only preservation of the knowledge/tools needed for future generations to understand and reconstruct the trust root or reissuance process; construct one counterexample against `institutional recovery right preserved ⇒ deep-time executability preserved`.