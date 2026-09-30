# E050 — 재귀수익 decompounding 비교실험

상태: **EXECUTED_SYNTHETIC / DESIGN-AXIS COMPARISON / NOT EMPIRICAL**

## 질문

이미 A 경로가 충분히 누적된 뒤, 단순히 G 보상을 더 주는 것과 A의 재귀적 수익고리를 약화하는 것은 같은 효과를 내는가?

## 기본상태

E048의 A seed에서 시작.
개입 시작 t=20.
기본 gain_G = gain_A = 0.28.

## 비교개입

1. baseline — 개입 없음.
2. friction — A 직접 friction 증가.
3. G bonus — G base reward 증가.
4. decompound — t=20 이후 gain_A만 0.05로 감소.
5. decompound + G bonus.
6. combined — decompound + 작은 friction + 작은 G bonus.

추가로:
- friction 단독 최소 threshold.
- G bonus 단독 최소 threshold.
- decompound 단독에서 전환 가능한 최대 gain_A를 grid로 찾는다.

숫자는 구조시험용이다.
