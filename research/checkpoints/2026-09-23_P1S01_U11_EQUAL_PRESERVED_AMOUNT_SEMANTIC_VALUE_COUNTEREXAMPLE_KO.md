# P1S01-U11 동일 상태보존량의 대체가능성·의미가치 반례 — 한글 원본1

날짜: 2026-09-23
증거등급: 논리/합성 반례. 현실 경험검증 아님.

## 완료한 원자단위
반례 1개: 동일한 상태 보존량이면 복구/deep-time optionality를 충분히 동등하게 취급할 수 있다는 claim을 검수했다.

## 관찰
U10은 동일 `T_rebuild`에서도 핵심 상태 손실 여부가 rollback 가능성을 갈라놓을 수 있음을 보였다. 그러나 단순 보존량도 어떤 상태가 남았는지를 구분하지 못한다.

## 가설
동일한 상태량을 보존한 두 시스템은 복구 optionality 측면에서 동등하게 취급할 수 있다.

## 숨은 가정
보존된 상태 단위들이 대체가능성과 미래 선택지 생성에 미치는 영향이 충분히 균질하다고 가정한다.

## 경쟁가설
상태량이 같아도 비대체적 분기정보·검증 provenance·복구 키처럼 특정 선택지를 여는 상태를 보존했는지에 따라 reachable option set이 달라진다.

## 가장 강한 반례
A와 B가 각각 상태 token 2개를 보존하여 보존량을 동일하게 둔다.

- A: `{branch_key, provenance}`를 보존한다. 두 token은 과거 분기 선택과 그 분기의 검증근거를 재구성하는 데 필요하다.
- B: `{cache_1, cache_2}`를 보존한다. 두 token은 다른 경로에서 다시 계산할 수 있으며 과거 분기 복원에는 필요하지 않다.

보존량은 2로 같지만 동일 rollback 요청에서 A는 과거 분기를 식별·검증해 복원할 수 있고 B는 그렇지 못한다. 따라서 상태 보존량은 optionality의 충분통계량이 아니다.

## 반례의 약점
`branch_key`, `provenance`, `cache`의 역할은 synthetic하게 정의했다. 현실에서는 일부 상태가 다른 데이터·행위자·모델에서 재구성될 수 있고, 어떤 상태가 비대체적인지는 환경과 시간에 따라 달라질 수 있다. open-world에서 미관측 대체경로를 자동으로 부재로 처리할 수 없다.

## 검증 가능한 예측
동일 수의 state token을 보존한 toy state machine 두 개에서 A에는 rollback에 필요한 비대체 token을, B에는 재계산 가능한 token만 남기면 동일 rollback query에 대한 reachable branch 집합이 달라진다.

## 최소비용 실험
분기 `x/y`와 검증 provenance가 있는 toy state machine을 만든다. A에는 `branch_key+provenance`, B에는 같은 개수의 재계산 가능한 cache token을 남긴다. 나머지 조건을 고정하고 과거 `x` 분기의 검증된 복원을 요구한다. A만 복원할 수 있으면 보존량 충분통계량 claim은 실패한다.

## 판정
- 상태 보존량을 제한적 기술자로 사용: **KEEP**
- 동일 상태 보존량 ⇒ 동일 복구/deep-time optionality: **KILL**
- 상태별 대체가능성 및 특정 미래 선택지에 대한 기능적 역할을 별도 표현: **KEEP (mechanism candidate)**
- 현실 상태의 비대체성/의미적 중요도: **HOLD / empirical-operational unresolved**

## 확인된 증거·반례
동일하게 token 2개를 보존해도 비대체적 `branch_key+provenance`를 남긴 A와 재계산 가능한 cache만 남긴 B는 동일 rollback 요구에서 가능한 선택지가 다르다. 양(quantity)과 기능적 optionality는 동일하지 않다.

## 다음 실행의 단일 작업
상태별 `대체가능성`을 표시하는 것만으로 충분한지, 현재는 대체 가능하지만 미래 환경변화 후 대체경로가 사라지는 반례 1개로 검수한다.
