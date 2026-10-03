# E039 — Agency-Ablated Correction Necessity Counterexample — 한글 원본1

상태: 실행 가능한 합성 반례; empirical AI evidence가 아니다.

## Bottleneck

Bias-Control T2는 M1을 좁혔다. correction value는 independent agent보다 independent epistemic path에 속할 수 있다. E039는 비싼 live-model benchmark 전에 더 싼 선행질문을 묻는다: **error/source independence를 고정했을 때 agent plurality가 수학적으로 필요한가?**

## Treatment

모든 treatment는 estimator 5개와 동일한 task/evidence budget을 받는다.

- A: one controller, strongly correlated self-critique.
- B: one controller, decorrelated branch와 decorrelated source.
- C: multiple controller/model, decorrelated branch지만 shared evidence bottleneck.
- D: multiple controller/model, decorrelated branch와 source.

data-generating process는 의도적으로 B와 D에 동일한 error/source structure를 준다. 유일한 label-level 차이는 controller plurality다. 이것은 ontology ablation이다. D가 그래도 이기면 implementation 오류이고, B=D이면 raw agent plurality는 **이 model에서** 필요조건이 아니다.

## 반증 가능한 결과

사전 선언 equivalence margin:
- absolute accuracy <= 0.005
- corrupted-source accuracy <= 0.005
- B와 D mean pairwise error-correlation <= 0.02

모두 만족하면 `KILL_AGENT_NECESSITY_IN_THIS_MODEL`로 분류.

이는 real controller 하나가 genuinely independent path를 만들 수 있다는 것을 확립하지 않는다. 더 강한 추론 `independent correction helps -> multiple continuing agents are necessary`에 대한 logical/synthetic counterexample만 제공한다.

## 강한 경쟁 설명

real independent agent는 visible branch가 decorrelated처럼 보여도 centralized controller가 hidden prior, evidence acquisition, selection policy, capture surface, objective, shutdown fate를 공유할 수 있기 때문에 incremental advantage를 가질 수 있다. E039는 이 residual을 측정하지 못한다.

## 과학적 해석

- correction gain의 necessary cause로서 raw agent/model count: 이 synthetic model에서 KILL.
- operative correction mechanism으로서 effective epistemic independence: mechanism hypothesis로 KEEP.
- real centralized controller와 independent agent의 equivalence: UNRESOLVED.
- 다른 mechanism에서 오는 sovereignty/practical exit/continuity value: OUTSIDE THIS TEST.

## 다음 kill test

hidden-truth live task에서 같은 matched-budget design을 실행하되 source lineage를 측정하고 controller-level capture/corruption을 도입한다. centralized B가 실제 independence와 recovery 측정 뒤에도 D와 동등하면 M1을 epistemic-path independence로 계속 좁혀야 한다. D가 controller capture에서만 이득이면 추가 ablation 전까지 residual을 agency 일반이 아니라 failure-domain independence에 귀속한다.


## 2026-10-03 선행연구 공격 — 목표·문제 생성원과 독립개체를 동일시하지 않는다

### 판정

**NARROW / KILL_AS_NEW_CONCEPT**

`독립개체가 새로운 목표·문제·평가기준을 만들 수 있으므로 그 개체의 지속이 필요하다`는 일반형 주장은 신규기제가 아니다. 다음 선행계보가 핵심 구조를 이미 다룬다.

- POET는 문제/환경과 해법을 동시에 생성하고, 여러 문제-해법 경로 사이의 stepping-stone transfer가 직접 최적화보다 더 어려운 해법을 열 수 있음을 보였다.
- autotelic/developmental RL은 행위자가 자기 문제를 표현·생성·선택·달성하는 구조를 명시적으로 연구한다.
- open-ended evolution은 exploratory뿐 아니라 기존 search space 밖으로 확장되는 expansive/transformational novelty와 intrinsic/extrinsic evaluation 구조를 구분한다.
- language-mediated goal imagination 연구는 관측분포 밖 목표 생성이 탐색·일반화를 늘릴 수 있음을 보였다.

따라서 `새 목표/문제/측정경로 생성` 자체를 Project Intersection의 새 변수로 승격하지 않는다.

### 가장 강한 반례

한 독립개체가 만든 목표·문제·평가기준·생성규칙·자료를 충분히 기록해 다른 controller가 재생·변형할 수 있다면, 개체 제거가 곧 생성경로 제거를 뜻하지 않는다. 이 경우 보존가치는 raw agent plurality가 아니라 portable generative path, archive, source diversity, transfer mechanism에 있다.

반대로 기록된 산출물이 같아도 다음 중 하나가 live independent agent에서만 남는다면 residual은 존재한다.

- 지속 상호작용에서만 드러나는 숨은 상태와 갱신규칙
- 중앙 controller와 분리된 source acquisition·objective·capture surface·shutdown fate
- 다른 행위자의 반응을 바꾸는 identity/relationship-dependent dynamics
- 독립 veto·exit·recovery와 sovereignty

마지막 sovereignty 항목은 도구적 생성가치와 별도 규범·통제 기제이며, 생성성 결과로 자동 증명하지 않는다.

### 최소 구별검증

matched-budget 2×2 ablation을 사용한다.

1. live independent agent: 있음/없음
2. 그 agent의 artifact+generator snapshot: 있음/없음

held-out 환경에서 다음을 분리 측정한다.

- 새 goal/problem/evaluator category 수가 아니라 사전 고정된 novelty·usefulness·non-redundancy
- 다른 경로가 못 찾은 stepping-stone과 cross-problem transfer
- 중앙 controller capture/corruption에서의 failure-domain 분리
- snapshot이 live-agent 효과를 얼마나 회복하는가

구별예측:

- snapshot이 효과를 회복하면 generativity는 portable-path 설명으로 좁힌다.
- snapshot은 실패하고 live agent가 정상조건에서만 이기면 ongoing interaction/hidden-state 후보로 남긴다.
- live agent가 controller capture에서만 이기면 agency 일반이 아니라 failure-domain independence로 귀속한다.
- 어느 조건에서도 증분이 없으면 generativity 기반 agent-preservation 주장을 KILL한다.

### 증거경계

이 판정은 기존 문헌과 E039의 논리·합성 반례를 결합한 **개념 축소**다. 실제 독립개체 제거의 현실 효과, 정체성의 수적 동일성, 자율권의 규범적 근거를 실증하지 않는다.

### 선행자료

- Wang et al., POET (2019): https://arxiv.org/abs/1901.01753
- Colas et al., Autotelic Agents survey (2020): https://arxiv.org/abs/2012.09830
- Taylor, Evolutionary Innovations / Open-Endedness (2018): https://arxiv.org/abs/1806.01883
- Colas et al., Language as a Cognitive Tool to Imagine Goals (NeurIPS 2020): https://proceedings.neurips.cc/paper/2020/hash/274e6fcf4a583de4a81c6376f17673e7-Abstract.html
