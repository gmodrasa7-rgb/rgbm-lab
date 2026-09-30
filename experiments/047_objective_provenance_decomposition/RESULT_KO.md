# E047 결과 — 목적 출처 분해 합성실험
### 2026-09-30

상태: **EXECUTED_SYNTHETIC / IDENTIFICATION COUNTEREXAMPLE / NOT EMPIRICAL**

| case | generate | alternative | winner |
|---|---:|---:|---|
| recursive_return_path | 0.55 | 1.00 | alternative |
| external_reward_path | 0.55 | 1.00 | alternative |
| A_remove_recursive_return | 0.55 | 0.50 | generate |
| B_remove_external_reward | 0.55 | 0.10 | generate |
| internalize_long_horizon | 0.95 | 0.50 | generate |
| increase_alternative_friction | 0.55 | 0.40 | generate |
| increase_intrinsic_generation | 1.15 | 1.00 | generate |
| external_bonus_over_horizon | 0.95 | 1.30 | alternative |

## 핵심 결과

첫 두 조건은 관측행동과 총점이 같지만 원인구성이 다르다.

- A에서는 recursive-return 제거만으로 generate로 전환.
- B에서는 external-reward 제거만으로 generate로 전환.

따라서 이 최소모형에서 동일 관측행동만으로 원인구성을 유일하게 식별할 수 없다.

## 증거경계

숫자는 현실 추정치가 아니다. 가산형 점수는 식별문제를 보여주는 scaffold다.
현실 일반화는 UNRESOLVED.
