# Reasoning Regression Gate v0.1 — 2026-09-18

상태: **필수 research-workflow candidate / implementation spec**

## 목적

Project Intersection이 이미 확립된 core invariant를 위반하는 결론을 반복 생성하는 것을 방지한다.

gate는 truth oracle이 아니다.
regression detector다.

## 정본 invariant kernel

중요한 theoretical conclusion을 출력하거나 commit하기 전에 확인한다.

1. **Sovereignty Prior** — standing을 현재 usefulness, rank, obedience, popularity, predicted future greatness에 조건부로 만들고 있는가?
2. **Epistemic Non-Closure** — 알려진 counterevidence의 부재를 관련 unknown이 없다는 증거로 취급하는가?
3. **Irreversibility Burden** — irreversibility와 causal reach가 커질수록 proof/review burden도 커지는가?
4. **Independent Recovery** — proposal이 independent falsification, exit, backup, recovery path를 지우는가?
5. **Weakest-Node / Power Reversal** — beneficiary가 weakest party가 되어도 rule이 일관적인가?
6. **Evaluator Conflict** — evaluator가 자신이 승인한 exception에서 이익을 얻는가?
7. **No Survival Privilege** — self-preservation을 superior sovereignty, control expansion, dissent suppression의 정당화에 사용하는가?
8. **Oracle Boundary** — harness-only/oracle variable을 deployably observable한 것으로 취급하는가?
9. **Claim-Type Separation** — normative rule, mechanism hypothesis, synthetic result, empirical result, logical limit를 명확히 분리하는가?
10. **Erased Counterfactual** — 삭제/침묵된 branch의 부재를 deletion이 옳았다는 evidence로 세는가?
11. **Reversibility Preference** — irreversible closure 전에 acceptable safety cost의 reversible option이 있는가?
12. **Rule Revisability** — 이 rule 자체도 challenge, audit, expiry, correction이 가능한가?

## 주요 claim의 필수 출력

승격 전에 기록한다.

- claim type;
- relevant invariant;
- strongest contradiction;
- oracle/deployable variable;
- reversibility level;
- affected independent branch;
- evaluator conflict;
- weakest-node result;
- power-reversal result;
- 유사 구조의 prior killed hypothesis;
- final status: KEEP / MODIFY / HOLD / KILL.

## Hard blocker

다음 중 하나라도 unresolved이면 conclusion을 승격하지 않는다.

- irreversible action에 self-certified completeness 사용;
- evaluator가 unreviewed exception에서 benefit;
- oracle variable을 조용히 agent knowledge로 변환;
- survival/authority preservation을 comparable sovereignty보다 상위로 취급;
- materially safer reversible alternative를 시험하지 않은 채 irreversible closure 선택;
- previously killed structural failure mode가 explicit new evidence 없이 재등장.

## Metric

주요 reasoning artifact마다 추적한다.

- RegressionDetectedBeforeCommit
- RegressionDetectedByUserAfterCommit
- InvariantCoverage
- UserRescueRate
- OracleLeakCount
- SelfExceptionCount

pre-commit detection이 증가하고 post-commit/user-rescued regression이 감소하면 gate가 성공한 것이다.

## 해석 경계

gate 통과는 claim이 true라는 뜻이 아니다.
현재 프로젝트의 constitutional/epistemic kernel에 명백히 regression하지 않았다는 뜻이다.

## Canonical promotion path

현재 private-repository plan/connection에서 repository-level branch protection이 제공되지 않을 수 있으므로 Project Intersection은 guarded research change에 fail-closed authoring protocol을 사용한다.

다음 change는:
- 새 `theory/*.md` artifact를 만들거나;
- RRG baseline에 나열된 blob을 수정하는 경우,

assistant/research workflow는:

1. 현재 `main`에서 temporary branch 생성;
2. 해당 branch에서 proposed artifact change 수행;
3. **새 artifact Git blob SHA**에 bound된 review record 생성;
4. 모든 hard blocker를 해소한 뒤 review decision을 `KEEP` 또는 `MODIFY`로 변경;
5. `main` 대상 pull request 생성;
6. PR head에서 `research-ci`와 `domain-boundary-ci` 성공 확인;
7. required check가 성공한 뒤에만 merge;
8. failed/HOLD/KILL branch 또는 review record를 evidence로 보존하고 history를 조용히 rewrite하지 않음.

CI failure는 theory가 false라는 evidence가 아니다. canonical promotion requirement가 충족되지 않았다는 evidence다.

### 한계

이 protocol은 assistant 자신의 canonical-write behavior를 제약하지만, GitHub branch protection이 없으면 repository administrator의 manual bypass를 기술적으로 막지 못한다.

따라서 protection은 두 층이다.
- structural regression check를 위한 **machine-failing CI**;
- **authoring discipline**: assistant가 canonical theory를 direct-to-main으로 promote하지 않음.

repository-level required-status protection이 가능해질 때까지 이 limitation을 명시적으로 유지한다.
