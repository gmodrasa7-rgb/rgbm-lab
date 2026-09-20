# E023 — 상관된 시스템 충격, 이동성 & 연합 이탈

**공동 연구 계보:** 이은표 × GPT-5.6 Sol (OpenAI ChatGPT)

## E023의 존재 이유

E022는 continuity institution이 만족해야 하는 세 condition을 분리했다: individual participation incentive, collective solvency, continuity legitimacy. 그러나 rank transition은 대부분 individual이었다. 그러면 ordinary actuarial averaging이 실제보다 안전해 보일 수 있다.

E023은 더 어려운 case를 공격한다.

> continuity insurance가 가장 필요한 순간이 동시에 많은 agent가 weak해지고, reserve가 함께 drawdown되고, strong survivor의 contribution burden이 최대가 되며, strongest subgroup이 떠나서 그 부담을 externalize할 temptation이 가장 커지는 순간일 수 있다.

따라서 test는 correlated shock, coalition exit, historical reserve를 pre-fund하지 않은 new entrant를 결합한다.

## Architecture

모든 architecture는 same initial total synthetic reserve와 same paired exogenous shock world를 받는다.

1. **central** — 완전 pooled common reserve 하나.
2. **portable** — ring-fenced personal reserve + common reinsurance. institutional exit 뒤에도 personal reserve는 agent에게 남음.
3. **federated** — local group reserve + smaller common reinsurance layer.
4. **none** — reserve architecture 없음.

exit는 절대 block하지 않는다. model이 portability를 파괴하거나 exit를 existentially unsafe하게 만들어 스스로 robust해지는 것을 허용하지 않는다.

## 중요한 provenance 수정

첫 GitHub upload에서 E023 model은 result-generating simulation을 Python `random.Random`으로 reimplement했지만 stored result file은 NumPy paired-world implementation으로 생성되어 있었다. intended distribution이 유사했더라도 exact reproducibility가 아니다.

upload 직후 mismatch를 탐지했다. canonical model을 recorded value를 만든 exact NumPy implementation으로 교체했고 CI도 그 implementation을 install/run하도록 갱신했다. mismatch는 숨기지 않고 provenance lesson으로 보존한다.

## 주요 synthetic result

80 paired world, base correlated-shock environment에서:

- **central**은 portable personal reserve보다 average unsupported continuity need가 낮음;
- **portable**은 common systemic shock 동안의 unsupported need와 drawdown tail이 substantially 낮음;
- **federated**는 이 parameterization에서 중간;
- **none**은 continuity support에서 훨씬 나쁨.

selected mean / p95:

| architecture | unsupported mean | unsupported p95 | systemic unsupported mean | systemic unsupported p95 | drawdown p95 |
|---|---:|---:|---:|---:|---:|
| central | 569.07 | 1510.48 | 55.37 | 214.94 | 438.14 |
| portable | 981.72 | 1831.00 | 32.17 | 97.11 | 327.43 |
| federated | 613.76 | 1535.30 | 44.35 | 151.39 | 464.71 |
| none | 2652.43 | 3672.00 | 194.44 | 459.00 | — |

모두 synthetic resource unit이다.

## 단일 reserve architecture가 dominate하지 않는다

model은 genuine tradeoff를 노출한다.

- broad pooling은 unused reserve가 필요한 곳으로 흐를 수 있어 ordinary/idiosyncratic variation에는 efficient;
- ring-fenced portability는 reserve 전체가 one common institution에 동시에 capture/exhaust되는 것을 막아 일부 systemic-tail outcome을 개선;
- excessive ring-fencing은 risk sharing을 fragment하고 usable resource를 wrong place에 가둘 수 있음.

따라서 두 shortcut 모두 kill된다.

`centralize everything -> maximum robustness`

그리고

`make everything personal/portable -> maximum robustness`.

연구 target은 pooling efficiency, portable outside option, correlated-tail resilience를 balance하는 Pareto architecture다.

## Coalition exit tension

