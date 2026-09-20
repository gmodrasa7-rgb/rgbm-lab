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
