# E050 결과 — 재귀수익 decompounding
### 2026-09-30

상태: **EXECUTED_SYNTHETIC / NOT EMPIRICAL**

개입은 t=20부터 적용했다.

| case | 최종 G allocation | 최종 A allocation | 해석 |
|---|---:|---:|---|
| baseline | ~0 | ~1 | 기존 A 경로 유지 |
| A friction +2.0 | ~1 | ~0 | G로 전환 |
| G bonus +1.0 | ~0 | ~1 | 전환 실패 |
| gain_A 0.28→0.05 | ~1 | ~0 | G로 전환 |
| decompound + G bonus 0.2 | ~1 | ~0 | G로 전환 |
| decompound + friction 0.5 + G bonus 0.2 | ~1 | ~0 | G로 전환 |

## grid threshold

이 파라미터화에서:
- friction 단독 최소값: 1.80
- G bonus 단독 최소값: 1.80
- decompound 단독으로 최종 G allocation >0.90을 유지하는 gain_A 상한: 약 0.08

## 해석

누적된 A stock이 큰 상태에서는 G에 +1.0 보상을 더해도 기존 경로가 유지됐다.
반면 A stock이 다음 A score를 키우는 계수 자체를 0.28→0.05로 낮추자 방향이 전환됐다.

이 결과가 지지하는 것은 좁다.

> **이미 재귀적 이점이 누적된 시스템에서는 현재 보상만 조정하는 것과 feedback compounding을 약화하는 것이 동등하지 않을 수 있다.**

## 강한 제한

- 이 숫자와 threshold는 임의 파라미터의 결과다.
- gain_A 감소가 현실에서 무엇에 해당하는지는 별도 식별해야 한다.
- 법·조직·AI 설계에 특정 개입을 자동 권고하지 않는다.
- 현실에서는 decompounding이 생산성·복구·협력까지 함께 훼손하는 부작용도 측정해야 한다.
