# U31 — 반례: 동일한 교정 가역성·독립 항소·최소 복구자원에서도 항소 지연이 비가역 deadline을 넘으면 weakest-node optionality가 갈릴 수 있다

## 원자단위
반례 1개. 주장 유형: 논리/synthetic + mechanism candidate. 현실 경험검증이 아니다.

## 관찰
U30은 오귀속된 weakest node의 교정조치가 가역적이고 독립 항소경로와 최소 복구자원이 보존되는지가 미래 optionality를 바꿀 수 있음을 보였다. 그러나 복구경로가 존재한다는 사실만으로 그 경로가 비가역 사건 전에 완료된다는 것은 보장되지 않는다.

## 가설
교정조치의 가역성, 독립 항소경로, 제재 후 최소 복구자원이 동일하면 weakest-node의 optionality도 동일하다.

## 숨은 가정
항소와 복구는 시간적으로 충분히 빠르거나, 지연 중에도 미래 복구경로를 영구 제거하는 외부 deadline이 발생하지 않는다고 가정한다.

## 경쟁가설
가역성·독립 항소·최소 복구자원이 모두 동일해도 appeal-to-restoration latency가 비가역 deadline의 어느 쪽에 위치하는지에 따라 미래 reachable state-space가 달라질 수 있다.

## 가장 강한 반례
A와 B는 동일한 무고한 weakest node W, 동일한 오귀속, 동일한 가역적 권한정지, 제재 실행자와 독립된 동일 항소기관, 동일한 증거·인증수단·최소 생존자원, 동일한 복구권한과 동일한 외부 deadline T=3을 가진다. T=3에는 W가 사용하던 독립 복구 슬롯 L이 미복구 상태이면 다른 주체에게 영구 재할당되며, 이후 동일한 독립 슬롯을 다시 만들 수 없다고 상태기계 규칙으로 고정한다.

차이는 항소 처리 지연뿐이다. A는 항소 제출부터 권한복원까지 2단위가 걸려 T=2에 복구된다. W는 T=3 전에 L을 재확보하여 R3를 계속 reachable하게 유지한다. B는 동일 절차가 큐 지연 때문에 4단위가 걸린다. 항소는 결국 정확히 인용되고 권한도 T=4에 복원되지만, T=3에 L이 이미 비가역 재할당되어 R3는 unreachable하다.

따라서 복구경로의 존재·독립성·가역성·최소자원 보존만으로 weakest-node optionality를 결정할 수 없다. 복구 완료시간과 비가역 deadline 사이의 시간여유(slack)가 추가 상태변수다.

## 반례의 약점
모든 지연이 위험한 것은 아니다. 비가역 deadline이 없거나 대체 복구경로가 deadline 이후에도 생성 가능하면 같은 지연이 optionality를 제거하지 않는다. 또한 무조건적인 신속처리는 검증 품질 저하나 공격자의 긴급절차 악용을 만들 수 있다. 따라서 후보 메커니즘은 단순한 속도 최대화가 아니라 비가역성에 비례한 검증·복구 시간예산과 deadline 전 임시 보존조치다.

## 검증 가능한 예측
동일한 상태기계에서 appeal-to-restoration latency만 변화시키면 latency < deadline slack인 구간에서는 R3가 유지되고, latency가 비가역 deadline을 넘는 지점에서 R3 도달가능성이 불연속적으로 사라진다. deadline 동안 L의 재할당을 임시 동결하면 이 차이는 사라져야 한다.

## 최소비용 실험
U30 상태기계에 deadline T=3과 복구 슬롯 L을 추가한다. A/B의 모든 조건을 고정하고 항소 처리시간만 각각 2와 4로 설정한다. T=3에서 미복구 L을 영구 재할당한 뒤 다음 라운드의 R3 reachability를 비교한다. 두 번째 조건에서는 T=3 재할당을 appeal 종료까지 임시 동결하여 latency 효과가 사라지는지 검사한다.

## 판정
- 동일 가역성·독립 항소·최소 복구자원 => 동일 weakest-node optionality: **KILL**
- 가역성·독립 항소·최소 복구자원: **KEEP (제한적 기술자)**
- appeal-to-restoration latency, irreversible deadline, deadline slack: **KEEP (mechanism candidate)**
- 항소/복구가 빠를수록 항상 안전: **KILL**
- 현실에서 해당 메커니즘의 효과크기: **HOLD (empirical)**

## 체크포인트
다음 단일 작업: 복구 지연·비가역 deadline·시간여유까지 동일하지만, 항소 심사 중 status-quo를 보존하는 임시 stay가 weakest node 자신이 아니라 제3자의 비가역 피해를 만드는 경우를 구성하여 `deadline 전 자동 stay가 optionality를 항상 개선한다`는 후보 규칙의 strongest counterexample 1개를 검사한다.