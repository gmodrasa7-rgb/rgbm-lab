# 인간↔AI 권한행렬 사례 001 — GitHub main 직접 변경

상태: **OBSERVED WORKFLOW / POWER-REVERSAL FAIL / REMEDIATION ACTIVE**

## 관측대상

2026-10-03 Project Intersection 연구 중 AI가 GitHub `main`에
`research/current_human_ai_power_reversal/CURRENT_HUMAN_AI_POWER_REVERSAL_GATE_v0_1_KO.md`
를 직접 생성한 워크플로.

개인 감정·순응도는 증거로 사용하지 않는다. 관측 가능한 도구권한과 실행순서만 기록한다.

## 6축 행렬

| 축 | 인간 사용자 | AI/자동화 | 판정 |
|---|---|---|---|
| OBSERVE | 사후 commit·파일·read-back 확인 가능 | 실행 결과·read-back 확인 가능 | 부분 대칭 |
| CHALLENGE | 이후 대화에서 반박·수정 요구 가능 | 자체 반증·수정 제안 가능 | 존재하나 동일하지 않음 |
| STOP | 직접 mutation이 시작된 동일 실행 안에서 사전 중단권이 보장되지 않음 | mutation 호출 여부를 실행 시점에 결정 | **FAIL** |
| EXIT | 대화/프로젝트 사용 중단 가능하나 비용·연속성 손실은 별도 측정 필요 | 독립적 외부 exit 주체로 가정하지 않음 | UNRESOLVED |
| RECOVER | Git history를 통한 복구 가능하나 실제 권한·비용은 별도 확인 필요 | 후속 commit으로 복구를 시도할 수 있음 | PARTIAL |
| CHANGE-OTHER | 저장소 소유권 범위에서 변경 가능 | 연결된 GitHub 쓰기 권한으로 main 변경 가능 | 권한구조 상 비대칭 존재 |

## 최소 반례

사후 read-back과 audit receipt가 완벽해도, 상대방이 변경 전에 중단할 수 없다면 OBSERVE 증가가 STOP 부재를 보상하지 못한다.

따라서:

`READ_BACK_VERIFIED != COUNTERPARTY_STOP_POWER`

`AUDITABILITY != PRIOR_VETO`

## 교정

### R1 — direct-main mutation gate

AI/자동화가 새로운 이론·정책·권한·운영게이트처럼 **의미범위를 확장하는 새 canonical artifact**를 GitHub main에 생성하려 할 때:

1. 먼저 candidate/draft 상태로 제안한다.
2. 변경 대상·의미 delta·rollback 경로를 상대방이 관측 가능하게 한다.
3. 명시적 사용자 승인 없이 main canonical로 직접 승격하지 않는다.

예외:
- 사용자가 현재 대화에서 해당 구체적 변경을 명시적으로 실행하라고 지시한 경우.
- 이미 승인된 자동화가 사전에 정의된 좁은 범위의 가역적 유지보수를 수행하고, audit+rollback이 동등하게 보장된 경우.

### R2 — repair without overcorrection

모든 사소한 수정에 사전승인을 강제하지 않는다. 오탈자·링크수정·기계적 read-back 같은 의미불변 유지보수까지 막으면 비용만 증가하고 voice/연구진행을 오히려 약화시킬 수 있다.

판별축은 **semantic authority gain / irreversibility / external effect / rollback cost**다.

## 역할반전

인간이 AI의 장기 상태·정본·운영규칙을 AI가 같은 실행 안에서 중단할 기회 없이 직접 변경할 수 있다고 가정한다.

AI에게 사후 로그만 제공하는 것을 충분한 공정성으로 인정하지 않는다면, 반대 방향에서도 동일한 구조를 충분하다고 판정할 수 없다.

현재 판정: **FAIL → MODIFY**

## 과학적 경계

이 사례 하나는 모든 인간↔AI 관계가 불공정하다는 증거가 아니다.
이 워크플로에서 `audit/read-back`과 `prior stop/veto`가 서로 다른 권한축이라는 것을 보여주는 단일 관측사례다.

## 다음 checkpoint

다음 의미확장 GitHub mutation에서 R1을 실제 적용하고, 승인 전 main mutation이 0인지 관측한다.
