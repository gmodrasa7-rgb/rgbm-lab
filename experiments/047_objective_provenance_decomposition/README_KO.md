# E047 — 목적 출처 분해 합성실험

상태: **EXECUTED_SYNTHETIC / IDENTIFICATION COUNTEREXAMPLE / NOT EMPIRICAL**

## 질문

같은 관측행동이 같은 목적 출처를 뜻하는가?

## 기본 generate score

- immediate: 0.20
- intrinsic: 0.45
- risk: -0.10
- total: 0.55

## 동일 최종행동을 만드는 두 경로

A:
- immediate 0.60
- recursive return 0.50
- friction -0.10
- total 1.00

B:
- immediate 0.20
- external evaluation reward 0.90
- friction -0.10
- total 1.00

둘 다 같은 행동을 선택하지만 provenance는 다르다.

## 개입

- A에서 recursive return 제거.
- B에서 external evaluation reward 제거.
- long-horizon option cost/value 추가.
- 해당 행동의 friction 증가.
- generate intrinsic value 증가.
- long-horizon 반영 상태에서 외부 bonus 추가.

결과는 `RESULT_KO.md`.
