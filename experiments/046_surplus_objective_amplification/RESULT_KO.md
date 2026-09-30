# E046 결과 — 잉여-목적 증폭 최소 합성실험
### 2026-09-30

상태: **EXECUTED_SYNTHETIC / NOT EMPIRICAL**

| case | surplus | 최고 목적 | allocation |
|---|---:|---|---|
| same_surplus_capture | 2.0 | capture | capture 2.0 |
| same_surplus_generate | 2.0 | generate | generate 2.0 |
| same_surplus_mutual | 2.0 | mutual | mutual 2.0 |
| more_surplus_capture | 5.0 | capture | capture 5.0 |
| capture_friction | 5.0 | generate | generate 5.0 |

## 관측

1. **동일 surplus=2.0**에서도 score topology만 바꾸자 포획·생성·협력의 세 방향이 모두 가능했다.
2. topology를 capture-high로 고정한 채 surplus를 2.0→5.0으로 늘리자 방향은 유지되고 절대 포획량만 증가했다.
3. surplus=5.0을 그대로 두고 capture score를 낮추자 전량이 generate로 이동했다.

## 반증된 명제

이 최소모형에서 다음은 논리적으로 필연이 아니다.

- “surplus가 많으면 capture한다.”
- “surplus가 많으면 generative해진다.”

## 지지되는 좁은 명제

> **surplus quantity는 실행규모를 제한하고, allocation direction은 목적값/보상지형에 의해 별도로 결정될 수 있다.**

이는 현실에서 실제 목적값이 어떻게 형성되는지 증명하지 않는다.

## E045 수정

E045의 높은-ICM 포획분기는:
`high surplus + capture return dominance`
조건이 있어야 나온다.

따라서 U형 위험은 **conditional branch**로 유지하며 보편형태로 승격하지 않는다.

## 판정

- Capacity–Direction Separation: **TRUE_SUPPORTED IN MINIMAL SYNTHETIC MODEL**
- Power/Surplus Objective Amplification: **HOLD AS MECHANISM HYPOTHESIS**
- Real-world generalization: **UNRESOLVED**
