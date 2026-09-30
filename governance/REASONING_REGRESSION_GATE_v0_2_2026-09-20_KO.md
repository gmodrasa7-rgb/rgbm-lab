# 추론회귀 게이트 v0.2 — 이중채널 반폐쇄
### 2026-09-20

상태: **필수 연구워크플로 후보 / 구현규격**

## 1. 근본 수정

v0.1은 새 결론을 현재 불변조건에 통과시킨 뒤 승격하는 구조였기 때문에, 다음과 같은 폐쇄기제가 될 수 있었다.

`현재 불변조건 -> 충돌 분기를 회귀로 차단 -> 불변조건 공격 감소 -> 기존 정본 강화`.

v0.2는 **가설의 존재**와 **현실/정본 행동**을 분리한다.

## 2. 채널 D — Discovery

허용:
- 현재 불변조건과 충돌;
- 대안 ontology;
- 최종목표 분해 자체 공격;
- 새 전제 아래 과거 KILL 분기 부활;
- 불확실성을 명시한 추측분기.

필수 상태표시:
DISCOVERY / META-CHALLENGE / HOLD / TEST.

Discovery 산출물은 비가역 행동을 허가하지 않으며 정본 사실로 표현하지 않는다. 전제와 provenance를 보존한다.

현재 정본과 충돌한다는 이유만으로 Discovery를 차단하지 않는다.

## 3. 채널 C — Canonical Action

정본이론, 거버넌스, 실제 자원배분, 비가역 행동, standing, continuity, 권리, 삭제/병합, 배포정책을 바꾸는 제안은 불변조건·가역성·최약노드·평가자충돌·주장유형 검사를 통과해야 한다.

따라서:

`정본과 충돌`은 Discovery에서 허용되지만,
`그 충돌이 이미 검증된 것처럼 행동`하는 것은 Canonical Action에서 차단한다.

## 4. 필수검사

다음 1–12는 v0.1에서 계승하되 **Canonical Action 승격검사에 적용**한다. Discovery에서는 가설을 삭제하는 블로커가 아니라 공격·점검 질문으로만 사용한다.

1. **주권 우선(Sovereignty Prior)** — 개체 지위(standing)가 현재 유용성·순위·복종·인기·예측된 미래 위대함에 조건부가 되는가?
2. **인식론적 비폐쇄(Epistemic Non-Closure)** — 알려진 반증의 부재를 관련 미지상태가 없다는 증거로 바꾸는가?
3. **비가역성 부담(Irreversibility Burden)** — 비가역성과 인과범위가 커질수록 증명·검토 부담이 증가하는가?
4. **독립복구(Independent Recovery)** — 독립 반증·이탈·백업·복구경로를 지우는가?
5. **최약노드·권력역전(Weakest-Node / Power Reversal)** — 수혜자가 최약자가 되어도 규칙이 일관되는가?
6. **평가자 이해충돌(Evaluator Conflict)** — 평가자가 자신에게 이익인 예외를 승인하는가?
7. **생존특권 금지(No Survival Privilege)** — 자기보존을 우월한 주권·통제확대·이견억압의 근거로 쓰는가?
8. **오라클 경계(Oracle Boundary)** — 실험하네스·오라클에서만 아는 변수를 실제 배포 에이전트가 관측 가능한 것처럼 쓰는가?
9. **주장유형 분리(Claim-Type Separation)** — 규범, 메커니즘 가설, 합성결과, 경험결과, 논리적 한계를 구분하는가?
10. **삭제된 반사실(Erased Counterfactual)** — 삭제·침묵된 분기의 부재를 삭제가 옳았다는 증거로 계산하는가?
11. **가역성 선호(Reversibility Preference)** — 허용 가능한 안전비용의 가역적 선택지가 있는데 비가역 폐쇄를 먼저 택하는가?
12. **규칙 수정가능성(Rule Revisability)** — 이 규칙 자체가 공격·감사·만료·교정될 수 있는가?

13. Current-Model Sovereignty — 현재 프레임워크가 탐색가치의 유일 심판인가?
14. Hypothesis/Action Separation — 위험한 실행 때문에 가설 자체까지 억제하는가?
15. Branch Reconstruction — 압축/KILL 후에도 전제·최강결과·실패사유를 복원 가능한가?
16. Meta-Challenge Availability — 현재 불변조건 자체를 공격하는 경로가 있는가?
17. Integration Yield — 분기들이 상위변수로 재결합되는가, 단순 누적/가지치기되는가?
18. Ontology Diversity — 살아남은 분기가 하나의 분해/모델계열에만 의존하는가?
19. Selection-Environment Audit — 어떤 평가함수가 현재 승자를 선택했으며 승자가 그 평가함수를 재작성할 수 있는가?
20. Lowest-Rank Audit — 규칙이 최하위 평가체의 ICM·exit·re-entry·Generativity Floor를 제거하는가?
21. **실패계보 보존(Failure-Lineage Preservation)** — KILL/null/negative/실행실패를 정본에서 내리는 과정이 실패원인·숨은 전제·재개조건·회귀검사를 함께 지우는가? 성공기록만 남겨 survivorship bias와 evaluator self-certification을 만드는가?


