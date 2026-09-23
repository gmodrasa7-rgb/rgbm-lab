# U22 — 동일 실패구조에서도 재구성 가능성이 optionality를 가르는 반례

## 원자단위
반례 1개. Claim type: logical/synthetic + mechanism candidate. 현실 경험검증이 아니다.

## 관찰
U21까지의 결과는 복수 집행경로의 개수나 정상상태 기능만으로는 충분하지 않고, 공통원인 의존성과 최소 절단집합을 보존해야 함을 보였다.

## 가설
공통원인 의존성과 최소 절단집합까지 동일하면 deep-time recovery optionality도 동일하다.

## 숨은 가정
실패 후 남은 구성요소를 새로운 경로로 재결합할 능력은 두 시스템에서 동일하다고 암묵적으로 가정한다.

## 경쟁가설
정적 실패구조가 같아도 실패 후 재구성 가능한 상태공간과 재구성 시간이 다르면 실효 optionality가 달라진다.

## 가장 강한 반례
A와 B는 정상상태에서 G1/G2 두 집행경로, 동일 공통 필수 구성요소 C, 동일 최소 절단집합 {C}, 동일 자원·권한·deadline을 가진다. t=2에 C가 실패한다. 두 시스템 모두 C 자체를 deadline 전에 복구할 수 없다. 그러나 A는 남아 있는 구성요소 X,Y를 C를 우회하는 G3=X→Y로 t=3까지 재구성할 수 있고, G3를 통해 t=5에 복구 행동을 끝낸다. B는 동일한 X,Y를 보유하지만 인터페이스/정책이 고정되어 G3를 구성할 수 없어 deadline t=6 전에 실행경로를 회복하지 못한다. 정적 공통원인 의존성과 사전 최소 절단집합은 같지만 실패 후 도달 가능한 경로 집합이 다르다.

## 반례의 약점
G3가 사전에 허용된 재구성 규칙인지, 실패 후 새로 발명된 경로인지에 따라 요구되는 능력이 달라진다. 현실 시스템에서 재구성은 추가 공격면·오구성 위험을 만들 수 있으므로 '재구성 가능성이 클수록 항상 좋다'는 결론은 나오지 않는다.

## 검증 가능한 예측
동일한 사전 dependency graph와 cut set을 가진 두 synthetic 시스템에서 failure 이후 허용되는 graph-rewrite 규칙만 다르게 하면 deadline 내 recovery 성공 여부가 달라질 수 있다.

## 최소비용 실험
작은 directed graph 두 개에 동일 failure를 주고, A에만 제한된 graph-rewrite rule을 허용한다. deadline-constrained reachability를 계산해 복구상태 도달 여부를 비교한다.

## 판정
- 동일 common-cause 구조 + 동일 사전 최소 절단집합 ⇒ 동일 optionality: **KILL**
- 정적 dependency/cut-set 기술: **KEEP (제한적 기술자)**
- 실패 후 reachable reconfiguration state-space + reconfiguration latency: **KEEP (mechanism candidate)**
- 재구성 가능성 증가 ⇒ 항상 더 안전함: **KILL**
- 현실 시스템에서의 효과크기: **HOLD (empirical)**

## 체크포인트
다음 단일 작업: 재구성 가능성과 재구성 시간까지 동일하지만, 재구성 과정의 가역성/실패 시 원상복구 가능성 차이만으로 optionality가 갈리는 반례 1개.
