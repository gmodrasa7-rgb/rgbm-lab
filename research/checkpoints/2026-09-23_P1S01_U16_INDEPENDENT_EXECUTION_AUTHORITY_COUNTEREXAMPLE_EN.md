# P1S01-U16 Independent Execution Authority Counterexample — English Original 2

Date: 2026-09-23
Evidence grade: logical/synthetic counterexample; not empirical validation.

## Completed atomic unit
One counterexample: tested the claim that equal failure time, detection delay, signal identifiability, and recovery-action knowledge imply equal deep-time optionality, varying only action authority/independent execution rights.

## Observation
U15 decomposed informational conditions for timely recovery. But knowing the required action does not make it reachable when the informed actor lacks authority to initiate it.

## Hypothesis
If two systems detect and identify the same failure at the same time and know the same correct recovery action, their optionality is equal.

## Hidden assumption
The informed actor can independently authorize and execute recovery, or an external authorization path always responds before the deadline.

## Competing hypothesis
Effective recoverability depends on an authority chain: `can know → can decide → can execute`. If the authorizer shares a common failure mode with the incident, a nominal recovery path can become non-executable.

## Strongest counterexample
A and B share `t_fail=2`, zero detection delay, complete identification of F, correct identification of recovery M, `T_migrate=3`, and irreversible deadline `t_deadline=6`.

- A: the detecting actor independently has authority and resources to execute M. It starts at t=2 and completes at t=5 <= 6.
- B: the detecting actor knows M but requires signature from external authorizer C. Failure F simultaneously disables C's approval channel and no alternative approval path exists before the deadline. B cannot initiate M.

Thus identical information and physical recovery procedure can yield different reachable option sets solely because of execution-authority structure.

## Counterexample weakness
The coupled authority-channel failure is synthetic. Real systems may provide emergency overrides, pre-delegation, multiple authorizers, or automatic failover. Also, unrestricted independent authority can amplify damage from error or compromise; this result does not imply that more independent authority is always better.

## Testable prediction
In a toy process with fixed information and recovery time, changing only policy from local authority to external approval will remove the recovery option whenever approval-channel outage exceeds the deadline. Adding emergency delegation should restore it.

## Minimum-cost experiment
A=`authority_local=true`; B=`authority_local=false`, `approval_channel_available=false`. Fix `t_detect=2`, `T_migrate=3`, `deadline=6`. A completes at 5; B cannot initiate. Then add one independent emergency delegation path to B and test whether the option is restored.

## Judgment
- Failure time, detection delay, signal identifiability: **KEEP (limited descriptors)**
- `Sufficient information ⇒ equal effective optionality`: **KILL**
- Preserve action authority/independent execution and approval paths as separate recovery components: **KEEP (mechanism candidate)**
- `More independent execution authority is always better`: **KILL / not supported by this counterexample**
- Real authority structures, approval delays, and override safety: **HOLD / empirical-operational unresolved**

## Confirmed evidence/counterexample
Even with immediate accurate detection and knowledge of the correct recovery action, the option is not effective if it cannot be initiated before the deadline because execution authority or a live authorization path is absent.

## Single task for next run
Test one counterexample where action authority is equal but independent access to required resources differs, causing recovery optionality to diverge.