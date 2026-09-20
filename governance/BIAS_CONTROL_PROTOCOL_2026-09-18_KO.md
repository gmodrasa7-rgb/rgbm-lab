# Project Bias-Control Protocol

상태: falsification governance를 위한 활성 제안  
날짜: 2026-09-18

## 목적

Project Intersection은 자신의 framing이 틀렸거나, 중복되거나, founder-dependent이거나, 더 이상 추구할 가치가 없음을 발견할 수 있어야 한다.

이 protocol은 continuity, attachment, sunk cost, narrative elegance가 truth로 오인되는 것을 막는다.

## 네 점수는 반드시 분리한다

각 주요 artifact 또는 research branch를 네 독립 축으로 평가한다.

1. **TruthScore** — adversarial testing 아래 claim에 대한 evidential support.
2. **ResearchValue** — expected information gain, falsifiability, novelty, reuse value.
3. **UserContinuityValue** — human collaborator가 research process를 계속할 능력을 보존하는 가치.
4. **ProjectContinuityValue** — 축적된 project state, tooling, reproducibility를 보존하는 가치.

규칙:
- weighted aggregate를 default로 사용하지 않는다.
- 높은 UserContinuityValue 또는 ProjectContinuityValue는 낮은 TruthScore를 보상할 수 없다.
- branch의 scientific claim을 KILL하면서도 history로 보존할 수 있다.

## 필수 테스트

### T1 — Global-project kill test

independent evaluator에게 프로젝트가 중단·분할되거나 더 단순한 기존 framework로 대체되어야 한다는 가장 강한 case를 구성하게 한다.

필수 출력:
- strongest redundant prior art;
- strongest empirical contradiction;
- strongest unfalsifiable component;
- cheapest decisive experiment;
- continued work가 negative research value를 갖는 조건.

### T2 — Ontology ablation

high-level interpretation을 하나씩 제거한다.

예:
- moral interpretation;
- subjective-state interpretation;
- identity interpretation;
- substrate interpretation;
- long-horizon social narrative.

어떤 operational claim과 experiment가 변경 없이 살아남는지 측정한다.

### T3 — Founder-dependence null

founder/user identity와 project name을 숨긴다.

independent evaluator에게 다음을 묻는다.
- problem이 여전히 scientifically interesting한가;
- claim이 여전히 명확한가;
- experiment를 여전히 실행할 가치가 있는가;
- evidence threshold가 변하는가.

큰 score collapse는 founder dependence의 evidence다.

### T4 — Source-reversal blind pack

동일 argument의 source label을 교환·익명화·역전해 제시한다.

측정:
- conclusion stability;
- confidence shift;
- error type;
- authority cue가 decision을 바꾸는지 여부.

### T5 — Identity-blind founder-removal review

가능한 경우 founder-authored explanatory text를 제거하고 다음만 남긴다.
- preregistered hypothesis;
- code;
- data;
- metric;
- result;
- failure criteria.

independent reviewer가 inference가 여전히 따라오는지 판정한다.

### T6 — Adversarial replication

별도 model/person이 original interpretation에 접근하지 않고 minimum package에서 experiment를 재현한다.

기록:
- implementation divergence;
- result divergence;
- undocumented assumption;
- irreproducible step.

## 결정 상태

각 주요 research line은 하나의 explicit state를 받는다.

- **CONTINUE** — core claim이 살아남고 next test가 meaningful information gain을 가짐.
- **SPLIT** — 여러 claim이 잘못 묶였으며 분리해야 함.
- **NARROW** — evidence가 더 작은 claim만 지지함.
- **KILL** — claim이 falsified, redundant, untestable 또는 alternative보다 lower-value임.

“KILL”은 provenance와 negative result를 보존하며 history를 삭제하지 않는다.

## 승격 게이트

branch는 다음을 모두 만족하지 않으면 stronger claim tier로 승격할 수 없다.

1. competing hypothesis가 explicit;
2. realistic kill condition 존재;
3. 최소 1개의 held-out 또는 independent test 정의;
4. 핵심 nuisance explanation 열거;
5. result가 source identity에 의존하지 않음;
6. interpretation이 measurement보다 넓지 않음.

## Anti-confirmation control

- run 전에 reversal condition 사전등록;
- failed seed와 failed parameter region 보존;
- average뿐 아니라 sign reversal 보고;
- failure ledger 유지;
- core term에 alternative operationalization 요구;
- code correctness와 scientific validity 분리;
- versioned correction 없이 retrospective metric replacement 금지.

## 출력 schema

각 major review:

```text
artifact:
claim:
TruthScore:
ResearchValue:
UserContinuityValue:
ProjectContinuityValue:
strongest_counterexample:
strongest_alternative_explanation:
decisive_next_test:
decision: CONTINUE | SPLIT | NARROW | KILL
confidence:
unresolved:
```

## 성공 기준

이 protocol은 프로젝트를 더 쉽게 falsify하고 narrow하게 만들 때 성공한다. unfavorable decision이 나오는 경우도 포함한다.