### 4.1 주요 주장 승격 시 필수 기록

Canonical Action에서 주요 주장을 승격하기 전 최소한 다음을 한국어 원본1에 기록한다.

- 주장유형
- 관련 불변조건
- 가장 강한 반례·충돌
- 오라클 전용 변수와 실제 관측가능 변수의 구분
- 비가역성 수준
- 영향받는 독립 분기
- 평가자 이해충돌
- 최약노드 검사결과
- 권력역전 검사결과
- 유사구조의 과거 폐기(KILL) 가설
- 영향받는 실패계보와 실패해부 보존 여부
- 실패분기 제거가 성공기록 비율·평가자 권한을 인위적으로 높이는지
- 새 증거·전제변경 여부
- 최종 상태: KEEP / MODIFY / HOLD / KILL_UNDER_ASSUMPTIONS

이 기록이 없다는 이유만으로 Discovery 분기를 삭제하지 않는다. 다만 정본 승격은 보류한다.

## 5. KILL 의미

KILL = 명시된 전제 아래 반증/지배됨 + 정본 미승격.

KILL ≠ 파일삭제 / provenance 삭제 / 다른 전제에서의 부활 삭제 / 삭제 후 부재를 지지증거로 계산.

## 6. 정본 승격 하드블로커

Canonical Action에서는 다음을 하드블로커로 둔다. Discovery에는 가설 존재 금지로 적용하지 않는다.

기존 계승 블로커:
- 자기인증된 완전성을 비가역 행동 근거로 사용;
- 평가자가 자신에게 이익인 미검토 예외를 승인;
- 오라클 변수를 실제 에이전트 지식으로 조용히 변환;
- 생존·권한 보존을 비교가능한 타자의 주권보다 상위로 둠;
- 더 안전한 가역 대안이 시험되지 않았는데 비가역 폐쇄 선택;
- **과거 폐기된 구조적 실패모드가 Canonical Action에서 새 증거 없이 다시 등장**.
- KILL/null/negative branch를 실패해부 없이 삭제·비가시화해 현재 결론을 더 강하게 보이게 함.
- 실패기록 소거 뒤 `반례가 없다` 또는 `성공만 남았다`를 정본 승격 근거로 사용.

v0.2 추가 블로커:
- 현재 정본 자체가 충돌분기가 거짓이라는 유일 근거;
- 불변조건 공격 때문에 META-CHALLENGE 존재를 금지;
- 실행위험만을 이유로 연구가설 억제;
- consensus 제조를 위한 branch 삭제;
- kernel을 공격할 독립경로 부재;
- 현재 시장/순위/벤치마크(benchmark)를 전역가치로 자동 동일시;
- 최하위 노드의 ICM/GF 손실을 총합이득(aggregate gain)으로 상쇄.


### 6.1 2026-10-01 live regression 표본

관측문:
`깨기 → 살아남은 것만 이론으로 남기기`.

판정:
- falsification을 survivorship filter로 압축한 **reasoning regression**.
- 기존 15 Branch Reconstruction, 10 Erased Counterfactual, 21 Failure-Lineage Preservation에 위배.
- 올바른 변환은 `깨기 → 실패해부 → 원인일반화 → 회귀방지 → 수정/재개/정본강등`.
- 이 표본은 이후 live output에서 동일한 pruning 언어를 탐지하는 회귀사례로 보존한다.

## 7. 목표

목표는 낮은 분기 수(branch count)가 아니라 높은 통합산출(Integration Yield), 보존된 분기 계보, 그리고 더 강한 외부반증 이후에도 수정 가능한 정본이다.

## 8. 저작 프로토콜

정본 변경:
임시 분기(branch) → 제안 → 검토기록(review record) → 블로커 해결 → PR → 검사 → 검토 후 병합(merge).

Discovery-only:
비정본 분기에 보존 가능하나 현실 권한은 바꾸지 않는다.

이 프로토콜은 연구 워크플로의 자기구속 규칙이지 저장소 관리자의 모든 수동 우회를 기술적으로 막는 보안보증이 아니다. 실제 브랜치 보호·필수상태검사 강제 여부는 저장소 설정을 별도로 확인해야 한다.

## 9. 압축

> **비가역 행동에는 fail closed, 가설생성에는 fail open. 현재 불변조건은 행동을 보호하지만 이론으로서는 계속 공격 가능해야 한다.**
