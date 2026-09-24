# U32 — 반례: 항소 중 자동 status-quo stay는 weakest node를 보호하면서도 제3자의 비가역 선택지를 제거할 수 있다

## 원자단위
반례 1개. claim 유형: 논리/synthetic + mechanism candidate. 현실 경험검증이 아니다.

## 관찰
U31은 복구경로가 존재해도 복구 지연이 비가역 deadline을 넘으면 weakest-node optionality가 소실될 수 있음을 보였다. 자연스러운 보완책은 항소가 끝날 때까지 현상(status quo)을 자동 보존하는 것이다. 그러나 보존되는 현상 자체가 다른 개체의 deadline을 소비할 수 있다.

## 가설
비가역 deadline 전에 항소가 제기되면 자동 status-quo stay는 항상 전체 optionality를 개선한다.

## 숨은 가정
stay가 보존하는 W의 선택지 외에, stay 때문에 기다려야 하는 제3자 X에게 더 이른 비가역 deadline이나 대체 불가능한 선택지가 없다고 가정한다.

## 경쟁가설
자동 stay는 W의 한 복구경로를 보존하면서 X의 독립 복구·이탈경로를 비가역적으로 제거할 수 있으므로, stay 자체가 항상 optionality 개선이라고 일반화할 수 없다.

## 가장 강한 반례
A와 B에는 동일한 weakest node W, 제3자 X, 동일한 오귀속, 가역적 W 제재, 독립 항소기관, 동일한 항소→복구 지연 2, 동일한 W deadline T=3, 동일한 시간여유가 있다. W가 항소하면 T=3까지 W의 독립 복구슬롯 L을 재할당하지 않는 stay도 양쪽에서 동일하게 작동하며 W는 T=2에 복구된다.

추가로 X는 T=1에만 사용할 수 있는 대체 불가능한 자원슬롯 M을 가진다. M은 W의 L과 물리적으로 같은 공유기반 Q를 요구하며 동시에 둘을 예약할 수 없다. X가 T=1까지 M을 확정하지 못하면 외부 과정이 Q를 영구 폐기하여 X의 독립 이탈경로 X_exit가 사라진다.

A에서는 stay가 W의 L 재할당만 정지시키되 공유기반 Q의 임시 분할/대체 사용을 허용하여 X가 T=1에 M을 확정한다. W는 T=2 복구되고 W_R3와 X_exit가 모두 reachable하다.

B에서는 `status quo 보존`이 Q 전체의 사용상태 동결로 정의되어 X가 T=1까지 M을 확정할 수 없다. W는 똑같이 T=2 복구되어 W_R3를 보존하지만 X_exit는 T=1에 비가역 소실된다.

따라서 W의 복구지연·deadline·시간여유와 W 보호효과가 동일해도, 자동 stay의 보존범위가 제3자의 비가역 deadline과 충돌하면 전체 reachable state-space는 감소할 수 있다. `자동 stay = optionality 증가`는 성립하지 않는다.

## 반례의 약점
이 반례는 공유기반 Q와 X의 대체 불가능한 deadline을 필요로 한다. 자원이 분리되어 있거나 X에게 동등한 대체경로가 있으면 충돌은 사라질 수 있다. 또한 전체 optionality를 단순 선택지 개수로 합산하면 개체 간 권리·피해의 비가환성을 숨긴다. 따라서 후보 메커니즘은 stay 폐지가 아니라, stay가 보존·동결하는 causal scope와 제3자 irreversible deadline을 함께 검사하는 것이다.

## 검증 가능한 예측
동일 state machine에서 W 항소조건을 고정하고 stay scope만 `L 재할당 정지`와 `Q 전체 동결`로 바꾸면 W_R3 reachability는 양쪽에서 유지되지만 X_exit reachability는 후자에서만 0이 된다. X에 deadline 이전 독립 대체기반 Q2를 제공하면 이 차이는 사라져야 한다.

## 최소비용 실험
U31 toy state machine에 X, M, Q, X deadline T=1을 추가한다. W의 복구시간=2, W deadline=3을 고정한다. 조건 A는 narrow stay(L만 동결), 조건 B는 broad stay(Q 전체 동결)로 두고 T=3 이후 `{W_R3, X_exit}`의 reachability vector를 비교한다. 그 뒤 Q2를 추가하여 제3자 경로 소실이 제거되는지 확인한다.

## 판정
- `deadline 전 자동 status-quo stay는 항상 optionality를 개선한다`: **KILL**
- 비가역 deadline 전 임시 보존: **KEEP (제한적 기술자)**
- stay causal scope × 제3자 irreversible deadline × 대체경로 존재 여부: **KEEP (mechanism candidate)**
- `stay를 없애면 더 안전하다`: **KILL**
- 현실 효과크기: **HOLD (empirical)**

## 체크포인트
다음 단일 작업: W와 X의 deadline, stay scope, 대체경로까지 동일하게 고정한 뒤, 누가 stay 비용을 부담하는지와 비용전가의 비대칭만으로 자발적 항소/협력 유인이 붕괴하는 반례 1개를 구성하여 `절차적으로 대칭인 stay는 자발적 공존 유인도 대칭적으로 보존한다`를 공격한다.