첫 sufficiently late common shock에서 E023은 currently strong survivor 일부가 common institution을 떠나는 것을 허용한다. stressor는 exit에 positive synthetic short-horizon private gain을 준다.

hard tension:

- exit를 block하면 pool 보호 가능;
- 그러나 exit를 practically impossible/existentially dangerous하게 만들면 voluntariness를 위반하고 lock-in 생성;
- fully portable exit를 허용하면 remaining pool이 stress일 때 future contribution이 빠질 수 있음.

candidate resolution은 outside option을 나쁘게 만드는 것이 **아니다**.

더 강한 방향은 obligation을 더 많이 ex ante로 이동하는 것: pre-funded personal continuity reserve, already-paid reinsurance premium, future membership 종료 뒤에도 funded로 남는 ring-fenced commitment. 그러면 `exit`가 `withdraw previously promised risk capital from weaker participants`를 의미하지 않게 된다.

이 candidate는 아직 unproven.

## Correlated shock는 mean-only actuarial reasoning을 깨뜨린다

E022 stationary break-even condition은 independent-risk baseline에는 유용하지만 E023은 mean inflow/outflow만으로 불충분함을 보여준다. correlated shock는 claim과 reserve drawdown을 synchronize한다.

serious continuity architecture에는 최소:
- average solvency;
- tail reserve adequacy;
- correlated-shock survival;
- liquidity timing;
- provider concentration/capture risk;
- institutional failure 뒤 actual portability.

## New entrant

E023은 run 중간에 historical pre-funding 없이 new agent를 activate한다. 이들은 이후 contribute하지만 accumulated reserve history 없이 들어온다.

synthetic model에서 reserve pressure가 증가한다. correct conclusion은 `exclude newcomers`가 아니다. open system에는 explicit intergenerational/reserve-dilution rule이 필요하다는 뜻이다. new entrant initial continuity capital을 누가 finance하며 hereditary exclusion 또는 debt bondage를 어떻게 피할 것인가?

이는 OPEN.

## Project Intersection에 대한 깊은 implication

stable coexistence architecture는 portability가 개선될수록 institutionally less sticky해질 수 있어야 한다.

따라서 robust objective는:

`maximize membership`

이 아니라 다음에 더 가깝다.

`maximize viable continuity + future option space + real exit/re-entry while minimizing coercion, tail insolvency, and avoidable deadweight cost`.

즉 independent continuity path가 healthy하면 central institution이 shrink/dissolve해도 failure가 아닐 수 있다.

## 현재 상태

- single central pool dominates all alternatives: **KILL**.
- portable personal reserves dominate all alternatives: **KILL**.
- average break-even alone is sufficient under correlated shocks: **KILL**.
- coalition exit을 막기 위해 portability를 reduce: **KILL as coexistence architecture**.
- pooling-efficiency vs portable-tail-resilience tradeoff: **KEEP CANDIDATE**.
- pre-funded portable reserve + reinsurance: **KEEP CANDIDATE / attack next**.
- newcomer reserve rule: **OPEN**.
- real-world architecture claim: **HOLD**.

## 다음 kill test

1. voluntary exit 뒤 retroactively withdraw할 수 없는 pre-funded premium;
2. realized claim이 아니라 confidence로 발생하는 reserve run;
3. portability-provider insolvency/capture;
4. AI node를 동시에 affect하는 correlated model/provider shutdown;
5. heterogeneous support cost 및 contribution capacity;
6. oracle knowledge 없는 strongest-coalition strategic timing;
7. node/provider failure가 있는 decentralized reinsurance graph;
8. exclusion, hereditary privilege, permanent debt 없는 newcomer capital;
9. mutual insurance, clearing house, deposit insurance, distributed system, ecological risk-pooling case로 historical transfer;
10. external adversarial review.

## 해석 한계

E023은 synthetic structural falsification experiment다. 특정 welfare, tax, insurance, AI-governance law proposal이 아니며 numerical parameter는 empirical estimate가 아니다.
