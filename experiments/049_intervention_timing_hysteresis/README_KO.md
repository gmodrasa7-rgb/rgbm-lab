# E049 — 개입시점·가역성·hysteresis 최소실험

상태: **EXECUTED_SYNTHETIC / TIMING-SENSITIVITY COUNTEREXAMPLE / NOT EMPIRICAL**

## 질문

같은 동역학에서 이미 한 경로의 stock이 누적된 뒤에는 같은 개입이 더 약해지는가?

## 기본상태

E048과 같은 모형에서 A seed(H0=0, K0=0.01)로 시작한다.

## 실험 A — 영구개입의 시작시점

개입 후:
- G base bonus +0.20
- A friction +f
- 나머지 파라미터 동일

각 시작시점에서 최종 G allocation >0.90을 만드는 최소 f를 0.05 간격으로 찾는다.

## 실험 B — 일시개입

- G bonus +0.20
- A friction +1.00
- 개입 후 원래 보상지형으로 복귀

시작시점과 지속기간을 바꿔 intervention 종료 뒤에도 새 경로가 유지되는지 본다.

숫자는 구조시험용이다.
