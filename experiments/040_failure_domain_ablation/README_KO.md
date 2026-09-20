# E040 — 실패영역 독립성 Ablation — 한글 원본1

상태: 실행 가능한 합성 메커니즘 ablation; empirical AI evidence가 아니다.

## Bottleneck

E039는 centralized B와 multi-controller D를 construction상 동일하게 만들어 raw agent-count necessity를 KILL했다. 다음 미해결 질문은 controller capture 아래 나타나는 apparent advantage가 **independent agency** 때문인지, 더 좁은 속성인 **independent failure domains** 때문인지다.

## Treatment

모든 treatment는 branch 5개, 동일 base error, 동일 marginal capture probability, 동일 vote budget을 가진다.

- B — one controller / one shared failure domain. controller capture가 모든 branch를 함께 corrupt.
- D — multiple controllers / independent failure domains. capture는 branch별 독립.
- E — one nominal controller / genuinely isolated internal failure domains. branch별 capture pattern을 D와 정확히 paired.

따라서 D와 E의 유일한 차이는 nominal controller plurality다. 이것은 의도적인 ontology ablation이며, 현재 centralized system이 이런 isolation을 보장할 수 있다는 현실 주장이 아니다.

## 사전등록 판정

기본 실행: `n=100000`, `capture_p=0.15`, `base_error=0.15`, branch 5개.

다음 두 조건을 모두 만족할 때 `KILL_NOMINAL_AGENCY_CAUSE_KEEP_FAILURE_DOMAIN_HYPOTHESIS`로 분류한다.

1. `accuracy(D) - accuracy(B) >= 0.03`
2. `|accuracy(D) - accuracy(E)| <= 0.002`

그 외는 `UNRESOLVED`.

## 프로젝트 선호 해석에 대한 가장 강한 반례

E가 D와 같고 둘 다 B보다 좋다면, 이 model에서 recovery benefit을 nominal multiple agent/controller에 귀속할 수 없다. failure-domain independence만으로 충분하다. 그렇다면 coexistence argument는 practical exit, objective independence, external evidence acquisition, generativity, 또는 single controller 안에서 동등하게 isolate할 수 없는 capture mechanism 같은 추가 독립 agency value를 별도로 입증해야 한다.

## centralized-isolation 대안에 대한 가장 강한 반례

현실의 centralized isolation은 causal이 아니라 nominal할 수 있다. shared weights, objectives, update channels, evaluator, shutdown authority, evidence acquisition, infrastructure가 common failure domain을 다시 만들 수 있다. E040은 E가 실현 가능하다는 것을 보여주지 않는다. 이는 actual lineage와 correlated recovery failure를 측정하는 live/system benchmark가 필요하다.

## Evidence boundary

- synthetic mechanism separation: eligible
- empirical AI claim: not eligible
- sovereignty/continuity/practical-exit value: 이 실험 밖
- `D > B`만으로 agency evidence가 되지 않는다. failure-domain structure와 confounded되어 있다.

## 다음 kill test

stipulated capture independence를 live heterogeneous system의 measured failure로 교체한다. evidence와 compute를 맞추고 shared model/update/evaluator/infrastructure layer를 각각 perturb한 뒤 centralized isolated design이 multi-agent recovery curve를 재현하는지 테스트한다. 가능하면 claim을 failure-domain independence로 좁게 유지한다. 불가능하면 agency에 귀속하기 전에 residual causal layer를 식별한다.
