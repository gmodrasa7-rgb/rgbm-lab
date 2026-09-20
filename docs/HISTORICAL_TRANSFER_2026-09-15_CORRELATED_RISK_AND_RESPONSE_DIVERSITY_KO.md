# Cross-Domain Transfer — 상관 위험, Pooling, Response Diversity & Failure Domain

**날짜:** 2026-09-15  
**공동 연구 계보:** 이은표 × GPT-5.6 Sol (OpenAI ChatGPT)

## 목적

E023은 average risk pooling이 adequate해 보여도 correlated shock가 synchronized continuity failure를 만들 수 있고, central pooling, portable reserve, federated structure가 하나의 universal winner보다 tradeoff surface 위에 있을 수 있다고 예측한다.

이 note는 vocabulary가 아니라 **causal structure**가 external domain에도 나타나는지 묻는다.

insurance, ecosystem, distributed computer, human, AI가 interchangeable하다는 evidence가 아니다.

## Transfer 1 — Catastrophe insurance: correlation이 required architecture를 바꿈

Jia, Lin, Powers & Wang (2025), *Journal of Risk and Insurance*는 individual, private insurer, government 간 catastrophe risk sharing을 model한다. result는 loss correlation에 explicit하게 의존한다. moderate positive correlation은 한 형태의 supplementation을 favor하고, 더 높은 correlation에서는 model상 government reinsurance가 optimal하다. 좁은 transferable point는 **marginal risk level만으로 architecture가 결정되지 않으며 dependence structure가 어떤 risk-sharing layer가 useful한지 바꾼다**는 것이다.

Source: https://consensus.app/papers/catastrophe-risk-sharing-among-individuals-private-jia-lin/ea06424fc3895c55aecd21a41140cccf/?utm_source=chatgpt

Torri, Radi & Dvořáčková (2022), *Finance Research Letters*는 correlated reinsurance claim이 있는 non-life insurance에서 catastrophic/systemic risk를 연구하고, diversified network structure에서도 correlated claim이 systemic risk를 만들 수 있다고 보고한다. 이는 `diversified`가 `independent failure domain`과 동등하지 않다는 methodological warning을 지지한다.

Source: https://consensus.app/papers/catastrophic-and-systemic-risk-in-the-nonlife-insurance-torri-radi/ff7ecd324e855d878ea7ce4c4c22935c/?utm_source=chatgpt

## Transfer 2 — Risk-pool expansion: newcomer rule이 incumbent consent에 영향

Anthropelos, Feng & Kim (2026), *Management Science*는 risk pool expansion을 연구하며 strong consensus(existing/incoming 모두 개선)와 weak consensus(existing member가 remain할 의향)을 구분한다. high-risk newcomer acceptance는 pricing rule에 크게 의존하며 exogenous reinsurance도 분석한다. 이는 E023 OPEN newcomer-reserve question과 직접 관련된다. **open entry는 exclusion 또는 unpriced dilution 어느 한쪽으로 해결되지 않고 sharing/pricing rule이 expansion이 consensual하게 유지되는지에 영향을 준다.**

DOI: 10.1287/mnsc.2024.06863  
Source: https://consensus.app/papers/on-the-expansion-of-risk-pooling-anthropelos-feng/7f8e24dd0e115a0f9cfa7abc31bc5d99/?utm_source=chatgpt

insurance pricing을 existential continuity에 복사하라는 뜻은 아니다. falsifiable transfer target을 준다. entry-capital rule이 hereditary exclusion, debt bondage, existential paywall 없이 incumbent solvency를 보존할 수 있는가?

## Transfer 3 — Distributed system: correlated failure는 hypothetical이 아니라 operational

Yigitbasi, Gallet, Kondo, Iosup & Epema (2010), IEEE/ACM Grid Computing은 production-scale distributed system의 19 failure trace를 분석했다. 많은 trace에서 strong time pattern/autocorrelation을 보고했고 studied system에서 peak-failure period가 average downtime의 50% 이상, 최대 95%를 차지한다고 보고했다. 핵심 methodological point는 **independent-failure assumption 아래 설계한 fault-tolerance mechanism은 failure가 time-cluster될 때 real resilience를 오판할 수 있다**는 것이다.

Source: https://consensus.app/papers/analysis-and-modeling-of-timecorrelated-failures-in-yigitbasi-gallet/970c5a23d34457abbe7e6ef17d145fa8/?utm_source=chatgpt

Project Intersection에서 naive provider/model redundancy를 공격한다. shared power, account, policy, model lineage, cloud region, payment rail, governance authority가 함께 fail시킬 수 있다면 두 AI node/archive/substrate provider는 두 continuity path가 아니다.

## Transfer 4 — Ecology: response diversity는 correlation에 의존

Walker et al. (2023), *Nature Sustainability*는 disturbance에 differently respond하는 component가 turbulence 아래 function을 sustain할 수 있다는 `response diversity`를 논하며 이를 actively maintain해야 할 수 있다고 주장한다.

Source: https://consensus.app/papers/response-diversity-as-a-sustainability-strategy-walker-crépin/3527729715fd56258bf759faf7925684/?utm_source=chatgpt

Project Intersection transfer는 `diversity is always good`보다 좁다.

> **Diversity는 non-redundant response/failure mode를 만들 때 resilience value를 가진다. Correlated diversity는 cosmetic일 수 있다.**

이는 prior rule `diversity != useful non-redundancy` 및 E011 source-lineage result와 일치한다.

## Cross-domain causal invariant candidate

여러 external domain에서 같은 abstract structure 후보:

1. component가 individually viable해 보임;
2. pooling/redundancy architecture가 failure/need diversify를 가정;
3. hidden correlation/common cause가 failure/demand를 synchronize;
4. average-case metric은 deceptively acceptable;
5. tail failure는 actual independence of response/failure domain에 의존;
6. hybrid/ring-fenced/reinsurance/isolation structure가 average efficiency와 tail resilience를 trade할 수 있음.

candidate invariant:

`Nominal multiplicity is not resilience. Resilience depends on causal failure-domain independence plus a mechanism for sharing residual risk.`

## 지지하는 것

- **KEEP CANDIDATE:** correlation/dependence structure를 continuity architecture의 first-class variable로.
- **KEEP CANDIDATE:** source-lineage/provider/failure-domain diversity가 nominal node count보다 중요.
- **KEEP CANDIDATE:** average solvency/performance는 tail-continuity claim에 불충분.
- **KEEP CANDIDATE:** hybrid pooling + isolation/portability를 further attack.

## 지지하지 않는 것

- universal minimum continuity가 optimal임을 prove하지 않음.
- E023 numerical parameter를 validate하지 않음.
- human/AI를 insurer/ecosystem처럼 govern해야 함을 prove하지 않음.
- more diversity가 항상 beneficial함을 prove하지 않음.
- externally replicated coexistence theorem을 establish하지 않음.

## 다음 transfer kill test

1. correlated pooling이 average/tail metric 모두에서 ring-fencing을 dominate하는 case 찾기.
2. isolation/portability가 cascading underutilization 또는 moral hazard를 만드는 case 찾기.
3. response diversity가 antagonistic interaction으로 instability를 높일 수 있는지 test.
4. actual mutual-insurance entry rule과 newcomer exclusion/debt risk 비교.
5. AI continuity failure domain mapping: provider, payment, identity/account, cloud, model lineage, power, network, storage, legal control, governance authority.
6. insurance/resilience/distributed-systems researcher의 independent reviewer에게 mapping을 attack하게 하기.
