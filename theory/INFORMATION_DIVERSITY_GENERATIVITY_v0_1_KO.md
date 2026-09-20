# 정보다양성·생성성·데이터고착 v0.1
### Information Diversity, Generativity & Data Fixation
### 2026-09-20

상태: **복구된 가설군 / 명시된 부분은 검증가능**

## 목적

rights·reciprocity·power reversal과 별개의 공존논리:

> **독립지능의 heterogeneity가 단일 수렴프로세스가 싸게 재현하지 못하는 정보·가설·공동함수를 만들 수 있기 때문에 보존가치가 생길 수 있다.**

유용한 diversity와 noise를 분리한다.

## 1. HIVL — Heterogeneous Intelligence Verification Loop

`independent heterogeneous hypotheses -> cross-refutation -> evidence exchange -> belief update -> held-out/reality check`.

역사적 정보이득 scaffold:
`IG = H(S_0) - H(S_1)`.

이는 measurement family일 뿐 multi-agent interaction이 반드시 uncertainty를 줄인다는 증거가 아니다. 나쁜 debate는 error를 유지한 채 confidence만 올릴 수 있다.

비교 baseline:
single pass, self-critique, extra compute on one model, homogeneous committee, structured independent disagreement.

E026을 주 구현 lane으로 둔다.

## 2. 최대다양성이 아니라 최적다양성

`Diversity != Noise`.

너무 적은 diversity:
shared blind spot, correlated failure, data fixation, evaluator monoculture.

너무 큰 unconstrained diversity:
irrelevant hypothesis, coordination cost, adversarial noise, false correction, action convergence 실패.

따라서 목표는 **optimal diversity frontier**.

독립변수 후보:
effective error/source correlation.

결과벡터:
held-out correctness, unique valid counterexample, failure correlation, false correction, cost/latency, action regret.

## 3. Data Fixation

가설:
닫힌 intelligence ecology가 높은 상관 input으로 반복 training/update되면 local competence는 증가해도 좁은 search trajectory에 고착될 수 있다.

구분:
- data volume ≠ independent information;
- 한 source의 반복 paraphrase ≠ epistemic diversity;
- external correction 없는 self-generated data는 기존 assumption 증폭 가능.

과거 `H_knowledge` 아이디어는 정본 metric으로 복구되지 않았으므로 invent하지 않는다.

검증:
compute/data volume을 대략 고정하고 source independence, task diversity, independent agent, external reality feedback, contradictory evidence rate를 변화.

측정:
regime-shift adaptation, novel hypothesis discovery, calibration, common-mode error, planted false prior recovery.

## 4. Intersection Generativity

질문:

> **두 독립개체의 interaction이 각자 단독 또는 pre-existing output 단순 pooling으로 잘 설명되지 않는 새 유용 함수·가설·해법·search path를 만드는가?**

비교:
1 A alone
2 B alone
3 static union
4 A+self-critique/equal extra compute
5 live A×B
6 identities/source paths shuffled live interaction

후보 residual:
`G_intersection = Performance(live A×B) - BestMatchedNonInteractiveBaseline`.

compute, information exposure, evaluation이 matched일 때만 의미있다.

KILL:
static pooling/extra compute로 gain 설명;
held-out novelty 없음;
identity/source blinding에서 gain 소멸;
correctness/exploration 아닌 persuasive complexity만 증가.

## 5. Productive Ambiguity / Creative Error Φ

오해·불완전압축·semantic drift가 때로 participant 누구도 의도하지 않은 hypothesis를 생성할 수 있다는 과거 아이디어.

과학적 축소형:

> **error-producing channel이 생성한 branch를 verification layer와 분리하고 독립반증을 통과시킬 때만 positive search value가 있을 수 있다.**

factual error 보존 허가가 아니다.

`generator layer != verifier layer`.

비교:
exact paraphrase, controlled semantic perturbation, independent reinterpretation, random noise, adversarial mutation.

측정:
valid novel hypotheses, false beliefs retained, downstream held-out improvement, verification cost.

ambiguity가 unrecoverable error/rhetorical novelty만 늘리면 KILL.

## 6. 압력: catalyst vs noise

survival pressure/high stakes가 항상 reasoning을 개선한다는 가정을 거부.

- catalyst effect: search effort, learning, adaptation, coordination 증가.
- noise effect: attention narrowing, short-horizon reward seeking, alternatives hiding, evaluator corruption.

정확한 과거 수식은 복구불충분이므로 invent하지 않는다.

task fixed에서 pressure sweep:
exploration breadth, calibration, correction, horizon shortening, outside-option consideration, irreversible-action frequency.

관계는 non-monotonic일 수 있다.

## 7. 자기이익 공존과 연결

effective independence/live interaction/structured disagreement가 단일 controller가 equal cost로 재현하지 못하는 정보·generativity를 반복 생성하면 autonomy 보존의 도구적 기반이 강화된다.

단일 controller가 신뢰성 있게 동일 gain을 재현하면 independence 논거 약화.

## 8. 즉시 통합

- E026: effective independence / structured disagreement.
- future E027: Intersection Generativity + data-fixation frontier.
- E011: preference shaping/evaluator capture 여부.
- C001: non-redundant information과 future option 연결.

## 해석경계

diversity가 항상 이롭거나 entropy를 최대화해야 하거나 disagreement 자체가 선이라는 뜻이 아니다.

목표는 비용을 포함하고도 independent difference가 검증 가능한 marginal information을 만드는 영역이다.
