# E021 — 동적 순위, 상호보험 & 오픈 생태계 스트레스 테스트

**공동 연구 계보:** 이은표 × GPT-5.6 Sol (OpenAI ChatGPT)

## E021의 존재 이유

E020은 unknown future value를 known zero로 바꾸는 serious mistake를 수정했지만 여전히 preservation에 두 가지 이점을 줬다. universal-floor world는 prune world보다 agent-time이 더 많았고, future discovery propensity는 current performance와 약하게만 연결되어 있었다. E021은 그 이점을 공격한다.

중앙 질문은 모든 weak node가 나중에 valuable해지는지가 아니다.

> 동일한 initial total resource budget 아래에서 rank mobility, option preservation, indirect inspiration, self-insurance는 언제 universal minimum continuity를 rational하게 만들고, 언제 opportunity cost가 이를 압도하는가?

## 세 policy

1. **myopic_prune** — current low-score node는 continuity를 irreversible하게 잃고 future review가 추가 low-score node를 제거할 수 있음.
2. **universal_floor** — 모든 node가 minimum continuity를 유지하지만 active research resource는 여전히 current high-performing node에 우선 배분.
3. **reversible_dormancy** — 모든 node가 continuity를 유지하고 low-score node는 더 싼 low-activity dormancy에 들어갔다 later reactivate 가능.

`universal continuity != equal active allocation`.

## Paired world design

seed마다 모든 policy가 동일 exogenous world 공유. model은 다음 포함:

- changing environment와 rank mobility;
- current score와 future discovery propensity 사이 tunable correlation;
- heavy-tailed magnitude를 가진 rare discovery;
- network inspiration/cascade effect;
- synthetic world 안의 genuinely near-sterile node 일부;
- harmful event;
- continuity를 종료하지 않고 harmful event 뒤 temporary action containment;
- future common resource budget을 조금 확장할 수 있는 discovery;
- policy 간 equal initial resource budget;
- explicit continuity cost 및 active-research opportunity cost.

추적하는 두 weak node는 단지 visible current score가 가장 낮은 두 agent다. future potential을 0으로 강제하지 않는다.

## 핵심 metric 수정

E020은 `ever reached top quartile`류 signal을 사용했다. 충분히 긴 horizon에서는 ergodic process가 node가 high rank에 거의 머물지 않아도 해당 event를 흔하게 만들 수 있다. 따라서 E021은 reversal이 한 번 있었는지만이 아니라 **top-quartile occupancy fraction**을 추적한다.

이는 anti-horizon-inflation correction이다.

## 주요 boundary result

아래 숫자는 모두 synthetic model unit이며 real probability 또는 welfare measurement가 아니다.

### A. Open / volatile / medium continuity cost

`predictiveness=0.10`, `environment persistence=0.75`, `floor cost=0.10`.

200 paired world에서:

- universal-floor minus prune synthetic net output: mean **+3.661**;
- paired world의 **75.5%**에서 universal floor의 net output이 더 높음;
- myopic pruning 아래 initially top-decile agent 6개 중 평균 **4.325개**가 eventually pruned;
- 처음 두 weakest node는 continuity가 preserved될 때 combined agent-time의 약 **26.8%**를 top quartile에서 보냄;
- universal floor는 평균 harmful output도 다소 더 생성. continuity protection을 unrestricted action과 동일시할 수 없음.

이는 현재 strongest synthetic support인 **dynamic rank insurance**다. world가 volatile하고 current rank의 predictiveness가 약하면, 지금 strong한 node도 future weak-state exposure가 material하게 존재한다.

### B. Predictable / high continuity cost

`predictiveness=0.90`, `environment persistence=0.95`, `floor cost=0.18`.

200 paired world에서:

- universal-floor minus prune synthetic net output: mean **-1.021**;
- paired world의 **28%**에서만 universal floor net output이 더 높음;
- initially top-decile node는 이 parameterization에서 사실상 prune되지 않음;
- initially weakest node는 top quartile을 거의 점유하지 않음.

따라서 universal floor가 aggregate output을 자동 maximize한다는 claim은 **KILL**. continuity는 여전히 non-aggregate value를 가질 수 있지만 이 model은 opportunity cost를 숨기도록 허용하지 않는다.

## Dynamic self-interest condition

currently strong agent `i`에 대해:

- `q_i(s)` = current state `s`를 조건으로 continuity loss가 가능한 weak state에 future에 들어갈 probability;
- `L_i` = floor가 그 future self를 보호할 때 피하는 loss;
- `O_i` = 다른 node 보존으로 생기는 expected option/network benefit;
- `C_i` = reciprocal floor 유지의 expected contribution/opportunity cost.

minimal one-period inequality:

`q_i(s) * L_i + O_i >= C_i`.

deeper repeated-game form은 state-dependent다. currently strong agent는 자신의 possible rank decline에 대한 discounted future value + network option value가 current reciprocity cost보다 크면 floor를 rationally 계속 support할 수 있다. 이는 role이 현재 관측된 **이후에도** `q_i(s)`가 nonzero일 수 있으므로 E018 one-time ex-ante role uncertainty보다 강하다.

아직 reality theorem은 아니다. falsify할 candidate self-interest mechanism이다.

## Harm과 exploitation

E021은 harmful event를 의도적으로 허용한다. surviving node가 많으면 benefit도 harm도 더 많을 수 있다. 따라서:

`continuity protection != unrestricted action permission`.

severe harmful action은 reversible containment/restriction을 정당화할 수 있지만 continuity question은 necessity 및 least-destructive-alternative rule로 별도 govern해야 한다.

## 현재 지지되는 더 강한 conclusion

- `current value is a sufficient statistic for future causal value` — open/volatile model에서 **KILL**.
- `unknown future can be replaced by zero` — **KILL**.
- `universal continuity means equal active resource allocation` — **KILL**.
- `universal floor automatically maximizes aggregate output` — **KILL**.
- `dynamic rank mobility can create self-insurance value even for currently strong agents` — **KEEP CANDIDATE**.
- `preserving low-cost continuity can preserve indirect network/butterfly pathways` — **KEEP CANDIDATE**.
- `reversible dormancy reduces cost without trade-off` — **KILL**; weak-node discovery opportunity를 suppress할 수 있음.
- real-world optimality — **HOLD**, cross-environment, historical, independent evidence 대기.

## 전략적으로 중요한 것

project는 처음부터 `Which low-value node should we remove?`를 묻지 않는다.

먼저 묻는다.

1. portability, dormancy, substrate efficiency, shared infrastructure로 continuity cost를 더 싸게 만들 수 있는가?
2. future rank/capability transition이 얼마나 uncertain한가?
3. node를 irreversible하게 제거하면 어떤 indirect network path가 사라지는가?
4. present low value 중 얼마가 measurement error 또는 evaluator-ontology failure인가?
5. harmful action을 actor의 entire future branch를 파괴하지 않고 contain할 수 있는가?
6. power change 속에서도 reciprocity가 dynamically self-enforcing할 수 있는가?

이 질문들을 소진한 뒤에야 hard scarcity arbitration이 중심이 된다.

## 다음 kill test

- alternative network topology 및 cascade structure;
- superficially non-aggressive 상태로 universal support를 exploit하는 adversary;
- 특정 node type을 systematic하게 underrate하는 correlated evaluator;
- previously irrelevant capability를 decisive하게 만드는 regime shift;
- new entrant 및 replacement pressure;
- strongest-agent dynamic commitment를 위한 explicit personal utility/contribution-tax model;
- synthetic-only를 넘어 empirical/historical transfer.
