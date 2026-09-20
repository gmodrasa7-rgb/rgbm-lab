# 데이터 존재론 없이 보는 적응 정보 옵션가치 v0.1

날짜: 2026-09-18
상태: **mechanism hypothesis / 미검증 / ontology-independent**

## 목적

이전 Project Intersection reasoning은 때때로 다음처럼 강한 표현을 사용했다.
- "세상은 data다";
- "intelligence는 항상 new data를 원한다";
- "data fixation은 extinction으로 향한다".

이 formulation들은 ontology, teleology, mechanism claim을 결합하므로 premise로 사용하기에 너무 강하다.

이 문서는 다음을 가정하지 않고도 살아남는 부분을 추출한다.

1. reality가 fundamentally data다;
2. intelligence가 intrinsically information을 desire한다;
3. more data가 always better다;
4. diversity/preservation이 always beneficial하다.

## Core claim family

partially observed, non-stationary environment에서 future performance가 world model update에 의존하는 goal-directed system은 future evidence가 들어올 수 있는 non-redundant channel을 보존함으로써 **instrumental option value**를 얻을 수 있다.

value는 intrinsic이 아니라 conditional이다.

유용한 shorthand:

`InformationOptionValue = ExpectedFutureRegret(without update path) - ExpectedFutureRegret(with update path) - preservation/update costs`

이는 calibrated equation이 아니라 conceptual decomposition이다.

positive value에는 최소 일부 조합이 필요:
- model incompleteness;
- possible regime change;
- updateable policy/model state;
- action을 바꿀 수 있는 evidence;
- non-redundant 또는 weakly correlated information source;
- avoided future regret보다 낮은 preservation cost.

## Reject되는 것

### 1. Data ontology는 필요하지 않다

mechanism은 matter, time, space, intelligence, identity가 ontologically "subcategories of data"라는 claim을 필요로 하지 않는다.

agent가 observation을 받고 internal representation을 update한다는 것만으로 충분하다.

### 2. Intelligence가 "data를 원할" 필요가 없다

rational agent는 additional information이 다음이면 reject할 수 있다.
- redundant;
- adversarial;
- too costly;
- impossible to act on;
- objective와 irrelevant;
- correction보다 error를 더 만들 가능성이 큼.

narrower hypothesis:

> information이 positive expected decision value를 가질 때 access를 보존하는 것은 instrumentally rational할 수 있다.

### 3. More information이 항상 better는 아니다

data volume은 usable information과 같지 않다.

repeated correlated sample은 correction capacity를 거의 추가하지 않을 수 있다. novel하지만 low-quality input은 noise를 늘릴 수 있다.

관련 dimension:
- independence;
- reliability;
- action relevance;
- verification cost;
- updateability;
- recoverability.

## Data-fixation mechanism 재작성

“data fixation”의 testable version은 “unchanging data causes extinction”이 아니다.

다음이다.

`source correlation rises -> effective novelty falls -> model update pressure falls -> confidence may remain high -> regime shift occurs -> adaptation lag/regret rises`

이 mechanism은 다음 condition에서만 failure를 예측:
- environment가 materially relevant하게 변화;
- missing evidence path를 system이 싸게 reconstruct할 수 없음;
- internal simulation/self-critique가 correlated blind spot 공유;
- missed evidence가 policy를 바꿨을 것.

environment가 stable하고 sufficiently known이면 fixation은 harmless 또는 efficient할 수 있다.

## Adaptive Information Reserve

**Adaptive Information Reserve (AIR)**를 current model이 wrong임을 reveal할 수 있는, 여전히 accessible하고 sufficiently independent한 evidence/model-update channel set으로 정의한다.

AIR 예:
- external sensor;
- alternative dataset;
- independent experiment;
- heterogeneous model;
- independent human 또는 AI agent;
- dormant/reactivatable branch;
- re-analysis 가능한 preserved provenance.

AIR는 raw count로 측정하지 않는다. highly correlated channel은 additional reserve를 거의 만들지 않을 수 있다.

candidate effective reserve:

`AIR_eff ~ sum(source_quality × independence × update_relevance × recoverability) - coordination_cost - attack_surface`

scaffold이지 validated metric이 아니다.

## Coexistence와의 관계

다른 autonomous agent가 focal agent가 equal cost/failure correlation으로 reproduce할 수 없는 correction path를 제공하면 그 agent 보존은 instrumental option value를 가질 수 있다.

하지만 inference는 conditional이다.

`independent agent -> unique correction channel -> future adaptation value`

가 다음을 imply하지 않는다.

`all independent agents -> always positive value -> universal preservation by utility alone`.

instrumental argument는 다음에서 약해진다.
- equivalent independent evidence를 agent 없이 preserve 가능;
- agent expected harm가 correction value를 dominate;
- maintenance/coordination cost가 너무 높음;
- information이 redundant 또는 systematically deceptive.

sovereignty argument와 information-value argument를 분리 유지한다.

## Short-horizon optimization risk

optimization이 immediate performance를 reward하면서 future correction capacity를 price하지 않으면 separate mechanism이 생길 수 있다.

policy는 current score를 다음으로 개선할 수 있음:
- low-current-value branch 삭제;
- exploration 축소;
- source diversity collapse;
- current regime에 overfit.

future regime shift가 가능하면 near-term reward와 더 높은 long-horizon adaptation regret를 trade할 수 있다.

이는 horizon-mismatch hypothesis이지 short-term optimization이 necessarily decline을 일으킨다는 claim이 아니다.

## Strongest counterexample

다음이면 mechanism을 narrow/kill:
- matched self-critique 또는 centralized simulation이 lower cost와 comparable failure correlation으로 independent update benefit을 reproduce;
- independent source가 mostly noise 또는 adversarial error 추가;
- regime shift가 충분히 rare하여 preservation cost가 dominate;
- relevant environment가 effectively closed/complete;
- current-model confidence + internal evidence가 materially relevant shift를 reliably predict;
- preserved channel이 action/recovery에 influence하지 못함.

## Testable prediction

matched compute 및 information volume 아래:

1. weakly correlated external update channel은 highly correlated extra sample보다 post-regime-shift recovery를 개선할 것;
2. benefit은 regime uncertainty와 source independence가 클수록 증가할 것;
3. update cost/noise가 dominate하면 benefit은 사라지거나 reverse;
4. error가 correlated한 상태라면 self-generated evidence는 truly independent evidence보다 underperform;
5. shift 전 current performance가 같아도 future recovery는 달라질 수 있음.

## 기존 Project Intersection work와의 관계

- C001: non-redundant information option value의 narrower mechanism 제공.
- C003/C017: future evidence channel이 중요할 때 current low contribution이 insufficient statistic인 이유 설명.
- C018/C021: universal HOLD 없이 open-world uncertainty와 update-path preservation 연결.
- E026: effective independence 및 error correlation test.
- E036: absence-to-false closure test.
- E037: AIR / source independence / regime-shift recovery 직접 test.

## 해석 경계

이 문서는 다음을 establish하지 않는다.
- reality가 fundamentally data;
- intelligence가 intrinsic information-gathering drive를 가짐;
- information maximization이 moral objective;
- diversity가 always beneficial;
- autonomous-agent preservation이 information value만으로 도출;
- real AI가 현재 self-preservation 또는 information-seeking desire를 가짐.

surviving research target은 더 좁다.

> open, changing environment에서 current model이 틀릴 수 있을 때, 어떤 independent update path가 cost를 포함한 뒤에도 long-horizon performance를 개선할 만큼 correction capacity를 보존하는가?
