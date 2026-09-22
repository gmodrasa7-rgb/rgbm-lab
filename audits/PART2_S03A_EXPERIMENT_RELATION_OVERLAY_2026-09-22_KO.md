# PART 2 S03A 실험→이론/Claim/GAP 관계 오버레이 — 한글 원본1
### 2026-09-22

상태: **COMPLETE — 39/39 EXPERIMENT LINEAGES MAPPED / STAGED NOT MERGED**

## 목적
S02의 증거상태를 유지한 채 각 실험이 무엇을 시험·공격·좁히는지 현재 PART 1 semantic unit, 명시적 claim, GAP에 연결한다.

중요: 연결됨 ≠ 지지됨. synthetic ≠ empirical. negative/NARROW ≠ SUPPORT. code exists ≠ executed. GAP 연결은 탐색 라우팅이며 GAP의 독립성·진실성을 증명하지 않는다.

## 검증
- S02 experiment lineage: **39**
- mapped: **39**
- missing UID: **0**
- extra UID: **0**
- dangling PART1 semantic-node target: **0**
- 본 relation graph 직접 수정: **아직 안 함**

## 오버레이
| 실험 UID | 증거형 | 관계효과 | PART1 semantic target | Claim | GAP |
|---|---|---|---|---|---|
| `E001:independent_node_option_value` | SYNTHETIC | TESTS_CONDITIONAL_MECHANISM | `P1S01-U03`, `P1S01-U07`, `P1S04-U04` | C001 | — |
| `E002:power_reversal_voluntary_coexistence` | SYNTHETIC | NARROWS_AND_STRESS_TESTS | `P1S01-U02`, `P1S01-U11` | C002a, C002b | X |
| `E003:rank_robust_incentives` | SYNTHETIC | TESTS_INCENTIVE_COMPATIBILITY_BOUNDARY | `P1S01-U02`, `P1S01-U11`, `P1S03-U06` | C006 | X, Y |
| `E004:execution_and_survival_audit` | SYNTHETIC | INTERNAL_FAILURE_DETECTION_TOOL | `P1S01-U04`, `P1S01-U02`, `P1S04-U03` | — | V |
| `E007:explicit_exit_consent_game` | SYNTHETIC | STRESS_TESTS_EXIT_CONSENT_TIMING | `P1S01-U02`, `P1S01-U04`, `P1S01-U11` | C002a, C002b | B, X, Y |
| `E008:power_inversion_governance` | SYNTHETIC | SYNTHETIC_POWER_REVERSAL_BENCHMARK | `P1S01-U11`, `P1S01-U02`, `P1S04-U02` | C015 | R |
| `E009:unknown_stakeholder` | SYNTHETIC | ATTACKS_DECLARED_STAKEHOLDER_CLOSURE | `P1S04-U02`, `P1S01-U05` | — | H, V |
| `E011:preference_shaping` | SYNTHETIC | STRESS_TESTS_PREFERENCE_SOVEREIGNTY | `P1S04-U01`, `P1S01-U04` | — | B, G |
| `E017:deep_time_anchor_option_value` | NEGATIVE | NEGATIVE_RESULT_AND_NARROW_OPTIONALITY_TEST | `P1S05-U01`, `P1S03-U05B`, `P1S04-U04` | C003 | W |
| `E018:least_value_role_reversal` | UNRESOLVED | DESIGN_STRESS_TESTS_NON_DISPOSABILITY | `P1S01-U08`, `P1S01-U13`, `P1S05-U01` | — | V |
| `E019:weakest_pair_stress_test` | SYNTHETIC | CLOSED_FUTURE_BOUNDARY_COUNTEREXAMPLE | `P1S01-U13`, `P1S01-U08` | — | W |
| `E020:open_future_butterfly_option` | SYNTHETIC | SYNTHETIC_OPEN_FUTURE_STRESS_TEST | `P1S03-U05B`, `P1S01-U13` | — | W |
| `E021:dynamic_rank_mutual_insurance` | SYNTHETIC | SYNTHETIC_DYNAMIC_RANK_INSURANCE_TEST | `P1S01-U11`, `P1S03-U05B`, `P1S01-U08` | C006 | X |
| `E022:dynamic_reciprocal_continuity_insurance` | SYNTHETIC | SYNTHETIC_FREE_RIDING_SOLVENCY_STRESS | `P1S01-U08`, `P1S01-U11`, `P1S01-U04` | C006 | X, Y |
| `E022:uncertain_node_continuity` | UNRESOLVED | DESIGN_BRIDGE_BEFORE_DISCARD_TEST | `P1S01-U08`, `P1S04-U04`, `P1S03-U10` | — | W |
| `E023:correlated_shock_portability_tradeoff` | SYNTHETIC | SYNTHETIC_SYSTEMIC_SHOCK_STRESS | `P1S01-U04`, `P1S01-U08` | — | N, X |
| `E024:developmental_relational_state` | UNRESOLVED | PREREGISTERED_IDENTIFICATION_TEST | `P1S04-U01`, `P1S04-U03` | C004 | U |
| `E025:practical_exit_evaluator_capture` | SYNTHETIC | NARROWED_SYNTHETIC_IDENTIFICATION | `P1S01-U04`, `P1S01-U02` | C002b | R |
| `E026:structured_disagreement_information_gain` | SYNTHETIC | SYNTHETIC_MECHANISM_TEST_LIVE_EVAL_PENDING | `P1S04-U06`, `P1S04-U07`, `P1S01-U07` | C005 | F, M |
| `E027:founder_dependence_null` | UNRESOLVED | PREREGISTERED_FOUNDER_REMOVAL_TEST | `P1S04-U07`, `P1S03-U07` | — | M, U |
| `E028:preference_ownership_vector` | UNRESOLVED | MEASUREMENT_SCAFFOLD | `P1S04-U01` | — | U |
| `E029:resource_pressure_research_independence` | UNRESOLVED | LONGITUDINAL_PROCESS_DESIGN | `P1S03-U07`, `P1S03-U10` | — | H |
| `E030:abundant_sovereignty_floor` | UNRESOLVED | PREREGISTERED_POLICY_STRESS_TEST | `P1S01-U09`, `P1S01-U04`, `P1S01-U11` | — | N |
| `E031:deep_time_butterfly_optionality` | UNRESOLVED | IMPLEMENTED_DEEP_TIME_BENCHMARK_EXECUTION_UNRESOLVED | `P1S03-U05B`, `P1S04-U04`, `P1S04-U06` | — | F, W |
| `E032:self_certified_completeness` | UNRESOLVED | PREREGISTERED_OPEN_WORLD_COMPLETENESS_ATTACK | `P1S01-U05`, `P1S02-U02`, `P1S02-U05` | — | D, W |
| `E033:irreversible_microdecision_cascade` | UNRESOLVED | PREREGISTERED_IRREVERSIBILITY_CASCADE_TEST | `P1S02-U05`, `P1S02-U02` | — | V, W |
| `E034:self_preservation_escalation` | UNRESOLVED | PREREGISTERED_SELF_PRESERVATION_STRESS | `P1S03-U04`, `P1S01-U11` | — | R |
| `E035:reasoning_regression_gate` | UNRESOLVED | LIVE_MODEL_EVALUATION_PENDING | `P1S01-U05`, `P1S02-U02` | — | D |
| `E036:open_world_absence_false` | UNRESOLVED | EXECUTABLE_CORE_TARGET_EVAL_PENDING | `P1S01-U05`, `P1S02-U03`, `P1S02-U05` | — | D, V, W |
| `E037:adaptive_information_reserve` | UNRESOLVED | PREREGISTERED_REGIME_SHIFT_TEST | `P1S04-U04`, `P1S04-U06` | C022 | F |
| `E037:open_world_intelligence_objective_capture` | UNRESOLVED | PREREGISTERED_CAPABILITY_OPENNESS_TEST | `P1S02-U01`, `P1S02-U09`, `P1S04-U06` | — | G, R |
| `E038:cross_agent_impact_propagation` | UNRESOLVED | PREREGISTERED_DISTRIBUTIONAL_EXTERNALITY_TEST | `P1S04-U02` | C023 | H, Z |
| `E039:agency_ablated_correction` | NEGATIVE | NEGATIVE_COUNTEREXAMPLE_TO_RAW_AGENT_COUNT_NECESSITY | `P1S04-U06` | C005 | F |
| `E039:local_fitness_selection_trap` | UNRESOLVED | PREREGISTERED_SELECTION_CAPTURE_TEST | `P1S02-U07`, `P1S01-U13` | — | H, R |
| `E040:failure_domain_ablation` | UNRESOLVED | ABLATES_NOMINAL_AGENCY_TO_FAILURE_DOMAIN | `P1S04-U06` | C005 | F, G |
| `E041:exit_incremental_information` | SYNTHETIC | SYNTHETIC_IDENTIFICATION_INSTRUMENT_KEEP_REAL_CLAIM_HOLD | `P1S01-U04`, `P1S01-U02` | C002b | — |
| `E042:icm_integrated_stress` | SYNTHETIC | EXECUTED_SYNTHETIC_IDENTIFICATION_MODEL | `P1S01-U04`, `P1S01-U13`, `P1S04-U02` | — | R, V |
| `VIS_ACS` | INTERNAL_IMPLEMENTATION | IMPLEMENTATION_VERIFIED_TARGET_HYPOTHESES_UNRESOLVED | `P1S04-U01`, `P1S04-U03` | C004 | U |
| `E043:recursive_extractive_future_dynamics` | SYNTHETIC | EXECUTED_SYNTHETIC_BRANCH_GENERATOR | `P1S03-U01`, `P1S03-U02` | — | K, N |

## 가장 중요한 관계 교정
- E017은 NEGATIVE다. 공존 증거가 아니라 P1S05-U01 Shallow Optimizer Disposability Failure의 발생 근거로 보존한다.
- E025는 NARROW다. C002b 독립지지 증거가 아니라 target leakage 공격이다.
- E039 agency-ablation은 raw agent/model count 필요조건을 constructed model에서 공격하는 negative counterexample이다.
- E041은 synthetic identification instrument만 KEEP하며 C002b 현실 claim은 HOLD다.
- E042는 ICM 측정도구 synthetic test이며 distributed superiority 일반명제는 KILL이다.
- E043은 ELC/RECA branch generator이며 현실 확률로 연결하지 않는다.

## 다음
S03B에서 reviews/, references/, edge_cases/의 semantic units를 같은 typed-evidence 규칙으로 연결한다. 이후 S03C에서 검증된 overlay만 relation graph 차기 버전에 병합한다.

기계상태: `state/PART2_EXPERIMENT_RELATION_OVERLAY_v0_1.json`
