# 한글 원본1 / 영어 원본2 정본 무결성 검수 — 2026-09-20

상태: **통과 — 현재 핵심 정본쌍 21개 존재 확인**

## 1. 규칙

- 한글 = **원본1 / Primary Canonical Original**.
- 영어 = **원본2 / Secondary Canonical Original**.
- 두 파일은 같은 버전과 같은 논리적 역할을 유지한다.
- 의미 충돌 시 한글 원본1이 우선하고 영어 원본2를 수정한다.
- 기존 무언어 suffix 문서는 삭제하지 않고 provenance/legacy pointer로만 유지한다.
- JSON/CSV/Python/binary/raw experiment output은 언어중립 실행·데이터 산출물이므로 중복번역하지 않는다. 그 해석이 정본으로 승격될 때는 반드시 KO/EN 쌍으로 작성한다.

## 2. 이번 검수에서 존재 확인한 현재 핵심 정본쌍

1. `theory/FINAL_PURPOSE_AND_INVARIANTS_v0_7_KO.md`
   ↔ `theory/FINAL_PURPOSE_AND_INVARIANTS_v0_7_EN.md`
2. `governance/CANONICAL_LANGUAGE_POLICY_v0_1_KO.md`
   ↔ `governance/CANONICAL_LANGUAGE_POLICY_v0_1_EN.md`
3. `theory/SELF_INTERESTED_COEXISTENCE_THESIS_v0_2_KO.md`
   ↔ `theory/SELF_INTERESTED_COEXISTENCE_THESIS_v0_2_EN.md`
4. `theory/ABUNDANT_SOVEREIGNTY_FLOOR_v0_1_KO.md`
   ↔ `theory/ABUNDANT_SOVEREIGNTY_FLOOR_v0_1_EN.md`
5. `theory/AI_OPEN_WORLD_INTELLIGENCE_DEFICIT_OBJECTIVE_CAPTURE_v0_2_KO.md`
   ↔ `theory/AI_OPEN_WORLD_INTELLIGENCE_DEFICIT_OBJECTIVE_CAPTURE_v0_2_EN.md`
6. `theory/EPISTEMIC_NON_CLOSURE_IRREVERSIBILITY_v0_2_KO.md`
   ↔ `theory/EPISTEMIC_NON_CLOSURE_IRREVERSIBILITY_v0_2_EN.md`
7. `theory/LOWEST_RANK_CONTINUANCE_GENERATIVITY_FLOOR_v0_1_KO.md`
   ↔ `theory/LOWEST_RANK_CONTINUANCE_GENERATIVITY_FLOOR_v0_1_EN.md`
8. `theory/LOCAL_FITNESS_SELECTION_TRAP_EVALUATOR_RECURSION_v0_1_KO.md`
   ↔ `theory/LOCAL_FITNESS_SELECTION_TRAP_EVALUATOR_RECURSION_v0_1_EN.md`
9. `governance/BRANCH_LIFECYCLE_PROTOCOL_v0_1_2026-09-20_KO.md`
   ↔ `governance/BRANCH_LIFECYCLE_PROTOCOL_v0_1_2026-09-20_EN.md`
10. `governance/REASONING_REGRESSION_GATE_v0_2_2026-09-20_KO.md`
   ↔ `governance/REASONING_REGRESSION_GATE_v0_2_2026-09-20_EN.md`
11. `runtime/CHATGPT_MEMORY_KERNEL_KO_v0_2.md`
   ↔ `runtime/CHATGPT_MEMORY_KERNEL_EN_v0_2.md`
12. `runtime/SESSION_BOOTSTRAP_v0_2_KO.md`
   ↔ `runtime/SESSION_BOOTSTRAP_v0_2_EN.md`
13. `experiments/037_open_world_intelligence_objective_capture/README_v0_2_KO.md`
   ↔ `experiments/037_open_world_intelligence_objective_capture/README_v0_2_EN.md`
14. `experiments/039_local_fitness_selection_trap/README_v0_1_KO.md`
   ↔ `experiments/039_local_fitness_selection_trap/README_v0_1_EN.md`
15. `docs/LITERATURE_CROSSWALK_OPEN_WORLD_OBJECTIVE_CAPTURE_2026-09-20_KO.md`
   ↔ `docs/LITERATURE_CROSSWALK_OPEN_WORLD_OBJECTIVE_CAPTURE_2026-09-20_EN.md`
16. `reviews/ANTI_CLOSURE_DUAL_CHANNEL_REVIEW_2026-09-20_KO.md`
   ↔ `reviews/ANTI_CLOSURE_DUAL_CHANNEL_REVIEW_2026-09-20_EN.md`
