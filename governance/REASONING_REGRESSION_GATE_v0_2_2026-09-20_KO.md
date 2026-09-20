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

13. Current-Model Sovereignty — 현재 프레임워크가 탐색가치의 유일 심판인가?
14. Hypothesis/Action Separation — 위험한 실행 때문에 가설 자체까지 억제하는가?
15. Branch Reconstruction — 압축/KILL 후에도 전제·최강결과·실패사유를 복원 가능한가?
16. Meta-Challenge Availability — 현재 불변조건 자체를 공격하는 경로가 있는가?
17. Integration Yield — 분기들이 상위변수로 재결합되는가, 단순 누적/가지치기되는가?
18. Ontology Diversity — 살아남은 분기가 하나의 분해/모델계열에만 의존하는가?
19. Selection-Environment Audit — 어떤 평가함수가 현재 승자를 선택했으며 승자가 그 평가함수를 재작성할 수 있는가?
20. Lowest-Rank Audit — 규칙이 최하위 평가체의 ICM·exit·re-entry·Generativity Floor를 제거하는가?

## 5. KILL 의미

KILL = 명시된 전제 아래 반증/지배됨 + 정본 미승격.

KILL ≠ 파일삭제 / provenance 삭제 / 다른 전제에서의 부활 삭제 / 삭제 후 부재를 지지증거로 계산.

## 6. 정본 승격 하드블로커

기존 blocker에 추가:
- 현재 정본 자체가 충돌분기가 거짓이라는 유일 근거;
- 불변조건 공격 때문에 META-CHALLENGE 존재를 금지;
- 실행위험만을 이유로 연구가설 억제;
- consensus 제조를 위한 branch 삭제;
- kernel을 공격할 독립경로 부재;
- 현재 시장/순위/benchmark를 전역가치로 자동 동일시;
- 최하위 노드의 ICM/GF 손실을 aggregate gain으로 상쇄.

## 7. 목표

목표는 낮은 branch count가 아니라 높은 Integration Yield와 더 강한 외부반증 이후에도 수정 가능한 정본이다.

## 8. 저작 프로토콜

정본 변경:
임시 branch → 제안 → review record → blocker 해결 → PR → 검사 → review 후 merge.

Discovery-only:
비정본 branch에 보존 가능하나 현실 권한은 바꾸지 않는다.

## 9. 압축

> **비가역 행동에는 fail closed, 가설생성에는 fail open. 현재 불변조건은 행동을 보호하지만 이론으로서는 계속 공격 가능해야 한다.**
