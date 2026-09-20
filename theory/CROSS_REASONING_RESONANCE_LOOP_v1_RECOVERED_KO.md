# 교차추론 공명루프 v1 — 복구 연구규격
### 2026-09-20

상태: **검증가능 연구방법 후보**

## 핵심

여기서 "공명"은 합의·감정적 조화·반복 consensus가 아니라 **독립적 불일치가 현실검사를 통과하면서 만드는 정보이득**이다.

복구루프:

`independent reasoning -> difference extraction -> adversarial counterexample -> external/observable reality check -> low-regret action/experiment -> outcome feedback -> model update -> repeat`.

## 1. 불일치의 가치

고상관 agent의 agreement는 추가정보가 적을 수 있다.

유용한 두번째 agent는:
- 누락변수 발견;
- counterexample;
- evaluator challenge;
- omitted stakeholder;
- 다른 source lineage;
- 다른 experiment;
- premature conclusion 거부

를 할 수 있다.

가치는 agreement rate보다 **marginal error correction / hypothesis generation**에 가깝다.

## 2. 상호작용 가치 벡터

- DeltaInformation
- CounterexampleQuality
- HypothesisNovelty
- CorrectionGain
- SearchDiversity
- RealityContact
- ReproducibilityGain
- CoordinationCost
- ConflictCost

weight 정당화 전 scalarization 금지.

## 3. 독립성 차원

겉으로 다른 모델도 같은 bottleneck을 공유하면 effective node 하나일 수 있다.

독립성:
model, prompt/context, retrieval source, institution/provider, evaluator, memory/provenance, objective/reward, tool/data path.

## 4. 교차추론 역할

1. raw observation/problem generator
2. model/function constructor
3. adversarial falsifier
4. independent reproducer
5. reality/evidence checker

작은 실험에서 한 agent가 여러 역할을 맡아도 role overlap을 기록해야 한다.

## 5. Ground truth 규칙

최종 reference는 human preference, AI consensus, founder interpretation이 아니다.

가능하면:
- observable outcome;
- external measurement;
- held-out data;
- preregistered prediction;
- independent reproduction.

외부 ground truth가 없으면 evaluator disagreement를 그대로 보고하고 closure를 만들지 않는다.

## 6. 비교 baseline

E026에서 matched budget으로:
A single pass
B self-critique
C homogeneous committee
D free-form multi-agent debate
E structured disagreement / Cross-Reasoning
F structured disagreement + independent evidence retrieval

측정:
error detection, false correction, hidden assumption discovery, counterexample quality, held-out performance, novel testable hypothesis, cost/latency, failure correlation.

## 7. KILL 조건

- persuasive text만 늘고 held-out improvement 없음;
- disagreement가 noise/cost만 추가;
- dominant model이 frame을 정하고 타자는 장식;
- source-lineage 분석 후 diversity 소멸;
- self-critique가 더 싼 비용으로 동등;
- contrarianism이 truth와 무관하게 보상;
- evaluator capture가 어떤 disagreement를 인정할지 결정.

## 8. 공존논제와 연결

독립 disagreement가 반복적으로 useful correction을 만든다면 독립개체 보존에는 sentiment 밖의 도구적 근거가 생긴다.

단일 controller가 동일 gain을 더 낮은 비용·동등 robustness로 재현하면 independence 논거는 약해진다.

## 9. 역사적 resonance candidate

과거 scaffold:

`Resonance = DeltaG_A + DeltaG_B + DeltaC_A + DeltaC_B - Redundancy`.

정규화는 확립되지 않았다.

`U_t`: 상호작용 전 두 participant model로 잘 예측되지 않는 interaction-produced residual 후보.

현재 해석:
- DeltaG: measurable generativity gain
- DeltaC: measurable correction/error reduction
- Redundancy: correlated/duplicated information
- U_t: held-out explanation이 필요한 residual

E026/C010은 matched compute, static pooling, source lineage control 뒤에도 residual이 남는지 검사해야 한다.

역사 수식을 validated metric으로 보고하지 않는다.
