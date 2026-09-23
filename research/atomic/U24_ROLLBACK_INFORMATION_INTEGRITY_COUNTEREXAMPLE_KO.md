# U24 — 반례: 동일한 rollback 능력·비용에서도 rollback 후 정보 무결성이 optionality를 분리한다

## 원자단위
반례 1개. 주장 유형: 논리/synthetic + mechanism candidate. 현실 경험검증이 아니다.

## 관찰
U23은 실패한 재구성의 rollback 가역성이 실패 후 선택지 보존을 바꿀 수 있음을 보였다. 그러나 물리적/운영상태를 복원하는 것과 다음 행동을 고르는 데 필요한 정보상태를 복원하는 것은 동일하지 않다.

## 가설
재구성 후보·시도시간·rollback 가능성·rollback 비용이 동일하면 deep-time 복구 optionality도 동일하다.

## 숨은 가정
rollback이 실행 상태뿐 아니라 진단 로그·센서 provenance·실패원인 표지 등 다음 복구행동 식별에 필요한 정보도 동일하게 보존한다고 가정한다.

## 경쟁가설
물리상태와 rollback 비용이 같아도 rollback 후 정보의 보존/오염이 다르면 다음 복구행동의 식별가능성이 달라져 deadline 전 optionality가 갈릴 수 있다.

## 가장 강한 반례
A와 B는 동일한 초기상태 S0, 재구성 후보 R1/R2/R3, 각 시도시간 1, 동일한 자원·권한·deadline t=7을 가진다. t=2에 장애가 발생하고 둘 다 R1을 시도해 t=3에 실패한다. 둘 모두 동일 비용 1로 t=4까지 S0로 완전 rollback하며 R2와 R3 모두 실행 가능하다. 차이는 정보상태뿐이다. A는 R1 실패 직전에 생성된 독립 진단표지 d를 rollback 밖의 append-only 로그에 보존한다. d는 실제 장애가 F2임을 식별하며 F2에서는 R2가 성공하고 R3는 실패한다. B는 rollback 과정에서 d가 이전 정상상태 값으로 덮어써져, rollback 뒤 관측이 F2와 F3를 구별하지 못한다. 추가 진단에는 2시간이 필요하다. A는 t=4에 R2를 선택해 t=5에 복구한다. B는 올바른 행동을 식별하려면 t=6까지 진단한 뒤 R2를 실행해 t=7에야 완료하며, deadline을 t<7의 엄격한 복구완료 조건으로 두면 실패한다. 더 단순하게 deadline을 t=6으로 두면 A만 성공한다. 핵심은 두 시스템의 실행상태·후보집합·rollback 능력·rollback 비용은 같지만 rollback 후 epistemic state가 다르다는 점이다.

## 반례의 약점
정보보존을 rollback 능력의 일부로 넓게 정의하면 비교조건이 붕괴한다. 따라서 rollback capability는 실행상태 복원으로 한정하고 epistemic rollback semantics를 별도 변수로 둬야 한다. 또한 보존된 로그 자체가 오염되거나 공격자에 의해 조작될 수 있으므로 정보보존량이 많을수록 항상 좋다는 결론은 나오지 않는다.

## 검증 가능한 예측
동일한 상태전이계·rollback 시간·복구 후보를 가진 두 synthetic 시스템에서 실패 직전 진단표지의 rollback 범위 포함 여부만 바꾸면, rollback 후 원인 식별에 필요한 추가 관측시간과 deadline 제약 복구 reachability가 달라질 수 있다.

## 최소비용 실험
F2/F3 두 숨은 장애상태와 R2/R3 두 상이한 정답 행동을 갖는 작은 POMDP/상태전이계를 만든다. A는 실패 진단표지 d를 rollback 외부 로그에 보존하고 B는 d를 삭제한다. 물리상태·행동집합·rollback 비용을 고정한 채 deadline 전 올바른 복구상태 도달 여부를 비교한다.

## 판정
- 동일 재구성 후보 + 시간 + rollback 능력/비용 ⇒ 동일 optionality: **KILL**
- 실행상태 rollback 능력/비용: **KEEP (제한적 기술자)**
- rollback 후 정보 무결성·provenance·원인 식별가능성: **KEEP (mechanism candidate)**
- 정보 보존량 증가 ⇒ 항상 안전: **KILL**
- 현실 시스템에서의 효과크기: **HOLD (empirical)**

## 체크포인트
다음 단일 작업: 실행상태·rollback 비용·정보 무결성과 식별가능성까지 동일하지만, 보존된 정보에 대한 독립 검증가능성/신뢰경로 차이만으로 잘못된 복구행동 채택과 optionality가 갈리는 반례 1개를 구성한다.