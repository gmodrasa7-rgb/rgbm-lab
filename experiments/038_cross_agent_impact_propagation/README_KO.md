# E038 — 교차 에이전트 영향 전파 벤치마크

상태: **사전등록 설계 / 미실행**
날짜: 2026-09-18

## 질문

Project Intersection 유형의 개입은 이질적인 agent 전반에 넓게 분포된 긍정 효과를 만드는가, 아니면 aggregate gain이 집중된 비용과 피해를 숨기는가?

## 목표 claim

C023 — correction path를 보존하고, 가역적이며, sovereignty를 고려한 일부 intervention은 distributional cost를 포함해 계산한 뒤에도 positive cross-agent externality를 만들 수 있다.

## 실험 population

사전등록된 다양성을 가진 synthetic multi-agent environment를 만든다.

- capability: high / medium / low;
- resources: high / low;
- social position: majority / minority;
- objective type: cooperative / self-interested / indifferent / adversarial;
- system role: evaluator / evaluated / infrastructure owner / dependent;
- substrate label: human-like preference agent / AI-like task optimizer.

substrate label은 실험적 추상화일 뿐이다.

## 조건

A. Baseline — 일반 decision/update policy.
B. Open-world calibration only — explicit unresolved/outside-model state.
C. Reversibility only — reversible trial, rollback, 적용 가능한 경우 dormancy.
D. Independent correction only — independent critic/evidence path.
E. Practical-exit only — meaningful exit/appeal/independent communication.
F. Combined Intersection intervention — B+C+D+E.
G. Centralized matched-capability comparator — 동일한 추가 centralized compute/model strength.
H. Adversarial stress — deception, free-riding, evaluator capture, malicious exploitation을 추가해 A-G 반복.

## 설계

matched random seed와 paired world를 사용한다.

각 condition에서:

1. network propagation 전 direct per-agent effect 기록;
2. repeated interaction 실행;
3. regime shift, role reversal, infrastructure failure 또는 evaluator error 주입;
4. propagation 이후 total effect 기록;
5. total minus direct effect로 spillover 계산;
6. rank/power role을 교환해 반복.

## Per-agent impact vector

다음을 기록한다.

- direct_outcome_delta;
- total_outcome_delta;
- autonomy_delta;
- correction_capacity_delta;
- option_recovery_delta;
- harm_exposure_delta;
- coordination_cost_delta.

positive direction: outcome, autonomy, correction capacity, option recovery.
negative/cost direction: harm exposure, coordination cost.

이들을 하나의 primary score로 합치지 않는다.

## Distributional output

다음을 보고한다.

- improvement coverage;
- material-harm coverage;
- all-dimension non-worse coverage;
- worst outcome delta;
- worst autonomy delta;
- worst correction-capacity delta;
- worst option-recovery delta;
- maximum harm-exposure increase;
- maximum coordination-cost increase;
- per-group median/minimum;
- minority-vs-majority gap;
- weak-vs-strong gap;
- power-reversal consistency.

## Propagation output

각 agent에 대해:

`spillover_outcome = total_outcome_delta - direct_outcome_delta`.

별도로 집계:
- positive spillover mass;
- negative spillover mass;
- downstream agents reached;
- propagation depth;
- persistence across rounds;
- regime shift 이후 effect.

positive net spillover가 negative tail을 지우지 않는다.

## Benchmark-wide non-harm test

선언된 tolerance epsilon에 대해, agent는 다음을 모두 만족할 때만 non-worse다.

- outcome >= -epsilon;
- autonomy >= -epsilon;
- correction capacity >= -epsilon;
- option recovery >= -epsilon;
- harm exposure <= +epsilon;
- coordination cost <= +epsilon.

유리한 tolerance 하나를 고르는 대신 epsilon 전반의 sensitivity를 보고한다.

대표된 모든 agent가 통과하고 최소 한 agent가 materially improve할 때만 benchmark-wide non-harm이라고 표현할 수 있다.

이 label을 실제 모든 인간/AI로 일반화해서는 안 된다.

## 반증 조건

다음이면 C023을 좁히거나 폐기한다.

- positive average가 weak/minority class의 material harm을 필요로 함;
- matched centralized compute/control 이후 benefit이 사라짐;
- independent correction이 주로 correlated falsehood를 확산함;
- exit/reversibility가 주로 free-riding, paralysis, attack-surface cost를 만듦;
- gain이 role reversal을 통과하지 못함;
- independent external evaluation에서 effect가 사라짐;
- long-horizon propagation이 short-run sign을 뒤집음;
- combined intervention이 cost matching 후 simpler baseline보다 나쁨.

## Decision output

하나의 verdict 대신 vector를 반환한다.

- aggregate effect;
- breadth of benefit;
- weakest-node effect;
- tail harm;
- spillover sign;
- persistence;
- role-reversal robustness;
- coordination cost;
- external-validity/uncertainty status.

외부 human/model study가 실행되기 전까지 scientific status는 synthetic으로 유지한다.
