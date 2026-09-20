# GitHub Storage-Only Operation Mode v0.1
### 2026-09-20

Status: **Current operating rule / temporary mode**
Original role: **English Original 2**

## 1. Observation

On 2026-09-20, the latest automatic GitHub Actions runs on `main` terminated before reaching ordinary research-code test execution.

Confirmed cases:
- `research-ci` run `35503949865`, HEAD `c85957be4d870ecbef1170726749f4c1d94b8b7a`: `failure`
- `domain-boundary-ci` run `35503949812`, same HEAD: `failure`
- Both jobs ended within a few seconds and produced no execution-step information.
- Job-log retrieval was also consistent with the absence of an actual execution log.

Therefore, the current evidence does **not** identify a failure of the research code itself.
It is consistent with runner/Actions execution failing to reach the research-compute stage, but the exact external cause—such as account, billing, or platform policy—is not established by repository evidence.

Judgment: **UNRESOLVED_INFRA_CAUSE / COMPUTE_UNAVAILABLE**

## 2. Current role separation

GitHub currently serves as:
- canonical storage
- version control and commit provenance
- preservation of KO Original 1 / EN Original 2
- experiment preregistration
- storage of inputs, outputs, and negative results
- audit and review records
- preservation of code and procedures needed for independent reproduction

GitHub currently does not serve as:
- automatic compute
- approval of current canon through CI status
- a proxy for research validity based on Actions success
- evidence that an experiment completed merely because an automation was configured

## 3. Compute and verification

Computation is performed in an actually executable environment outside GitHub.
Regardless of execution environment, the repository should preserve at least:

1. preregistration or execution purpose
2. commit/file version of code and inputs
3. execution environment and key conditions
4. raw output or result summary
5. Korean interpretation and counterexample review
6. synchronization to English Original 2
7. reproduction status and unresolved discrepancies

Code that was not executed is **not an experimental result**.
A hypothesis reviewed only as text is **not promoted to empirical validation**.

## 4. Verification states

From now on, states are separated as:

- `STORED`: storage and provenance confirmed only
- `TEXT_REVIEWED`: logic/document review complete; not execution validation
- `EXECUTED_EXTERNAL`: actually executed outside GitHub
- `REPRODUCED_INDEPENDENTLY`: reproduced in an independent environment/node
- `UNRESOLVED`: cause or result judgment incomplete

Current GitHub Actions failures do not automatically KILL a research claim.
Conversely, inability to run Actions does not justify KEEP.

## 5. Workflow handling

`.github/workflows/domain-boundary-ci.yml` and
`.github/workflows/research-ci.yml` are retained rather than deleted.

Current treatment:
- automatic push/PR triggers removed
- `workflow_dispatch` only
- preserved as **dormant validation specifications** that can be reactivated only after runner/compute recovery is independently confirmed

No automatic reactivation.
After recovery, begin with a small smoke test, confirm real step/log generation and validate its result before scaling up.

## 6. Canonical judgment rule

Historical CI SUCCESS is preserved only as provenance for the specific commit on which it occurred.
Verification status for the current HEAD is not inherited from prior SUCCESS.

Current canonical judgment separates:
`storage state + actual execution evidence + Korean semantic review + counterexample/reproduction state`.

## 7. Reactivation conditions

GitHub compute may be used again only after at least:
1. a runner actually starts execution steps
2. logs are generated and retrievable
3. a minimal smoke test passes
4. rerunning the same commit produces a consistent result
5. CI remains a regression check rather than an oracle for research truth

Until then, GitHub is **a repository, not a compute engine**.
