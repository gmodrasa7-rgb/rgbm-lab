# P1S01-U10 동일 복구시간의 성공확률·상태손실 은폐 반례 — 한글 원본1

날짜: 2026-09-23
증거등급: 논리/합성 반례. 현실 경험검증 아님.

## 완료한 원자단위
반례 1개: 동일한 `T_rebuild`이면 복구 optionality를 충분히 동등하게 취급할 수 있다는 claim을 검수했다.

## 관찰
U09는 topology와 최소 절단집합 크기 `k`가 같아도 `T_rebuild`와 비가역 deadline의 관계 때문에 optionality가 갈릴 수 있음을 보였다. 그러나 복구 완료시간만 같아도 복구 결과의 신뢰성과 보존 상태는 다를 수 있다.

## 가설
동일한 의존구조와 동일한 `T_rebuild`를 가진 두 시스템은 복구 optionality 측면에서 동등하게 취급할 수 있다.

## 숨은 가정
`T_rebuild`가 같으면 (1) 복구 시도가 성공할 가능성, (2) 복구 후 핵심 상태의 보존 정도도 충분히 같다고 가정한다.

## 경쟁가설
동일 `T_rebuild`에서도 복구 성공가능성 또는 복구 후 상태손실이 다르면 실제 선택지 집합과 오류수정 가능성이 달라진다.

## 가장 강한 반례
A와 B의 topology, `k`, `T_rebuild=5일`, `T_deadline=10일`을 동일하게 둔다.

- A: 5일 뒤 원래 핵심 상태 `S`를 보존한 채 복구된다.
- B: 5일 뒤 서비스 자체는 재기동되지만 핵심 상태 `S`가 소실되어 이전 결정의 취소·검증·분기 복원이 불가능하다.

두 시스템은 동일 deadline 안에 같은 시간에 재기동되지만 A에는 과거 상태로부터 다시 선택할 수 있는 경로가 남고 B에는 없다. 따라서 `T_rebuild`는 deep-time optionality의 충분통계량이 아니다.

같은 구조는 상태손실 대신 성공확률 차이로도 만들 수 있지만, 확률값을 임의로 부여하지 않기 위해 이번 원자단위에서는 상태보존 여부만 사용한다.

## 반례의 약점
`S`는 synthetic 핵심 상태이며 현실 시스템에서 어떤 상태가 선택지 보존에 필수인지는 별도 empirical/operational 정의가 필요하다. 또한 상태가 완전히 복원되지 않아도 다른 경로로 기능적 선택지를 재구성할 가능성은 open-world에서 배제할 수 없다.

## 검증 가능한 예측
동일 `k`, `T_rebuild`, `T_deadline`인 두 synthetic 시스템에서 한쪽만 rollback/branch에 필요한 상태 `S`를 삭제하면, 재기동 시간은 같아도 가능한 사후 선택지 집합의 크기 또는 특정 rollback 가능 여부가 달라진다.

## 최소비용 실험
동일 snapshot 기반 toy state machine 두 개를 만든다. 둘 다 5 step 뒤 재기동시키되 B에서만 이전 분기 복원에 필요한 state token을 제거한다. 동일한 과거 분기로 rollback 요청을 넣어 A만 성공하고 B가 실패하면 `T_rebuild` 충분통계량 claim은 실패한다.

## 판정
- `T_rebuild`를 시간축 복구 기술자로 보존: **KEEP (limited descriptor)**
- 동일 `T_rebuild`이면 복구/deep-time optionality도 충분히 같다는 claim: **KILL**
- 복구 후 핵심 상태 보존/rollback 가능성을 별도 상태로 보존: **KEEP (mechanism candidate)**
- 현실 시스템에서 어떤 상태가 필수이며 대체 가능한지: **HOLD / empirical-operational unresolved**

## 확인된 증거·반례
동일 `T_rebuild=5일 < T_deadline=10일`이어도 핵심 상태 `S`를 보존한 A와 소실한 B는 rollback 가능성이 다르다. 빠른 재기동과 선택지 복원은 동일 개념이 아니다.

## 다음 실행의 단일 작업
핵심 상태 보존 여부를 binary로 두는 것조차 충분한지, 동일한 상태 보존량이지만 상태의 `대체가능성/의미적 중요도` 차이 때문에 optionality가 갈리는 반례 1개로 검수한다.
