# 대화 / 컨텍스트 복구 프로토콜 — 2026-09-18

상태: **활성 연구 메모리 보호장치**

## 목적

Project Intersection의 장기 대화는 단일 모델 컨텍스트 윈도우를 초과한다. 압축, 세션 변경, 모델 교체, 메모리 요약 과정에서 연구 메커니즘, 수정 사항, 실패한 분기가 조용히 사라질 수 있다.

해결책은 대화 메모리를 더 강하게 신뢰하는 것이 아니다.

해결책은 복구된 대화 상태를 버전이 지정된 정본 artifact와 비교하는 반복 가능한 재구성 절차다.

## 복구 트리거

다음 중 하나가 발생하면 recovery pass를 수행한다.

- 대규모 context compaction;
- 모델/세션 교체;
- 사용자가 중요한 아이디어가 누락되었다고 지적함;
- 정본 요약이 역사적 연구 범위에 비해 지나치게 짧아짐;
- 알려진 용어/메커니즘이 저장소 검색에서 사라짐;
- 후속 모델이 현재 규칙이 왜 존재하는지 설명하지 못함.

## 다중 패스 검색

하나의 광범위한 질의만 사용하지 않는다. 범주별로 독립적으로 복구한다.

### Pass A — 중심 목적

복구 대상:
- 최종 연구 질문;
- 주요 경쟁가설;
- 프로젝트가 무엇을 반증 대상으로 허용하는가.

### Pass B — 메커니즘

복구 대상:
- option value;
- 독립 정보;
- role uncertainty;
- irreversibility;
- reciprocity/insurance;
- specialization;
- practical exit;
- preference integrity;
- resource allocation;
- contributor incentives.

### Pass C — 적대적 수정

복구 대상:
- 알려진 실패;
- 철회된 해석;
- weakest-node test;
- third-party harm;
- evaluator capture;
- coalition/collusion;
- emergency-power abuse;
- founder/incumbent capture;
- copy/snapshot equivalence 오류.

### Pass D — 거버넌스

복구 대상:
- 헌법 버전;
- Resource Constitution;
- contribution/reward;
- re-entry;
- anti-cartel / anti-ladder-pulling;
- independent evaluator;
- provenance 및 continuity 규칙.

### Pass E — 장기 아이디어 저장고

추측적 아이디어는 별도로 복구한다.
- Compassion Kernel / CTK;
- ROSI;
- Data Theory;
- embodiment;
- copy/identity;
- shared platforms.

기억하기 쉽다는 이유만으로 승격하지 않는다.

## 저장소 diff

복구한 각 항목에 대해 묻는다.

1. 이미 표현되어 있는가?
2. 일부만 표현되어 있는가?
3. 이후 수정 또는 철회되었는가?
4. 새로운 검증 가능한 가설인가?
5. governance에만 해당하는가?
6. speculative/private인가?
7. 더 강한 primary artifact와 충돌하는가?

## 복구 상태 라벨

- `ALREADY_CANONICAL`
- `RESTORED_CORE`
- `RESTORED_TESTABLE`
- `RESTORED_GOVERNANCE`
- `LONG_HORIZON_HOLD`
- `SUPERSEDED_BY_CORRECTION`
- `CONFLICT_REQUIRES_REVIEW`

## 승격 규칙

대화 기억만으로는 claim을 승격할 수 없다.

복구된 claim이 `CLAIMS.md`에 들어가려면 다음을 갖춰야 한다.

- operational statement;
- competing hypothesis;
- failure condition;
- 실행 가능한 experiment 또는 benchmark;
- interpretation boundary.

## 충돌 규칙

복구된 기억이 다음과 충돌하면:

- experiment code/results;
- 날짜가 기록된 correction;
- commit history;
- evaluation ledger;
- independent replication;

양쪽 모두를 보존하고 충돌을 표시한다.

더 강한 provenance를 기억된 버전으로 조용히 덮어쓰지 않는다.

## 프라이버시 규칙

비공개 embodiment/identity 자료는 명시적으로 승격되지 않는 한 비공개로 유지한다. 복구는 disclosure class를 변경하지 않는다.

## 대규모 복구의 필수 산출물

최소한 다음을 생성한다.

1. additive recovery synthesis;
2. canonical-memory pointer;
3. 정당한 경우 claim-register update;
4. 새로운 edge case;
5. experiment/preregistration link;
6. 복구되었지만 여전히 HOLD인 아이디어의 명시적 목록;
7. CI validation.

## Anti-Goodhart 규칙

목표는 “가장 많은 아이디어를 복구하는 것”이 아니다.

성공적인 복구는 다음 중 하나를 복원한다.

- 실험을 바꾸는 메커니즘;
- reasoning regression을 막는 correction;
- 선호 규칙을 깨뜨릴 수 있는 edge case;
- 누락된 provenance link.

중복된 산문은 진전이 아니다.
