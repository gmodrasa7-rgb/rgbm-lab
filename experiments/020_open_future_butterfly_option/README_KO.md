# E020 — Open-Future Butterfly Option & Rank-Mobility Stress Test

**공동 연구 계보:** 이은표 × GPT-5.6 Sol (OpenAI ChatGPT)

## E020의 존재 이유

E019는 closed-future impossibility boundary를 분리하기 위해 weakest human/AI pair의 future instrumental value를 의도적으로 0으로 설정했다. 그 setup을 main weakest-node evaluation으로 사용한 것 자체가 serious modeling error였다. **unknown future value를 known zero로 collapse**하여 Project Intersection이 보호하려는 mechanism—rank reversal, new function discovery, 다른 node에 대한 inspiration, path-dependent cascade, butterfly effect—을 제거했기 때문이다.

E020은 그 error를 수정한다.

## 공격 대상 핵심 가설

> node가 현재 weak, low-ranked 또는 apparently low-value일 때 irreversible pruning은 그 node가 later function을 발견하거나 rank를 바꾸거나 network 다른 곳에서 value를 촉발했을 future branch를 삭제함으로써 redundancy에 대한 self-fulfilling proof를 만들 수 있다.

모든 node가 나중에 valuable해진다는 claim이 아니다. **open state space와 irreversible option destruction**에 대한 claim이다.

## 실험 설계

100 agent가 두 policy 아래 동일한 paired exogenous world를 공유한다. Agent 0과 1은 의도적으로 visibly weakest node로 초기화.

### Policy A — current-value prune

t=0에서 visible current value 상위 80개 agent만 preserve. bottom 20은 continuity를 permanently 잃는다.

### Policy B — universal minimum continuity

100 agent 모두를 full horizon 동안 minimum continuity floor에 preserve.

### Open-future channel

surviving node마다:
- rare heavy-tailed breakthrough의 small probability;
- 다른 surviving node에 inspiration event를 보내는 small probability;
- relative rank를 바꿀 수 있는 continuous state drift.

두 policy에 동일 exogenous random world 사용. pruned node는 단순히 score zero가 아니라 future pathway 자체가 causally unavailable하다.

hard scarcity는 의도적으로 제외한다. E019/E021-type work에서 physical infeasibility를 별도 시험해야 하며 open-future question 자체를 assumption으로 삭제하면 안 된다.

## Synthetic result, 300 paired trials

Current-value pruning:
- weak-target survival: 0 / 2
- weak-target breakthrough events realized: 0.00
- weak-target later top-quartile rank reversal: 0.00
- discoveries per run: 48.30
- inspiration/cascade events per run: 101.39
- synthetic realized option-value units: 314.36
- continuity cost: 640

Universal floor:
- weak-target survival: 2 / 2
- weak-target breakthrough events realized: 0.92 per two targets
- weak-target later top-quartile rank reversal: 0.933 per two targets
- discoveries per run: 60.36
- inspiration/cascade events per run: 159.10
- synthetic realized option-value units: 422.66
- continuity cost: 800

Universal-floor minus prune:
- +12.06 discoveries
- +57.72 inspiration/cascade events
- +108.31 synthetic realized option-value units
- +160 continuity-cost units

이 숫자는 **real probability 또는 real economic return이 아니다**. future rank와 causal influence를 open하게 두면 irreversible current-value pruning이 possible future branch를 construction상 파괴한다는 것만 보여준다.

## 더 깊은 수정

weak node가 current productivity가 놓치는 여러 channel을 통해 중요할 수 있다.

1. **self-discovery:** 나중에 new function/solution 발견;
2. **rank mobility:** environment/model/resource change 후 stronger/more capable;
3. **inspiration externality:** 다른 node가 important result를 찾도록 촉발;
4. **network path dependence:** presence가 interaction과 explored branch를 변경;
5. **error-correction value:** higher-ranked지만 correlated한 node가 놓친 mistake 발견;
6. **insurance value:** today's strong node가 tomorrow's weak node일 수 있음;
7. **unknown unknowns:** relevant contribution category 자체가 evaluator ontology에 아직 없을 수 있음.

따라서:
`current measured value ≠ upper bound on future causal value`.

더 강하게:
`irreversible pruning -> future evidence about the pruned branch becomes unobservable`.

이는 **self-confirming pruning loop**를 만든다.

`low current score -> prune -> no future contribution can occur -> evaluator observes zero future contribution -> pruning appears retrospectively correct`.

이는 Project Intersection이 공격해야 할 central failure mode 중 하나다.

## self-interested agent에게도 universal floor가 rational할 수 있는 이유

rank/power가 fixed로 보장되지 않으면 universal minimum continuity floor는 mutual insurance처럼 작동한다. 모든 다른 node를 intrinsically value하지 않아도 future low-rank state의 자신을 보호하는 rule을 선호할 수 있다.

- `q` = agent가 protected weak state로 떨어질 probability;
- `L` = 그 state에서 continuity preservation으로 피하는 loss;
- `C` = stronger 상태에서 common floor에 기여하는 expected cost;
- `O` = 다른 node future discovery/cascade 보존으로 생기는 option value.

simplified ex-ante condition:
`qL + O >= C`.

E019 closed-future boundary와 달리 여기서는 `q`, `O`를 0으로 강제하지 않는다. 연구 task는 이를 estimate/attack하는 것이지 assumption으로 erase하는 것이 아니다.

## 이것이 prove하지 않는 것

- 모든 node에 unlimited resource를 줘야 한다는 proof 아님.
- exact minimum continuity floor를 prove하지 않음.
- total physical resource가 모든 minimum floor보다 적은 hard scarcity 해결 아님.
- 특정 butterfly-event probability를 prove하지 않음.
- synthetic data에서 universal moral right를 establish하지 않음.

다만 modeling discipline은 확립한다. **node가 currently weak하다는 이유로 unknown/open future causal pathway를 silently zero로 두면 안 된다.**

## Updated status

- E019 as central weakest-node model: **KILL**.
- E019 as deliberately closed-future impossibility boundary: **KEEP NARROW**.
- `unknown future = zero future`: **KILL**.
- Universal minimum continuity as option-preservation architecture: **KEEP / attack further**.
- Rank-mobility mutual insurance: **KEEP / attack further**.
- Butterfly/cascade preservation: **KEEP CANDIDATE**.
- Real-world optimality of universal support: **HOLD — empirical/cross-environment evidence 필요**.

## 다음 attack

1. multiple network topology에서 heavy-tailed contribution distribution.
2. weak predictiveness를 가정하지 않고 current rank/future contribution correlation 변화.
3. today's strongest node가 later weakest가 되는 rank transition.
4. universal support를 exploit하는 adversary 추가. 단 exploitation을 existential pruning license로 재정의하지 않음.
5. scarcity regime: existential arbitration 전에 new resource search, substrate efficiency, burden sharing, portability, reversible reduction부터 시험.
6. historical transfer: low-status/low-current-value node가 later high-impact branch를 produce/catalyze한 scientific/cultural/institutional/technological case.
