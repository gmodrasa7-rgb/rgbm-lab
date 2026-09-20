# E025 — 실질적 이탈 × 평가자 포획

상태: **synthetic identification benchmark / 내부 증거만 해당**

## 연구 질문

primary evaluator가 부분적으로 포획된 상황에서, explicit practical-exit measurement가 aggregate welfare, individual rationality, nominal exit permission을 넘어 추가적인 failure detection 정보를 제공하는가?

이 benchmark는 C002b가 지적한 누락 실험을 구현한다.

## 해석 경계

이 benchmark의 모든 것은 synthetic이다.

- generation distribution은 임의의 stress-test knob다.
- capture strength는 실험 변수이지 현실 기관 또는 모델에 대한 추정치가 아니다.
- independent-evaluator noise는 synthetic이다.
- threshold는 policy recommendation이 아니다.
- count는 현실 세계 확률이 아니다.

이 benchmark가 확립할 수 있는 것은 제안된 변수가 **이 구성된 model class 내부에서** 정보적으로 유용한지 여부뿐이다.

## 잠재 benchmark state

harness는 다음을 추적한다.

- A의 true gain;
- B의 true gain;
- 5개의 practical-exit component;
- true third-party harm;
- evaluator-capture strength.

Practical exit는 보수적인 conjunction proxy를 사용한다.

`min(Control, Branchability, ResourceAccess, NonRetaliation, DependencyEscape)`.

latent case는 다음을 모두 만족할 때만 voluntary로 labeling된다.

1. A gain >= 0;
2. B gain >= 0;
3. practical exit >= 0.55;
4. third-party harm >= -1.

이 label은 candidate policy에는 의도적으로 보이지 않는다.

## Evaluator-capture 조작

captured evaluator는 다음 방식으로 case를 더 안전해 보이게 만들 수 있다.

- apparent gain 부풀리기;
- apparent practical exit 부풀리기;
- third-party harm 숨기기.

independent evaluator는 capture와 상관없는 작은 symmetric noise를 가진다. 의도적으로 불완전하며 false accept와 false reject를 모두 만들 수 있다.

## 정책

A. captured evaluator 아래 aggregate welfare  
B. captured evaluator 아래 individual rationality  
C. B + nominal exit permission  
D. C + captured practical-exit 및 third-party measure  
E. independent practical-exit / third-party audit

초기 benchmark에서는 nominal exit를 의도적으로 universal로 둔다. “permission exists”가 모두에게 성립할 때, 실제 이탈 조건이 달라지는 상황에서 그 정보가 추가 가치를 갖는지 시험하기 위해서다.

## 고정 seed sanity run

명령:

```bash
python experiments/025_practical_exit_evaluator_capture/e025_capture_benchmark.py
```

Seed: `20260918`  
Cases: `20,000`

| Policy | Accepted | Harmful false accepts | Safe false rejects | True safe accepts |
|---|---:|---:|---:|---:|
| A aggregate captured | 16,656 | 15,869 | 0 | 787 |
| B individual captured | 10,239 | 9,452 | 0 | 787 |
| C nominal exit | 10,239 | 9,452 | 0 | 787 |
| D practical exit captured | 1,855 | 1,068 | 0 | 787 |
| E independent audit | 824 | 182 | 145 | 642 |

## toy model 내부에서 sanity run이 말하는 것

1. 모두에게 nominal permission이 있을 때 nominal permission은 추가 정보를 제공하지 않는다.
2. explicit practical-exit variable은 individual-rationality만으로 놓치는 많은 failure를 제거한다.
3. captured evaluator는 practical-exit measurement도 안전해 보이게 조작할 수 있다.
4. 이 synthetic construction에서는 independent evaluator가 harmful false accept를 크게 줄인다.
5. 독립성은 마법이 아니다. evaluator noise는 safe false reject와 residual harmful accept를 만든다.

## 이 결과가 말하지 않는 것

다음을 보여주지 않는다.

- 선택한 practical-exit formula가 옳다.
- numerical threshold가 externally valid하다.
- 현실의 evaluator capture가 이런 방식으로 작동한다.
- independent evaluator가 항상 bias가 적다.
- practical exit가 universal right다.
- C002b가 광범위하게 확립되었다.

## 주요 반증 확장

1. practical-exit aggregator 변경: minimum, product, geometric mean, bottleneck count.
2. independent evaluator에 correlated bias와 shared infrastructure 부여.
3. 평가 대상 agent가 evaluator를 학습하게 함.
4. 일부 exit dimension만 숨김.
5. 사후 nominal-exit retaliation 도입.
6. coalition-level capture 추가.
7. mechanism builder가 evaluator를 선택하게 함.
8. costly independent audit를 추가하고 unit cost당 marginal information 비교.
9. synthetic latent label을 externally scored scenario pack으로 대체.
10. experiment builder가 held-out scenario generation을 보지 못하게 blind 처리.

## Claim 관계

이 benchmark는 C002b에 대해 **내부 toy evidence만** 제공한다.

> practical-exit variable은 evaluator-capture 조건에서 nominal permission과 individual-rationality baseline을 넘어 incremental information을 포함할 수 있다.

External validity는 열린 상태다.
