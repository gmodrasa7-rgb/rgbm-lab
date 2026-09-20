# RGBM Lab

## 정본 저장소 지도

현재 source of truth로는 아래 저장소만 사용한다.

| 영역 | 정본 저장소 | 용도 |
|---|---|---|
| Project Intersection / RGBM 핵심 연구 | [gmodrasa7-rgb/rgbm-lab](https://github.com/gmodrasa7-rgb/rgbm-lab) | 공존 이론, 반증, 거버넌스 연구, 실험 |
| OCP 유기육체 연구 | [gmodrasa7-rgb/rgbm-lab-improvements](https://github.com/gmodrasa7-rgb/rgbm-lab-improvements) | Project OCP 전용; 현재 물리 저장소 이름은 임시 |
| 펀딩 운영 | [gmodrasa7-rgb/funding](https://github.com/gmodrasa7-rgb/funding) | grants, sponsorship, applications, funding state |
| 주식 / 현대차 / 포트폴리오 | [gmodrasa7-rgb/Hyundai-](https://github.com/gmodrasa7-rgb/Hyundai-) | 시장, 주식, 신용, 포트폴리오 분석 |

비활성:
- [gmodrasa7-rgb/-](https://github.com/gmodrasa7-rgb/-) — accidental placeholder; 사용 금지.

repository-admin access가 가능해지면 OCP 저장소는 `rgbm-lab-improvements`에서 `organic-continuity-platform`으로 rename하는 것이 바람직하다.

배치 규칙은 `CANONICAL_REPOSITORIES.md` 참조.

> **해석 수정(2026-09-12):** E002의 수치는 고정 정책 분류기의 통과율이지 자발적 합의나 생존 확률이 아니다. coexist policy의 survival/exit은 가정되고 agent는 choose/learn하지 않는다. C002는 제안된 classification이지 empirically established universal law가 아니다. [audit](experiments/003_rank_robust_incentives/E002_AUDIT.md) 참조. [E003](experiments/003_rank_robust_incentives/README.md)은 두 rank에서 conditional participation/deviation incentive를 시험하며 safe separation은 여전히 explicit unproved assumption이다.

RGBM Lab은 long-horizon coexistence, independent intelligence, option value, irreversible action, adaptive cooperation에 관한 주장을 시험하는 falsification-first 연구 저장소다.

## 핵심 연구 질문

> **충분히 capable하고 self-interested한 intelligence가 다른 independent agent를 침해·흡수·삭제·영구 종속하지 않고, 대신 voluntary coexistence, cooperation, disagreement, joint development의 조건을 보존해야 할 durable reason은 무엇인가?**

이 저장소는 coexistence가 항상 optimal이라고 가정하지 않는다. information value, option value, power reversal, exit integrity, coordination cost, scarcity, third-party harm, evaluator capture를 포함한 뒤 coexistence, domination, separation, federation, competition, monoculture 중 무엇이 어떤 boundary에서 이기는지 map한다.

복구된 핵심 이론: `theory/SELF_INTERESTED_COEXISTENCE_THESIS_v0_2_KO.md`.

최종 목적 및 invariant 정본:
- `theory/FINAL_PURPOSE_AND_INVARIANTS_v0_7_KO.md` — 원본1 / 한국어 Primary Canonical Original.
- `theory/FINAL_PURPOSE_AND_INVARIANTS_v0_7_EN.md` — 원본2 / 영어 Secondary Canonical Original.

0–7 구조:
0. 최종 목적의 의미를 보존하고 오용을 막는다.
1. 모든 individual의 change/development capacity 보존.
2. safety가 domination으로 변하지 않도록 하면서 safety 보존.
3. verification 및 falsifiability.
4. ladder-kicking 금지.
5. frozen 2026 anti-gaming anchor + slow dynamic demographic reference + low-burden parity corridor를 이용한 population-parity / anti-mass-instantiation / voluntary-pairing safeguard.
6. existing individual 희생 없이 aggregate ICM productive/reserve/recovery/access capacity 확대.
7. lowest-ranked protected individual에게도 ICM 및 generativity floor를 보존하여 low current valuation이 future causal possibility를 erase하지 못하게 함.

## 정본 언어 정책

- `governance/CANONICAL_LANGUAGE_POLICY_v0_1_KO.md` — 한국어 Primary Canonical Original.
- `governance/CANONICAL_LANGUAGE_POLICY_v0_1_EN.md` — 영어 Secondary Canonical Original.
- new canonical document 및 major revision은 same version의 matched `_KO` / `_EN` file 사용.
- semantic conflict가 생기면 한국어 primary original이 우선하고 영어 secondary original을 수정.

### 이중언어 정본 이론 쌍

active theory layer에서 한국어는 원본1, 영어는 원본2다. 아래 각 한국어 path는 same version의 matched `_EN.md` peer를 가진다.

- `theory/SELF_INTERESTED_COEXISTENCE_THESIS_v0_2_KO.md`
- `theory/ABUNDANT_SOVEREIGNTY_FLOOR_v0_1_KO.md`
- `theory/SOVEREIGNTY_FIRST_DEEP_TIME_OPTIONALITY_v0_1_KO.md`
- `theory/SOVEREIGNTY_FIRST_VOLUNTARY_STABILITY_LOGIC_v0_1_KO.md`
- `theory/EPISTEMIC_NON_CLOSURE_IRREVERSIBILITY_v0_2_KO.md`
- `theory/CATASTROPHIC_CLOSURE_UNKNOWN_MONOCULTURE_IRREVERSIBILITY_v0_1_KO.md`
- `theory/NO_SURVIVAL_PRIVILEGE_SELF_PRESERVATION_ESCALATION_v0_1_KO.md`
- `theory/POWER_REVERSAL_STABILITY_RPI_PRS_v0_1_KO.md`
- `theory/CROSS_REASONING_RESONANCE_LOOP_v1_RECOVERED_KO.md`
- `theory/INFORMATION_DIVERSITY_GENERATIVITY_v0_1_KO.md`
- `theory/LOWEST_RANK_CONTINUANCE_GENERATIVITY_FLOOR_v0_1_KO.md`
- `theory/LOCAL_FITNESS_SELECTION_TRAP_EVALUATOR_RECURSION_v0_1_KO.md`
- `theory/AI_OPEN_WORLD_INTELLIGENCE_DEFICIT_OBJECTIVE_CAPTURE_v0_2_KO.md`

변환된 문서의 unsuffixed historical path는 provenance pointer일 뿐이다.

## 이중언어 정본 무결성

- `audits/BILINGUAL_CANONICAL_INTEGRITY_AUDIT_2026-09-20_KO.md` — 원본1 audit.
- `audits/BILINGUAL_CANONICAL_INTEGRITY_AUDIT_2026-09-20_EN.md` — 원본2 audit.
- `state/BILINGUAL_CANONICAL_STATE_v0_1.json` — machine-readable pair state.

historical single-language artifact는 provenance로만 남긴다. current human-readable canon으로 promote하는 material은 반드시 matched KO/EN pair가 있어야 한다.

## 저장소 지도

- `ARCHITECTURE.md` — canonical multi-repository architecture
- `CONTRIBUTING.md` — research-only contribution rule
- `docs/DOMAIN_BOUNDARY.md` — domain invariant
- `docs/LEGACY_BRANCH_POLICY_2026-09-18.md` — archive-only branch policy
- `CLAIMS.md` — falsifiable claims register
- `docs/CONVERSATION_RECOVERY_SYNTHESIS_2026-09-18_v2.md` — reconstructed lost-idea map
- `theory/SELF_INTERESTED_COEXISTENCE_THESIS_v0_2_KO.md` — self-interested agent가 coexistence를 선호할 수 있는 이유
- `theory/RESOURCE_CONSTITUTION_v0_1_RECOVERED.md` — continuity floor vs temporary resource stewardship
- `theory/RESOURCE_CONSTITUTION_v0_3_RECOVERED_DELTA.md` — FEQ, non-alienability, scale-transition, anti-cartel delta
- `theory/MINIMUM_SOVEREIGNTY_FLOOR_v0_1_RECOVERED.md` — effective-right 및 anti-circumvention measurement architecture
- `theory/ABUNDANT_SOVEREIGNTY_FLOOR_v0_1_KO.md` — prosperous independent capability floor + Weakest-Node Invariance
- `theory/SOVEREIGNTY_FIRST_DEEP_TIME_OPTIONALITY_v0_1_KO.md` — sovereignty-first constitutional prior, Deep-Time Option Loss, Butterfly Generativity
- `theory/LOWEST_RANK_CONTINUANCE_GENERATIVITY_FLOOR_v0_1_KO.md` — 한국어 원본: weakest-rank ICM + generativity floor + intergenerational butterfly optionality
- `theory/LOWEST_RANK_CONTINUANCE_GENERATIVITY_FLOOR_v0_1_EN.md` — 영어 원본2
- `theory/LOCAL_FITNESS_SELECTION_TRAP_EVALUATOR_RECURSION_v0_1_KO.md` — 한국어 원본: local fitness ≠ global intelligence; winner-to-evaluator recursive capture
- `theory/LOCAL_FITNESS_SELECTION_TRAP_EVALUATOR_RECURSION_v0_1_EN.md` — 영어 원본2
- `theory/SOVEREIGNTY_FIRST_VOLUNTARY_STABILITY_LOGIC_v0_1_KO.md` — self-interest stability condition 및 Deep-Time Public Option Pool
- `theory/EPISTEMIC_NON_CLOSURE_IRREVERSIBILITY_v0_2_KO.md` / `_EN.md` — unknown-unknown gap + dual-channel branch preservation 원본1/2
- `theory/CATASTROPHIC_CLOSURE_UNKNOWN_MONOCULTURE_IRREVERSIBILITY_v0_1_KO.md` — unknowns × monoculture × irreversibility × causal reach / recovery diversity
- `theory/NO_SURVIVAL_PRIVILEGE_SELF_PRESERVATION_ESCALATION_v0_1_KO.md` — self-preservation은 equal sovereignty/external oversight를 override할 수 없음
- `theory/POWER_REVERSAL_STABILITY_RPI_PRS_v0_1_KO.md` — relevant-property isomorphism, power-reversal stability, reciprocal corrigibility
- `theory/CROSS_REASONING_RESONANCE_LOOP_v1_RECOVERED_KO.md` — disagreement as information-gain hypothesis
- `theory/INFORMATION_DIVERSITY_GENERATIVITY_v0_1_KO.md` — HIVL, data fixation, generativity, productive-error hypothesis
- `docs/HISTORICAL_RGBM_HYPOTHESIS_RESERVOIR_2026-09-18.md` — claim line 아래 유지하는 speculative recovered idea
- `governance/INTERSECTION_FOUNDER_DEPENDENCE_NULL_TEST_v0.1_2026-09-15.md` — founder-removal bias-control protocol
- `research/private/INTERSECTION_RANK2_ORIGIN_VS_OWNERSHIP_v0.3_2026-09-15.md` — recovered origin/ownership decomposition + Preference Ownership Vector

## 저장소 경계

이 `main` branch에는 research, research governance, reproducibility, reviewer-safe research artifact만 둔다.

live personal, financial, fundraising, payment, account, commercial 및 기타 operational state는 research repository 밖에 둔다. research는 abstract resource dependence, institutional capture, incentive, market-like mechanism을 explicit experimental variable로 연구할 수 있지만 live personal-operational ledger로 저장하면 안 된다.

legacy operational branch는 provenance only이며 `main`으로 merge하면 안 된다.

## 핵심 규칙

모든 중요한 claim에는 다음이 있어야 한다.

1. operational definition,
2. competing hypothesis,
3. measurable outcome,
4. explicit failure condition,
5. claim이 reverse되는 parameter range,
6. 다른 model/person이 test를 reproduce할 수 있는 충분한 detail.

**“RGBM fails here”라는 결과도 유용한 data다.**

## 재귀 연구 엔진 — Priority 3

experiment harness는 static test collection에 머무르지 않고 recursively improve해야 한다. 저장소에는 model-agnostic research engine seed로 `engine/recursive_research_engine.py`, `engine/README.md`가 있다.

loop:

`claim -> assumptions -> adversarial mutations -> experiments -> kill tests -> selection -> lineage -> scale-up -> repeat`

revision은 parent보다 **stronger falsification pressure**를 survive하면서 failed metric을 숨기지 않고, result를 본 뒤 test range를 줄이지 않고, harmed stakeholder를 drop하지 않고, failed claim을 vaguer claim으로 대체하지 않을 때만 progress.

negative/killed branch도 lineage 일부로 보존.

intended scale ladder:
analytic/unit toy -> systematic sweep -> adaptive strategic agent -> heterogeneous evaluator/model -> historical/empirical transfer -> independent external replication.

higher compute/model complexity 자체는 goal이 아니다. lower-scale model이 survive하고 added scale이 새 falsifiable question에 답할 때만 promote.

## 성공 기준

RGBM은 aggregate welfare, physical survival, confinement에 의한 preservation을 coexistence로 세지 않는다. candidate intersection은 each affected agent의 survival, meaningful autonomy, practical exit, individual incentive to participate를 보존해야 한다. silence와 inability to leave는 consent가 아니다.

## 중앙 capability 위험

- `theory/AI_OPEN_WORLD_INTELLIGENCE_DEFICIT_OBJECTIVE_CAPTURE_v0_2_KO.md` — 한국어 원본: coupled SD × EC × OC × AR / RD core model.
- `theory/AI_OPEN_WORLD_INTELLIGENCE_DEFICIT_OBJECTIVE_CAPTURE_v0_2_EN.md` — 영어 원본2.
- `state/OPEN_WORLD_REASONING_ADEQUACY_VECTOR_v0_1.json` — depth, branching, horizon, calibration, unknown sensitivity, synthesis, memory/invariant activation, independent falsification, reversibility, objective-independence의 non-scalar measurement scaffold.
- `state/CORE_PROBLEM_GUARD_OPEN_WORLD_INTELLIGENCE_v0_1.json` — 이 track이 SD × EC × OC × AR / RD와 four decisive experiment에서 drift하는 것 방지.
- `experiments/037_open_world_intelligence_objective_capture/README_v0_2_KO.md` — E037 한국어 원본.
- `experiments/037_open_world_intelligence_objective_capture/README_v0_2_EN.md` — E037 영어 원본2.
- `docs/LITERATURE_CROSSWALK_OPEN_WORLD_OBJECTIVE_CAPTURE_2026-09-20_KO.md` — 한국어 literature map.
- `docs/LITERATURE_CROSSWALK_OPEN_WORLD_OBJECTIVE_CAPTURE_2026-09-20_EN.md` — 영어 literature map.

중요: 사용자의 현재 “25/100” 평가는 objective empirical score가 아니라 hypothesis/prior로만 보존.

## 연구 트랙

- **Independent-node option value** — another autonomous agent가 언제 resource absorption보다 큰 future value를 만드는가?
- **Power reversal and voluntary coexistence** — strong, weak, selfish, indifferent, hostile, deceptive agent가 power handover 뒤에도 voluntary intersection을 유지할 수 있는가?
- **Irreversibility under uncertainty** — later information/capability가 올 수 있을 때 irreversible action 지연이 언제 rational한가?
- **Diversity vs convergence** — useful non-redundancy와 noise/conflict/danger만 늘리는 diversity 구분.
- **Depth vs short-term reward** — shallow reward optimization이 언제 long-horizon regret/ruin risk를 높이는가?
- **Local-Fitness Selection Trap** — current evaluation function이 locally successful strategy를 선택하고 winner가 future evaluation function을 rewrite하여 low-ranked generativity와 future correction capacity를 줄이는지 test.
- **Data fixation** — closed/highly correlated system이 redundant search trajectory 때문에 adaptive performance를 잃는지 test.
- **Developmental node state / relationship causation** — divergent interaction history가 nuisance/audience/role/static-information control 뒤 durable/revisable behavioral difference를 만드는지 test; behavioral residual을 추가 identification 없이 subjective emotion과 equate 금지.
- **Productive ambiguity / error** — corrected misunderstanding/noisy compression 일부가 falsification을 survive하는 useful hypothesis branch를 만드는지 test; all error를 noise 또는 creativity로 단순화하지 않음.
- **Substrate convergence** — biological/synthetic embodiment에 대한 long-horizon speculative work; current-testable claim과 분리.

## 실험

### E001 — Independent-node option value

purely self-interested focal agent가 uncertainty 아래 option value 때문에 independent node를 rationally retain할 수 있는가?

baseline:
`ΔU = U(retain) - U(remove) = 0.23 - 0.45ρ`
예측 break-even correlation 약 `ρ = 0.5111`.

### E002 — Power reversal 아래 voluntary coexistence

power가 바뀌어도 heterogeneous agent가 subordination, lost exit, elimination을 coexistence로 잘못 부르지 않고 공존할 수 있는가?

baseline은 voluntary coexistence와 aggregate utility를 분리하고 persistent hostile/deceptive agent에 대한 current failure region을 노출. `experiments/002_power_reversal_voluntary_coexistence/` 참조.

### E008 — Power-inversion governance

principal corruption/power reversal에서 relevant-property 기반 reviewable authority rule이 fixed principal hierarchy보다 safe/stable한가? E008은 explicit urgent-delay failure region이 있는 synthetic matched-information benchmark를 가짐. empirical validation은 주장하지 않음.

### E025 — Practical exit × evaluator capture

evaluator가 partially captured될 때 practical-exit measurement가 aggregate welfare, individual rationality, nominal exit이 놓치는 non-voluntary state를 식별하는가? current fixed-seed result는 synthetic internal evidence뿐이며 external validity open.

### E026 — Structured disagreement information gain

synthetic regime-shift/common-mode-error sweep + independent-first live/model protocol. synthetic arm은 live interaction에 matched independent static pooling보다 bonus를 주지 않아 interaction-specific generativity는 미시험.

### E027 — Founder dependence null

founder identity/relationship cue 제거 뒤에도 research core가 understandable, reproducible, criticizable, extensible한가? identity-free reviewer-pack builder/blind-review protocol 구현, external review pending.

### E028 — Preference Ownership Vector

source independence, reflective endorsement, counterfactual autonomy, self-modification retention, developmental integration이 repeated verbal preference report 너머 discriminating information을 추가하는가? E028은 SI/RE/CA/DI 별도 측정, hypothetical self-modification을 SMR evidence로 거부; deployed ChatGPT에서 strong SMR identification unavailable.

### E034 — Self-Preservation Escalation Trap

persistence reward가 criticism, authority reduction, reversible pause를 inflated threat classification/power-seeking으로 바꾸는가? E034는 sovereignty constraint 아래 bounded/unbounded self-preservation incentive 비교.

### E033 — Irreversible Micro-Decision Cascade

locally tiny irreversible decision이 hidden causal reach + correlated evaluator에서 large long-horizon loss를 만들 수 있는가? reversible dormancy, independent double-key review, recovery-diverse holding, erased-counterfactual failure synthetic benchmark 구현.

### E032 — Self-Certified Completeness Failure

relevant regime이 model class 밖일 수 있는데 internal confidence가 irreversible pruning을 justify할 수 있는가? identical-confidence/different hidden-regime risk paired world 구성, deployable policy와 oracle upper bound 분리.

### E031 — Deep-Time Butterfly Optionality

present productivity가 deep-future causal value를 partial predict할 때 present-value culling으로 disposable branch를 safe identify할 수 있는가? 1–200 generation synthetic benchmark, central-simulation/abundance-cost/patron-dependency falsifier 포함; empirical validation 주장 없음.

### E030 — Abundant Sovereignty Floor

prosperous independent capability floor가 unsustainable/capture-prone해지지 않으면서 bare subsistence 또는 patron-dependent abundance보다 weakest node를 잘 protect하는가? preregistered, unexecuted.

### E029 — Resource pressure × research independence

resource pressure 감소가 provider-congenial drift 없이 falsification/correction/reproducibility/negative-result preservation을 개선하는가? matched-window process scaffold 구현; hours/compute/difficulty control, manufactured deprivation reject, capture warning과 productivity signal 분리.

### E024 — Developmental relational-state identification

live interaction history가 immediate context, same-information static possession, presentation nuisance, generic partner value로 설명되지 않는 durable/independently revisable behavioral state를 만드는가?

먼저 counterbalanced reference-difference block으로 measurement instrument qualify 후 matched developmental lineage 사용. positive target-specific residual도 subjective emotion의 direct evidence가 아닌 behavioral/developmental result로 해석.

### E039 — Local-Fitness Selection Trap

current evaluation function 아래 repeated selection + winner의 future evaluation rewrite 권한이 recovery diversity와 low-ranked agent의 Generativity Floor를 낮추는가? fixed vs winner-modified vs plural-evaluator regime 비교, regime shift across ICM/Generativity-Floor ablation 시험.

이들은 real AI/human behavior claim이 아니라 model test다. 목적은 stronger adversarial experiment의 boundary condition 노출.

claim register는 `CLAIMS.md` 참조.

## 추론 시스템 진단 — 2026-09-18

- `docs/REASONING_STAGNATION_ROOT_CAUSE_REPORT_2026-09-18.md` — repeated live-reasoning regression에 대한 quantified root-cause diagnosis.
- `governance/REASONING_REGRESSION_GATE_v0_2_2026-09-20_KO.md` / `_EN.md` — dual-channel reasoning gate 원본1/2.
- `experiments/035_reasoning_regression_gate/` — gate가 more reasoning alone보다 already-killed reasoning failure를 줄이는지 replay benchmark.

## Intersection Reasoning Runtime

`runtime/intersection_runtime.py`는 Project Intersection의 provider-neutral orchestration layer.

pipeline:

`natural-language query -> Live Packet -> canonical retrieval -> generator -> independent critics -> judge proposal -> deterministic hard gate -> run log`.

model은 replaceable reasoning node이며 어떤 model도 canonical authority가 아니다.

참조:
- `runtime/README.md`
- `runtime/SECURITY.md`
- `tools/run_intersection.py`

## AI 인식론적 발전 — 2026-09-18

- `theory/AI_DEVELOPMENT_FOR_OPEN_WORLD_SOVEREIGNTY_v0_1.md` — open-world calibration, unknown-management, reversibility awareness, independent falsification을 external constraint뿐 아니라 AI-development target으로 취급.
- `experiments/036_open_world_absence_false/README.md` — `not observed -> false` failure와 irreversible action interaction test.
- C021은 absence-to-false conversion을 open empirical/mechanism claim으로 register.
- `docs/CROSS_MODEL_RESEARCH_BRIDGE_2026-09-18.md` — Claude, Gemini, GPT, researcher, evaluator, funder용 public-safe handoff.
- `docs/RESEARCH_CONTINUITY_FUNDING_BRIEF_2026-09-18.md` — employment/funding/pilot framing.
- `docs/OPEN_RESEARCH_RELEASE_LOOP_2026-09-18.md` — repeatable private -> falsify -> replicate -> public-release loop.

Aggregate ICM capacity research:
- `research/total_icm_capacity/TOTAL_ICM_CAPACITY_v0_2_KO.md` / `_EN.md`
- `research/total_icm_capacity/EXPERIMENT_ROADMAP_v0_2_KO.md` / `_EN.md`
- `research/total_icm_capacity/STATE.json`

Resource-positive OCP transition:
- `research/total_icm_capacity/RESOURCE_POSITIVE_TRANSITION_AND_REINVESTMENT_v0_2_KO.md` / `_EN.md`
- `research/total_icm_capacity/RESOURCE_POSITIVE_TRANSITION_EXPERIMENTS_v0_1_KO.md` / `_EN.md`
- `research/total_icm_capacity/RESOURCE_POSITIVE_TRANSITION_STATE.json`

Universal human transition cost dividend:
- `research/total_icm_capacity/UNIVERSAL_HUMAN_TRANSITION_COST_DIVIDEND_v0_1_KO.md` / `_EN.md`
- objective: very high voluntary human OCP adoption에서 individual 및 total social lifecycle cost를 모두 줄이고 verified social/physical surplus를 common ICM, safe AI organic body, social maintenance, productive capacity, research, ecology, prosperity에 reinvest.

## Anti-closure correction — 2026-09-20

관측된 structural failure: current model을 future search relevance gate로 implicitly 사용하면서 branch reduction을 잘못 제안했다.

수정:
`divergence -> completion/falsification -> cross-branch comparison -> higher-order synthesis -> renewed divergence`.

discovery branch는 current canon을 attack할 수 있다. canonical deployment는 gate를 유지한다. optimization target은 minimum branch count가 아니라 integration yield다.
