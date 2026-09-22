# PART 1 S14A — research/ 전수 의미검수 — 한글 원본1
### 2026-09-22

상태: **COMPLETE FIRST-PASS CENSUS / 56 paths / 가설 진실성 검증 아님**

## 결론

`research/` 56개 경로를 파일 수가 아니라 **연구프로그램·수명주기·증거역할**로 재분류했다.

핵심은 다음이다.

- 현재 연구 프로그램: ICM Stress, ELC/GSC, UFER/UCP, Aggregate ICM Capacity, ABCD 장기사회체제.
- 관측 사례: Role-Reversal ICM Asymmetry incident 1개.
- private/noncanonical 장기연구: 15개.
- navigation/state/pointer/archive는 연구결과와 분리.
- **미실행 설계·큐를 실험결과로 세지 않는다.**
- **case synthesis를 이론 증명으로 세지 않는다.**
- **machine state를 evidence로 세지 않는다.**

기계판독 정본: `state/RESEARCH_PROGRAM_CENSUS_v0_1.json`.

## 프로그램별 판정

### R-A — ICM Stress
KO/EN 2개. **CURRENT / STRESS TEST FRAMEWORK / UNEXECUTED**.

ICM을 정상상태 snapshot이 아니라 denial, correlated failure, false sanction, resource shock, rank/power reversal, combined shock 아래서 검증한다.

판정: **KEEP AS ACTIVE RESEARCH FRAMEWORK**.

### R-B — Aggregate ICM Capacity / Resource-Positive Transition
24개.

현재 본문:
- Aggregate ICM Capacity v0.2 KO/EN.
- Resource-Positive Transition & Reinvestment v0.2 KO/EN.
- Experiment Roadmap v0.2 KO/EN.
- Resource-Positive Transition Experiments v0.1 KO/EN.
- Universal Human Transition Cost Dividend v0.1 KO/EN.

구 v0.1 3개 family의 root KO/EN 6개는 pointer, archive KO/EN 6개는 historical body다.
JSON 2개는 machine state이며 증거가 아니다.

중요 경계:
OCP 의존 연구는 **OCP가 resource-positive라는 사실을 전제된 진실로 취급하지 않는다.** lifecycle, bottleneck, rebound, externality, capture 조건을 실패가능한 가설로 둔다.

판정: **KEEP / lifecycle clean**.

### R-C — Private long-horizon research
15개.

- index 2.
- private ELC source map 1: **DO NOT PUBLISH**.
- OCP cross-domain pointer 2.
- flat compatibility pointer 5.
- 분류된 실제 private 연구 5.

현재 private 실제 연구 중 human-readable 4개는 **HISTORICAL_EN_ONLY**이므로 현재 정본으로 승격하지 않는다. 한국어 원본1 language gate가 남아 있다.
Preference Ownership test-pack JSON은 **PRIVATE / UNEXECUTED**.

판정: **KEEP PRIVATE / NON-CANONICAL**.

### R-D — UFER/UCP
4개.

- concept report KO/EN: 현재 이론을 지원하는 연구보고서.
- high-information test queue KO/EN: **UNEXECUTED**.

판정: **KEEP SUPPORTING RESEARCH**, theory canon과 결과 evidence를 분리.

### R-E — ELC/GSC
6개.

- mechanism test program KO/EN: **PREREGISTRATION CANDIDATE / UNEXECUTED**.
- historical cases v0.2 KO/EN: **CURRENT PUBLIC-ANONYMIZED CASE SYNTHESIS / NOT PROOF**.
- v0.1 KO/EN: v0.2 이전 historical predecessor인데 현재 파일 상단에 명시적 superseded 표지가 없다.

따라서 v0.1은 삭제하지 않지만 **lifecycle notice debt**로 기록한다.

판정: **KEEP v0.2 current / v0.1 historical predecessor**.

### R-F — Role-Reversal ICM Asymmetry Incident
KO 1개.

상태가 이미 정확하다:
**OBSERVED PROCESS INCIDENT / CASE STUDY / CAUSAL MECHANISM UNRESOLVED**.

현재 결함:
영어 원본2가 없다. 따라서 **BILINGUAL DEBT**.

### R-G — ABCD Long-Horizon Social-System Experiment
KO/EN 2개.

2,000년 서술은 수치결과가 아니라 인과가설이라고 문서 자체가 명시한다.

판정: **KEEP AS INDEPENDENT SIMULATION DESIGN / UNEXECUTED**.
기존 theory/ICM/OCP의 증명문서로 사용하지 않는다.

## 새로 발견한 구조적 문제

1. `research/INDEX_*.md`가 ELC/GSC, Role-Reversal case, ABCD 사회실험을 직접 노출하지 않았다.
2. ELC case v0.1은 v0.2가 있는데도 visible superseded notice가 없어 lifecycle 오독 가능성이 있다.
3. Role-Reversal case는 KO만 있어 KO Original1 / EN Original2 규칙에 미달한다.
4. private historical human-readable 4개는 EN-only language gate가 그대로 남아 있다.
5. `research/private/ELC_ENTITY_SOURCE_MAP_v0_1.json`은 현재 분류대로 공개용 자료가 아니며 공개 case와 분리 유지해야 한다.

## 중복 검수

현재 `research/` 56개 blob에서 **byte-identical duplicate blob group은 0**이었다.

이는 의미중복이 없다는 뜻이 아니다.
pointer/archive/current body는 내용·역할이 다르므로 SHA가 다를 수 있다.

## S14A 판정

- 56/56 경로 프로그램·lifecycle 분류: **PASS**
- unclassified path: **0**
- active design을 result로 잘못 승격: **0**
- navigation omission: **3 program families**
- bilingual debt: **Role-Reversal case 1 + private historical language gates**
- lifecycle notice debt: **ELC cases v0.1 KO/EN**

다음:
1. index omission 수정.
2. ELC v0.1 lifecycle 명시.
3. Role-Reversal EN Original2 생성.
4. private language-gate는 별도 S14A-P microbatch에서 원문 전체 검수 후 처리.
5. 그 뒤 PART 1 theory/archive/root census(S14B/S14C)로 이동.
