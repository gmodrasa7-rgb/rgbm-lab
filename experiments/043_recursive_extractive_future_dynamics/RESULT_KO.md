# E043 RESULT — 한글 원본1
### 2026-09-21

## A. 20,000-run ensemble
기본 합성 ensemble:
- open_growth 57.5%
- centralized_growth 26.3%
- mixed 15.0%
- overshoot_collapse 0.8%
- extractive_lockin 0.4%

AI-가속 합성 ensemble:
- centralized_growth 53.8%
- open_growth 22.6%
- mixed 19.0%
- overshoot_collapse 3.1%
- extractive_lockin 1.6%

**해석 제한:** 위 비율은 현실 확률이 아니라 임의의 합성 parameter range와 threshold 아래의 regime 점유율이다.

## B. 민감도
기본 ensemble final G Spearman:
- rho_g ≈ +0.408
- innov_prod ≈ +0.302
- rho_x ≈ -0.311
- deplete ≈ -0.295
- aK ≈ -0.270

log(K/G)에 대한 rho_x ≈ +0.779, aK ≈ +0.387.

AI-가속 final G에서는 rho_g ≈ +0.554가 가장 강한 양의 관계였고, deplete ≈ -0.319, aK ≈ -0.256, rho_x ≈ -0.252.

## C. H 경로의존 scenario
| 시나리오 | final K | final G | final H | final Y | peak Y | min H |
|---|---:|---:|---:|---:|---:|---:|
| open_no_shock | 0.171 | 3.827 | 0.953 | 4.788 | 4.792 | 0.953 |
| open_ai | 0.534 | 5.764 | 0.954 | 10.804 | 10.804 | 0.954 |
| balanced_ai | 3.387 | 6.925 | 0.750 | 11.749 | 11.944 | 0.750 |
| extractive_ai | 0.213 | 0.144 | 0.055 | 0.253 | 4.515 | 0.026 |
| extractive_ai_early_open | 1.183 | 5.899 | 0.942 | 11.017 | 11.017 | 0.914 |
| extractive_ai_late_open | 0.613 | 4.338 | 0.501 | 8.123 | 8.123 | 0.031 |
| predatory_ai | 0.019 | 0.016 | 0.011 | 0.029 | 1.915 | 0.007 |

## D. 가장 중요한 합성발견
1. 기술충격 자체보다 어느 feedback을 더 강화하는지가 결과를 가름.
2. 높은 중앙집중과 높은 생성능력이 공존하는 반례가 존재: 중앙집중 자체는 ELC 충분조건이 아님.
3. 착취적 경로는 peak output을 먼저 만들고 나중에 붕괴할 수 있음.
4. H가 고갈되면 같은 개방개입도 늦게 시행할수록 회복이 느림.
5. 따라서 현재 output만 보면 미래 취약성을 놓칠 수 있음.

## 판정
**KEEP AS SYNTHETIC COUNTEREXAMPLE/BRANCH GENERATOR. 현실 실증 아님.**