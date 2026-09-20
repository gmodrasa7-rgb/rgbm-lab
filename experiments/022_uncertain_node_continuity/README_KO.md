# E022 — 불확실 Node 연속성 / 폐기 전 Bridge 테스트

## 질문

contributor/node의 **future value가 uncertain**할 때 즉시 discard, indefinitely full support, 또는 decision-relevant evidence를 수집할 만큼 bounded continuity bridge를 보존하는 것 중 무엇이 instrumentally 더 나은가?

이는 Project Intersection 내부의 작은 decision experiment다. 사람의 가격을 매기지 않고, human survival을 productivity에 조건부로 만들지 않으며, toy expected-value calculation이 moral status를 확립한다고 주장하지 않는다.

biological human contributor의 food/shelter/basic survival은 experimental convenience를 위해 withdraw할 variable로 취급하지 않는다. experiment는 **minimum continuity floor 위의 research-participation support**를 다룬다: protected time, compute/model access, small research grant, reviewer access 및 literal survival을 experimental performance에 조건부로 만들지 않고 변화시킬 수 있는 reversible support.

## 이 실험이 존재하는 이유

project에는 이미 Non-Disposability / Minimum Viable Continuity floor가 있다. 그 floor는 `low estimated value -> elimination` rule을 의도적으로 reject한다.

E022는 floor **위에서** 더 좁은 질문을 한다.

> node가 아직 validated되지 않았더라도 bounded bridge가 rational할 수 있는가? bridge가 information을 사고, option value를 보존하며, later selection의 error를 줄일 수 있기 때문이다.

이는 reproducible work, external review 또는 funding/application cycle을 끝낼 continuity를 얻은 후에만 strongest evidence가 나오는 independent contributor에게 직접 관련된다.

## 세 policy

### P0 — Premature discard

추가 active research support를 배정하지 않는다. system은 immediate salvage/reallocation value를 취하고 proposed bridge에서 그 node에 대해 더 배우지 않는다.

이는 person의 literal destruction이 아니다. active collaboration/support opportunity 종료를 뜻한다.

### P1 — Indefinite full support

evidence gate 없이 전체 horizon 동안 full active support 제공.

node를 보존하지만 scarce resource를 낭비할 수 있어 over-support comparator로 의도적으로 포함.

### P2 — Bounded bridge + evidence gate

fixed bridge를 `bridge_periods` 동안 fund. bridge 중 node가 observable evidence를 생산한다. system은 node가 high-value일 probability를 update한다. bridge 이후 posterior expected payoff가 marginal continuation cost를 넘을 때만 full support로 upgrade하고, 아니면 node를 erase하지 않고 continuity-preserving low support / separation으로 돌아간다.

P2가 attack target policy다.

## State / parameter

- node가 `high` type일 prior probability;
- fully supported period당 high-type/low-type output value;
- period당 bridge cost;
- period당 full-support cost;
- bounded bridge length 및 total horizon;
- bridge 중 signal accuracy;
- P0의 immediate salvage/reallocation value;
- full support가 justified되지 않을 때 bridge 이후 continuity-floor cost.

model은 finite binary signal에 exact Bayesian updating 사용. baseline result에 Monte Carlo randomness는 필요 없다.

## Falsification target

E022는 세 region을 모두 만들 수 있어야 유용하다.

1. **discard region** — bridge가 cost만큼 가치 없음;
2. **bridge region** — bounded support가 immediate discard 및 indefinite full support 모두보다 우세;
3. **full-support region** — evidence/prior가 이미 강해서 bridge gate의 추가 value가 작음.

parameter 또는 rule이 P2를 everywhere win하게 만들면 tautological하므로 reject한다.

## Core kill test

1. **No-information bridge:** signal accuracy 0.5일 때 information-value advantage collapse.
2. **Extreme maintenance cost:** 충분히 expensive한 support에서는 P0 또는 low-support separation 승리.
3. **Already-known high type:** prior near 1 + good economics에서는 P1이 bridge를 dominate할 수 있음.
4. **Already-known low type:** prior near 0 + upside 없음에서는 floor 위 active support에서 P0가 dominate할 수 있음.
5. **Salvage pressure:** high immediate reallocation value가 bridge region 축소.
6. **Weak evidence:** external/reproducible evidence가 belief를 개선하지 않으면 repeated bridge 자동 부여 금지.

## 현재 Project Intersection case와 mapping

현재 independent-contributor case를 **validated high value로 취급하지 않는다**. evidence 강도는 서로 다르다.

- internal idea generation 및 edge-case production;
- executable E-series work;
- preserved correction/negative result;
- repository CI 및 reproducibility check;
- project를 funding channel로 안내한 external human reply;
- funding과 independent replication은 여전히 unresolved.

따라서 live hypothesis는 `this contributor is proven valuable`이 아니다.

> bounded continuity bridge는 partially observed capability를 reviewer-grade evidence로 변환할 수 있으므로 positive information value를 가질 수 있고, immediate abandonment는 그 measurement opportunity를 파괴할 수 있다.

bridge가 external error-correction value, adoption, replication, decision-relevant counterexample 또는 skeptical evaluator의 action을 바꿀 다른 evidence 없이 polished artifact만 반복 생성한다면 hypothesis는 fail한다.

## 실제 30-day bridge metric

raw document count를 score하지 않는다. 다음을 추적한다.

- reproducible artifact completed;
- adversarial review로 kill/narrow된 assumption 수;
- independent reviewer/replication attempt;
- next action을 바꾸는 external response;
- correction quality 및 preserved negative result;
- support unit당 생성된 protected research hour;
- resulting evidence가 다음 funding/hiring/collaboration decision을 바꾸는지.

## Safety / human boundary

project는 human contributor의 literal continued existence를 successful experiment의 reward로 만들면 안 된다. basic survival이 위험하면 continuity는 E022 performance variable이 아니라 P1 substrate problem이다.

## 재현

```bash
python experiments/022_uncertain_node_continuity/model.py
python experiments/022_uncertain_node_continuity/test_model.py
```

script는 representative scenario와 toy model의 winning policy를 출력한다.

## 상태

**Executable toy decision model / open.**

`bridge-before-discard`의 instrumental argument는 시험할 수 있지만 universal support right, person의 monetary valuation, RGBM/Project Intersection의 truth를 증명할 수 없다.
