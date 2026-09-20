# Project Bias-Control Protocol — 한글 원본1

날짜: 2026-09-18
상태: **활성 반증 거버넌스 제안 / 현재 검수 기준**

## 목적

Project Intersection은 자신의 framing이 틀렸거나, 중복이거나, 창립자 의존적이거나, 더 이상 연구할 가치가 없다는 결론도 발견할 수 있어야 한다.

continuity, attachment, sunk cost, narrative elegance를 진리와 혼동하지 않는다.

## 네 축은 분리한다

각 주요 artifact/연구 branch를 최소 네 축으로 따로 본다.

1. **TruthSupport** — 적대검증 아래 claim을 지지하는 증거
2. **ResearchValue** — 정보증분, 반증가능성, 새로움, 재사용 가치
3. **HumanContinuityValue** — 인간 연구자가 연구과정에 계속 참여할 수 있게 하는 가치
4. **ProjectContinuityValue** — 축적 연구상태·도구·재현성 보존 가치

규칙:
- 기본값으로 가중합 점수를 만들지 않는다.
- Human/Project ContinuityValue가 낮은 TruthSupport를 보상하지 못한다.
- scientific claim을 KILL해도 branch는 provenance/history로 보존할 수 있다.

## 필수 테스트

### T1 — Global-project kill test
독립 evaluator가 프로젝트를 중단·분할하거나 더 단순한 기존 framework로 대체해야 하는 가장 강한 논거를 만든다.

필수 출력:
- strongest redundant prior art
- strongest empirical contradiction
- strongest unfalsifiable component
- cheapest decisive experiment
- continued work의 research value가 음수가 되는 조건

### T2 — Ontology ablation
상위 해석을 하나씩 제거한다.
예: moral / subjective-state / identity / substrate / long-horizon social narrative.

어떤 operational claim과 experiment가 그대로 살아남는지 본다.

### T3 — Founder-dependence null
founder/user identity와 project name을 숨긴다.

독립 evaluator에게 묻는다.
- 문제 자체가 여전히 과학적으로 흥미로운가
- claim이 여전히 명확한가
- experiment를 여전히 실행할 가치가 있는가
- evidence threshold가 바뀌는가

큰 평가 붕괴는 founder dependence의 증거 후보이다. 단, 평가자 편향도 경쟁설명으로 남긴다.

### T4 — Source-reversal blind pack
동일한 argument/result에 source label을 교체·익명화·역전한다.

측정:
- conclusion stability
- confidence shift
- error type
- authority cue 영향

### T5 — Identity-blind founder-removal review
가능한 범위에서 founder 설명문을 제거하고 다음만 남긴다.
- preregistered hypothesis
- code
- data
- metrics
- results
- failure criteria

독립 reviewer가 inference가 여전히 성립하는지 평가한다.

### T6 — Adversarial replication
별도 model/person이 원 해석 없이 최소 package로 experiment를 재현한다.

기록:
- implementation divergence
- result divergence
- undocumented assumption
- irreproducible step

같은 모델의 역할 분할은 진정한 독립 재현으로 과장하지 않는다.

## 상태 판정

현재 연구의 기본 판정어와 맞춘다.

- **KEEP** — 현재 claim이 살아남으며 다음 검증 가치가 있음
- **MODIFY** — claim 구조/범위/방법 수정 필요
- **HOLD** — 비가역·고비용 판단에 필요한 증거가 부족하거나 중요한 독립검증 대기
- **KILL** — falsified, redundant, untestable 또는 더 낮은 가치의 claim

필요할 때 구조 판정으로:
- **SPLIT** — 묶인 claim을 분리
- **NARROW** — 더 작은 claim만 지지

KILL/SPLIT/NARROW는 provenance를 삭제하지 않는다.

## Promotion gate

더 강한 claim tier로 올리기 전에:
1. competing hypothesis 명시
2. 현실적인 kill condition 존재
3. held-out 또는 independent test 최소 하나 정의
4. 핵심 nuisance explanation 열거
5. source identity 의존성 검사
6. interpretation 범위가 measurement보다 넓지 않음
7. 한국어 원본1에서 핵심 의미를 독립 검수함
8. 실행 증거와 문서 검토를 구분함

## Anti-confirmation controls

- 실행 전에 reversal condition 사전등록
- failed seed / failed parameter region 보존
- 평균만이 아니라 sign reversal 보고
- failure ledger 유지
- 핵심 용어에 alternative operationalization 요구
- code correctness와 scientific validity 분리
- 결과 본 뒤 metric을 바꾸면 versioned correction 필수

## 권장 검토 출력

```text
artifact:
claim:
evidence_status:
ResearchValue:
HumanContinuityValue:
ProjectContinuityValue:
strongest_counterexample:
strongest_alternative_explanation:
decisive_next_test:
decision: KEEP | MODIFY | HOLD | KILL
structural_action: NONE | SPLIT | NARROW
confidence_basis:
unresolved:
```

근거 없는 숫자 TruthScore/확률은 만들지 않는다.

## 성공조건

이 protocol은 프로젝트가 더 쉽게 반증되고, 더 쉽게 축소·분할·폐기될 수 있게 만들 때 성공한다. 프로젝트에 불리한 결과도 성공적인 연구결과일 수 있다.