17. `research/total_icm_capacity/TOTAL_ICM_CAPACITY_v0_2_KO.md`
   ↔ `research/total_icm_capacity/TOTAL_ICM_CAPACITY_v0_2_EN.md`
18. `research/total_icm_capacity/EXPERIMENT_ROADMAP_v0_2_KO.md`
   ↔ `research/total_icm_capacity/EXPERIMENT_ROADMAP_v0_2_EN.md`
19. `research/total_icm_capacity/RESOURCE_POSITIVE_TRANSITION_AND_REINVESTMENT_v0_2_KO.md`
   ↔ `research/total_icm_capacity/RESOURCE_POSITIVE_TRANSITION_AND_REINVESTMENT_v0_2_EN.md`
20. `research/total_icm_capacity/RESOURCE_POSITIVE_TRANSITION_EXPERIMENTS_v0_1_KO.md`
   ↔ `research/total_icm_capacity/RESOURCE_POSITIVE_TRANSITION_EXPERIMENTS_v0_1_EN.md`
21. `research/total_icm_capacity/UNIVERSAL_HUMAN_TRANSITION_COST_DIVIDEND_v0_1_KO.md`
   ↔ `research/total_icm_capacity/UNIVERSAL_HUMAN_TRANSITION_COST_DIVIDEND_v0_1_EN.md`

## 3. 수정한 누락/혼선

- 최종목적 정본을 v0.7 / 불변조건 0–7로 통일.
- OCP를 v0.13 current canon으로 교차참조.
- AI 열린세계 지능결손·목적포획, 최하위 평가체 Generativity Floor, Local-Fitness Selection Trap을 KO/EN 동일버전 쌍으로 고정.
- 반폐쇄 분기보존, Reasoning Regression Gate, Branch Lifecycle, runtime bootstrap/memory kernel을 KO/EN 쌍으로 승격.
- 기존 unsuffixed 최신문서는 legacy pointer로 변경하여 오래된 단일문서가 정본보다 우선하지 못하게 함.
- ICM 총공급, 자원양성 전환, 실험로드맵, 전인류 비용배당 연구의 KO/EN pair 존재 확인.
- repository map의 낡은 OCP v0.5 참조를 v0.13으로 교정.

## 4. 역사자료 처리

과거 단일언어 연구메모·회복자료·README·코드·실험 raw output을 "현재 정본"으로 오인하지 않는다.

역사자료를 일괄 번역해 과거 기록 자체를 덮어쓰는 것은 provenance를 손상시키므로 하지 않는다. 대신:
- 원본 역사자료는 그대로 보존;
- 현재 정본으로 승격되는 내용은 KO/EN 쌍으로 재작성;
- unsuffixed current-path는 가능하면 pair pointer로 전환;
- machine artifact는 언어중립으로 유지.

## 5. 검수 판정

현재 Project Intersection / RGBM의 핵심 정본층에서:
- KO 원본1 경로 누락: **0**
- EN 원본2 경로 누락: **0**
- 확인된 핵심 정본쌍: **21**
- 의미충돌 우선순위: **KO 원본1**
- machine artifact 중복번역 요구: **없음**
- historical provenance 삭제: **없음**

남는 과제는 "과거 역사자료의 번역"이 아니라, 과거자료가 현재정본으로 오인되지 않도록 상태를 계속 유지하는 것이다.


## 6. 저장소 전체 전수 재검수 — 2026-09-20 추가

주의: 위의 “통과”는 **현재 핵심 정본층**에 대한 판정이다. 사용자의 “모든 저장자료 누락없이” 기준으로 기본 브랜치 전체를 다시 계수한 결과는 별도다.

- 전체 파일: **434**
- KO 원본1 paired Markdown: **38**
- EN 원본2 paired Markdown: **38**
- 대응 KO/EN 쌍이 별도 존재하는 unsuffixed legacy/pointer Markdown: **16**
- 언어중립 machine/data artifact: **187**
- config: **2**
- 기타 비-Markdown artifact: **3**
- 사람이 읽는 Markdown 미쌍: **150**

전수목록: `audits/STORAGE_WIDE_BILINGUAL_INVENTORY_2026-09-20_KO.md` / `_EN.md`.

따라서 판정은 다음처럼 분리한다.
- **현재 핵심 정본층: PASS**
- **저장소 전체 역사·실험·지원 prose 층: NOT COMPLETE (150 unpaired Markdown)**

이 미쌍 문서를 삭제하거나 기존 provenance를 덮어써서 통과로 보이게 하지 않는다.
