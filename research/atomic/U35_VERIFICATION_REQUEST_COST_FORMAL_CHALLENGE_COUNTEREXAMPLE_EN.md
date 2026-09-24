# U35 — Counterexample: identical independent-verification rights can become practically unavailable to the weakest node through request cost alone

## Atomic unit
One counterexample. Claim type: logical/synthetic + mechanism candidate. This is not empirical validation.

## Observation
U34 showed that an independent verification path can constrain manipulation by cost-assessment power. But existence of a verification path and practical accessibility to it are distinct.

## Hypothesis
If rights, procedure, true cost, assessment rule, independent verifier, and challenge-success conditions are identical, a formal challenge right is equally effective for the weakest node.

## Hidden assumption
The cost of invoking verification is affordable regardless of the actor's resource constraint, or at least smaller than the loss that can be avoided by correcting an erroneous bill.

## Competing hypothesis
Even with a fully independent and accurate verifier, requiring the challenger to prepay verification cost can make the path inaccessible to a resource-poor node. Formal challenge right and practical challenge capacity are distinct.

## Strongest counterexample
In A and B, W has liquid resources `R=2`; true cost, assessment rule, billed amount, independent verifier, verification accuracy, processing time, and correction rule after successful challenge are identical. Reversing the erroneous bill avoids loss `L=4`. Only the prepaid verification-request fee differs.

In A, request fee `F=1`, which W can pay. W invokes independent verification, the erroneous bill is corrected, and W preserves resources and options.

In B, the same formal right and same independent verifier exist, but W must prepay `F=3`. Because `R=2 < F=3`, W cannot access the verifier. The challenge right exists on paper but cannot be exercised; the erroneous bill becomes final and later options shrink.

Therefore, the existence of an independent verifier and formal challenge right does not by itself preserve the weakest node's error-correction path. The resource threshold and prepayment structure for invoking verification are separate variables.

## Weakness of the counterexample
`R=2`, `F=1/3`, and `L=4` are synthetic boundary values, not empirical estimates. Fee waivers, post-payment, prevailing-party reimbursement, public funds, or third-party advances can weaken the effect. Conversely, even low monetary fees may coexist with time, information, cognitive, or retaliation barriers.

## Testable prediction
Hold verification accuracy and all adjudication rules fixed and compare W's resources `R` with request fee `F`. Challenge should execute when `F <= R` and fail to execute when `F > R`. Removing only prepayment in B, or replacing it with automatic advance-and-settlement, should restore challenge execution.

## Minimum-cost experiment
Compare two deterministic toy-model conditions: A=`R=2,F=1`, B=`R=2,F=3`. Hold verifier result and correction rule identical. Record whether challenge is invoked, final bill, and W's remaining options. Then remove only prepayment from B and test whether the result changes.

## Judgment
- `same formal challenge right + same independent verification ⇒ same practical error-correction capacity`: **KILL**
- independent verifier and formal challenge right: **KEEP (limited descriptors)**
- verification-request cost × prepayment obligation × weakest-node available resources: **KEEP (mechanism candidate)**
- `making verification cost always zero is safe`: **KILL** — abuse, DoS, and strategic-delay risks remain.
- real-world magnitude/frequency of this access barrier: **HOLD (empirical)**

## Checkpoint
Next single task: hold rights, procedure, verifier, verification-request cost, and available resources fixed, and vary only whether the claimant or weakest node bears the burden of proof; construct one counterexample where asymmetric access to evidence makes a formal challenge fail.