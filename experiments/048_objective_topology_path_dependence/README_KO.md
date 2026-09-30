# E048 — 목적지형 자기강화·경로의존 최소실험

상태: **EXECUTED_SYNTHETIC / MULTIPLE-BASIN COUNTEREXAMPLE / NOT EMPIRICAL**

## 질문

대칭적인 두 행동경로가 있을 때 아주 작은 초기차이가 장기적으로 사라지는가, 아니면 반복 feedback으로 확대될 수 있는가?

## 최소모형

- G stock: H
- A stock: K
- score_G = 0.5 + 0.28H
- score_A = 0.5 + 0.28K
- 선택비율: score 차이에 대한 softmax/logistic, beta=5
- stock decay: rho=0.92
- 각 시점 선택비율을 해당 stock에 더함
- 80 period

초기조건만 바꾼다.

1. G seed: H0=0.01, K0=0
2. A seed: H0=0, K0=0.01
3. exact tie: H0=K0=0

숫자는 현실 추정치가 아니다.
