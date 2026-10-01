# 역할반전 대칭성 ≠ 인센티브 안정성 — 원자 반례 v0.1

날짜: 2026-10-01
트랙: D — power reversal / role symmetry
claim type: logical + mechanism hypothesis
상태: UNRESOLVED
관련 중심 claim: C024

## 관찰
C024는 power-reversal consistency를 공존 안정성의 필수 검증축으로 둔다. 그러나 역할을 바꿨을 때 같은 규칙·평가가 적용된다는 사실과, 각 권력상태에서 강한 행위자가 실제로 공존을 선택할 유인이 있다는 사실은 논리적으로 동일하지 않다.

## 원자 반례
두 행위자 A,B가 있고 매 시점 강자에게 다음 보상이 주어진다고 하자.

- 공존: 강자 5, 약자 4
- 포획: 강자 7, 약자 0

A가 강자일 때도, B가 강자일 때도 동일한 payoff와 동일한 평가규칙을 적용하면 이 체계는 완전한 role symmetry를 가진다. 그러나 어느 쪽이 강자가 되어도 포획이 강자의 우월전략이다.

따라서:

`Power-Reversal Symmetry PASS`는 `Voluntary-Coexistence Incentive Stability PASS`의 충분조건이 아니다.

## 숨은 가정
역할반전 검사가 공존 안정성을 직접 지지하려면 최소한 '역할 교환 후 규칙의 대칭성'뿐 아니라 각 권력상태에서 unilateral predation의 순이득이 공존보다 크지 않은지를 별도로 측정해야 한다.

## 경쟁가설
역할반전 검사는 애초에 공정성/대칭성 검사일 뿐 인센티브 안정성 검사가 아니므로, 기존 C024가 두 개념을 독립 축으로 이미 취급한다면 중심 claim 수정은 필요 없다.

## 검증가능 예측
동일한 role-symmetry score를 갖는 환경들을 구성해도 강자의 `DefectionGain = U(predation)-U(coexistence)` 부호는 서로 달라질 수 있다.

## 최소비용 test
2×2 toy matrix:
1. symmetric + DefectionGain>0
2. symmetric + DefectionGain≤0
3. asymmetric + DefectionGain>0
4. asymmetric + DefectionGain≤0

role-reversal metric과 incentive-stability metric이 독립적으로 변할 수 있는지 확인한다. 이는 논리적 분리 확인용이며 현실 경험증거로 승격하지 않는다.

## 판정
**KEEP as counterexample / C024는 현재 MODIFY 불필요.**

C024가 이미 `power-reversal consistency`와 `strong-side incentive`를 별도 required stability dimensions로 둔 것은 이 반례와 정합적이다. 다만 향후 실험에서 role-reversal PASS를 strong-side incentive의 대리변수로 사용하면 안 된다.

## KILL 조건
모든 허용 가능한 payoff 구조에서 role symmetry가 수학적으로 DefectionGain≤0을 함의한다는 추가 제약이 증명되면 이 반례의 일반성이 사라진다. 현재 그런 제약은 정본 claim에 없다.

## 다음 단일 체크포인트
실제 multi-agent/정치경제/플랫폼 사례에서 '절차·역할 대칭성은 유지되지만 강자의 포획 유인은 남는' 경험적 사례 1개를 찾아 이 논리적 분리가 현실 메커니즘에서도 유효한지 공격한다.
