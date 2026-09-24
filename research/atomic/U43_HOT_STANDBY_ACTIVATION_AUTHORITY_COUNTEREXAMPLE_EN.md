# U43 — Counterexample: a technically independent hot standby is not a practical recovery path when activation authority is dependent

## Atomic unit
One counterexample. Claim type: logical/synthetic + mechanism candidate. This is not empirical validation.

## Observation
U42 showed that nominal fallback existence does not guarantee practical recovery when failure domains are correlated or switching takes too long. Even with an independent failure domain, a prepared hot standby, and sufficient switching time, the credentials, keys, or approvals required to activate it may remain controlled by an external power holder.

## Hypothesis
If rights, procedures, anti-retaliation rules, logs, classification, meta-governance, failure-domain independence, hot standby readiness, and `T_switch < T_survive` are identical, practical recoverability is also identical.

## Hidden assumption
The existence of a technical fallback is assumed to imply that the weakest node independently possesses the authority and means required to activate it.

## Competing hypothesis
Recoverability depends not only on technical readiness but on the control graph of activation capabilities. If any indispensable credential, signing key, quorum approval, routing change, or resource-release authority can be unilaterally blocked by the opposing power holder, a hot standby may not constitute an independent recovery path.

## Strongest counterexample
Hold constant across A and B: W's rights, anti-retaliation rule, logs, independent classification, meta-governance, primary path S, failure-domain-independent hot standby F, independent reserves, and `T_switch < T_survive`. F is healthy and its data is current.

In A, W independently holds signing key K and can execute failover without outside approval. If S is cut, W activates F and preserves operational independence.

In B, the same F and K exist, but the activation transaction additionally requires P's signature A. P terminates access to S and withholds A. Nothing is technically wrong with F, yet W cannot complete failover. The technical switching time remains short, but actual transition stalls indefinitely at the authority gate.

Therefore, `technically independent hot standby exists` does not imply `practical recoverability`. Recovery-path evaluation must include who can unilaterally block indispensable activation capabilities.

## Weakness of the counterexample
B requires P's approval to be a genuinely indispensable gate. The failure mode weakens if W already possesses independent credentials, if a threshold scheme permits an independent quorum without P, or if a tested break-glass path exists. A break-glass mechanism that itself depends on the same administrator, key, or infrastructure is not an independent remedy.

## Testable prediction
In an otherwise fixed state machine, vary only `activation_requires_P`: false in A and true in B. Failover outcomes after loss of S should diverge. Adding a pre-delegated credential or independent quorum to B should remove this specific failure mode.

## Minimum-cost experiment
Construct a deterministic state machine with S/F and only `S_available`, `F_ready`, `activation_key`, `approval_P`, `T_switch`, and `T_survive`. Hold `F_ready=true`, failure-domain independence, and `T_switch<T_survive` fixed; vary only whether P approval is indispensable and compare failover success. Do not promote synthetic success to empirical validation.

## Judgment
- `A technically independent hot standby preserves practical recoverability`: **KILL**
- Hot standby, failure-domain independence, and short switching time: **KEEP (potentially necessary but insufficient)**
- `independent activation capability × non-dependent credentials/keys × independent quorum × actual failover testing`: **KEEP (mechanism candidate)**
- `All external approval gates are dangerous and should be removed`: **KILL** — approvals can limit malfunction, theft, or misuse; the relevant issue is unilateral adversarial blocking and absence of an independent recovery path.
- Real-world effect size and frequency: **HOLD (empirical)**

## Checkpoint
Next single task: hold activation credentials, keys, and independent quorum constant, and vary only whether emergency break-glass authority can later be revoked or reclaimed, constructing one counterexample against `current independent activation authority ⇒ preserved deep-time recovery authority`.