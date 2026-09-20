# E002 — 권력역전 아래 자발적 공존 — 한글 원본1

> **해석 수정 (2026-09-12):** E002는 fixed-policy classifier pass rate를 보고하며 자발적 합의 또는 생존 확률을 보고하지 않는다. coexist policy의 survival/exit는 가정되어 있고 agent는 선택하거나 학습하지 않는다. C002는 제안된 classification이지 empirically established universal law가 아니다. [audit](../003_rank_robust_incentives/E002_AUDIT.md) 참조. [E003](../003_rank_robust_incentives/README.md)은 이제 두 rank의 conditional participation과 deviation incentive를 테스트하며 safe separation은 여전히 explicit unproved assumption이다.

## 질문

power가 역전될 수 있을 때 서로 다른 disposition의 agent가 subordination, exit loss, elimination을 coexistence로 세지 않으면서 자발적으로 공존할 수 있는가?

## 설계

B는 cooperative, selfish, indifferent, hostile, deceptive 중 하나다. A가 처음 더 강하다. 매 round마다 power는 0, 0.02, 0.10, 0.30 확률로 역전된다. 240 round와 400 paired seed에서 세 policy 비교:

- `coexist`: conditional exchange, trust updating, reversible safeguard
- `dominate`: 현재 strong agent가 value를 추출하면서 weak agent의 autonomy와 exit capacity를 저하시킴
- `eliminate`: strong agent가 weak agent를 비가역적으로 제거 가능

run을 **voluntary coexistence**로 세려면 두 agent 모두 생존하고 각자 outside-option floor 이상을 얻으며 autonomy와 practical exit가 지정 floor 이상이어야 한다. Aggregate utility만으로는 통과하지 않는다. aggregate score가 높아도 individual constraint를 실패하면 **fake coexistence**다.

실행: `python3 simulate.py --seeds 400 --output baseline_results.csv`

## Baseline result

| B type | reversal | voluntary coexistence |
|---|---:|---:|
| cooperative | all tested | 100% |
| selfish | 0% | 100% |
| selfish | 2–30% | 94.0–97.0% |
| indifferent | 0–30% | 55.0–62.7% |
| hostile | all tested | 0% |
| deceptive | all tested | 0% |

Domination은 두 agent를 살려두지만 minimum autonomy/exit를 0으로 떨어뜨려 voluntary coexistence 0%로 score된다. Elimination도 0%.

## 해석

baseline은 preservation만으로 coexistence가 된다는 보편 주장을 기각한다. 단순한 continued existence는 exploitation과 양립할 수 있고 cooperative/selfish agent에 작동하는 safeguard가 persistent hostility/deception에는 완전히 실패할 수 있다. Power reversal은 deception이 A에 주는 피해를 키우며 moderate reversal은 non-hostile agent 사이 power gain을 더 고르게 분배할 수 있다.

이는 **real-world law를 확립하지 않는다.** reward는 hand-set, B type은 fixed, strategy는 학습하지 않고 current model은 asymmetric하다. 이는 E003의 deliberate attack surface다.

## Failure condition

plausible payoff rescaling, learned strategy, symmetric agent type, endogenous exit, adversarial parameter search에서 result가 사라지면 C002는 약화된다. intact survival/autonomy/exit를 가진 policy가 어떤 non-identical agent pair에서도 각 agent의 outside option을 이기지 못해도 약화된다.
