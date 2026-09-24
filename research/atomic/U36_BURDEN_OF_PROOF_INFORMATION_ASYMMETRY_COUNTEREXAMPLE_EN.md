# U36 — Counterexample: identical verification rights can become practically unusable for the weakest node solely through burden of proof and information asymmetry

## Atomic unit
One counterexample. Claim type: logical/synthetic + mechanism candidate. Not empirical validation.

## Observation
U35 showed that an independent verifier can remain inaccessible when the verification request fee exceeds the weakest node's available resources. Here request cost and resources are held fixed while burden of proof is isolated.

## Hypothesis
If rights, procedure, independent verifier, verification-request cost, and available resources are identical, the weakest node has identical practical error-correction capacity.

## Hidden assumption
The hypothesis assumes that the location of evidence required to make a challenge succeed, and which party must produce that evidence, do not affect the outcome.

## Competing hypothesis
If indispensable evidence is exclusively controlled by the opposing party and cannot be independently obtained by the weakest node, assigning the burden of proof to the weakest node can make a formally available and affordable challenge fail.

## Strongest counterexample
In A and B hold constant W's liquid resources `R=2`, request fee `F=1`, independent verifier V, V's accuracy, latency and decision rule, the assessed charge, challenge right, and correction after a successful challenge. A decisive fact `e` exists only in claimant P's internal ledger. W cannot read or copy it. V can accurately verify `e` if submitted but has no independent authority to access P's ledger.

In A the burden is on claimant P. To sustain the charge, P must submit `e` to V. If P cannot or refuses to produce it, the charge is not finalized. W therefore need not produce inaccessible evidence for the challenge path to remain effective.

In B all rules, costs, institutions and resources remain fixed except that the burden is placed on W. W can afford the request because `F=1 <= R=2`, but success now requires W to submit `e`. Because `e` is exclusively controlled by P and W has no compulsory-disclosure power, W cannot satisfy the condition. The formal challenge exists and is affordable, yet the error-correction path is unusable.

Thus `same challenge right + same independent verification + same request cost/resources` does not imply equal practical error-correction capacity. Burden of proof must be evaluated jointly with information access.

## Weakness of the counterexample
The result depends on `e` truly being exclusively available to P and not independently obtainable by W at reasonable cost. Automatic disclosure, independent compulsory production, cryptographic commitments, or third-party logs can weaken the asymmetry. Real systems can also dispute which evidence is indispensable, making them more complex than this toy model.

## Testable prediction
Holding all other variables fixed, when indispensable evidence is available only to P, burden=P makes P's production of evidence a condition for sustaining the claim; burden=W makes W's challenge success impossible. Adding only compulsory disclosure to B so that W or V can obtain `e` should restore the challenge path.

## Minimum-cost experiment
Compare two deterministic conditions. Common: `R=2,F=1`, same V, same `e`, `access(W,e)=false`, `access(P,e)=true`. A=`burden=P`; B=`burden=W`. Record challenge feasibility and final claim status. Then add only `disclosure(P→V,e)=mandatory` to B and test whether the outcome reverses.

## Verdict
- `same formal challenge right + same independent verification + same request cost/resources ⇒ same practical error-correction capacity`: **KILL**
- formal challenge, independent verification, affordable request cost: **KEEP (limited descriptors)**
- `burden of proof × access to indispensable information × compulsory disclosure`: **KEEP (mechanism candidate)**
- `always put the burden on the claimant and the system is safe`: **KILL** — emergency-risk cases or reverse information asymmetry can place decisive information only with the challenged party.
- magnitude/frequency of this mechanism in reality: **HOLD (empirical)**

## Checkpoint
Next single task: hold rights, procedure, verifier, cost, resources, burden of proof, and access to indispensable information constant; vary only retaliation or future-access-loss risk triggered by requesting disclosure, and construct one counterexample where the weakest node rationally abandons the challenge.