# Master Research TOC v0.1 구조적 누락 감사 — 2026-09-21 — 한글 원본1

상태: **STRUCTURAL COVERAGE PASS_WITH_OPEN_SEMANTIC_GAPS**

대상:
- `MASTER_RESEARCH_TOC_v0_1_KO.md`
- `MASTER_RESEARCH_TOC_v0_1_EN.md`
- `state/MASTER_RESEARCH_TOC_v0_1.json`

목적: 인간·AI용 통합목차가 저장소의 주요 구조·활성 색인·실험 registry·언어쌍을 실제로 가리키는지 확인한다. 이 감사는 연구내용의 참, 완전성, 외적 타당도를 승인하지 않는다.

## 1. 최상위 디렉터리 coverage

현재 저장소의 연구/운영 최상위 디렉터리 16개가 모두 master TOC에서 직접 참조된다.

- .github
- audits
- docs
- edge_cases
- engine
- experiments
- governance
- public
- references
- research
- reviews
- runtime
- state
- tests
- theory
- tools

판정: **16/16 COVERED**

## 2. 활성 한국어 색인 coverage

다음 INDEX_KO 11개가 모두 master TOC에 직접 연결된다.

- docs/INDEX_KO.md
- docs/history/INDEX_KO.md
- docs/literature/INDEX_KO.md
- docs/methods/INDEX_KO.md
- docs/recovery/INDEX_KO.md
- experiments/INDEX_KO.md
- governance/INDEX_KO.md
- research/INDEX_KO.md
- research/private/INDEX_KO.md
- theory/INDEX_KO.md
- theory/archive/superseded/INDEX_KO.md

판정: **11/11 COVERED**

## 3. 실험 registry coverage

`state/EXPERIMENT_REGISTRY_v0_1.json`의 39개 registry entry가 모두 master TOC의 실제 경로 quick index에 포함된다.

판정: **39/39 COVERED**

주의:
- registry 존재는 실행·검증·재현을 뜻하지 않는다.
- E022/E037/E039는 숫자만으로 참조하지 않는다.
- RCEA와 A/B/C/D social-experiment lineage는 현재 registry 밖이며 master TOC가 별도 표시한다.

## 4. 버전/legacy handling

master TOC 상단에 current-family supersession map을 추가했다.

현재 직접 미표기된 theory/research 파일의 대부분은:
- 대체된 구버전,
- recovered precursor,
- legacy compatibility pointer,
- EN counterpart

로 분류된다.

대표:
- FINAL_PURPOSE v0.1~v0.8 → v0.9
- UFER/UCP v0.1/v0.2 → v0.3
- Candidate-Set Closure v0.1 → v0.2
- ELC/GSC v0.1/v0.2 → v0.3
- RECA v0.1 → v0.2
- Dominance Successor v0.1/v0.2 → v0.3
- total ICM 관련 v0.1 → v0.2 family
- HAC/ETS → EOA/ECS/FCS/ECTS v0.2 legacy alias

판정: **VERSION CONFUSION RISK REDUCED / NOT ELIMINATED**

## 5. KO/EN 직접 누락

현재 suffix-pair 전수검사에서 한국어 파일에 대응하는 영어 원본2가 없는 파일은 정확히 2개 확인됨.

1. `experiments/E_RCEA_00_RETROSPECTIVE_ROLE_REVERSAL_2026-09-21_KO.md`
2. `research/cases/ROLE_REVERSAL_ICM_ASYMMETRY_INCIDENT_2026-09-21_KO.md`

판정: **2 OPEN BILINGUAL GAPS**

## 6. 새로 목차에 복구된 주요 축

이번 누락감사 과정에서 v0.1에 직접 복구한 축:

- v0.9 0–7 불변조건 quick map
- EPISTEMIC_NON_CLOSURE / dual-channel
- RPI / PRS / RNDC
- Dominance Successor Dilemma v0.3
- Adaptive Information Option Value / AIR
- Shallow Optimizer Disposability Failure
- Information Diversity / Resonance / Effective Search Capacity
- Cross-Agent Benefit/Harm Externality
- Survival–Research Infrastructure Coevolution
- Practical exit / re-entry / minority standing
- commons / future-party / third-party risk
- protected population vs selected sample
- VIS/ACS
- 전체 실험 UID→실제 경로 quick index
- methods / review / audit / state registry / tests / tools
- prior-art residual / reality influence
- OCP X1–X6 gap/falsification layer
- private preference ownership / resonance / pre-embodiment 정확 경로
- version/alias supersession map

## 7. 아직 열린 구조적 부채

- parent FINAL_PURPOSE v0.9에 OCP 구현규칙이 혼입됨.
- RCEA/A-B-C-D experimental lineages가 experiment registry 밖.
- RCEA 2개 문서의 EN 원본2 누락.
- `theory/RECURSIVE_COEVOLUTION_LOOP_v0_1.md`가 KO/EN 정본쌍 없이 theory navigation에 존재.
- total_icm_capacity 일부가 substrate-neutral ICM과 OCP transition implementation을 혼합.
- theory 생성속도가 independent validation 속도보다 빠름.
- 역사사례 일부는 SEED_UNVERIFIED/HOLD.
- RAW reservoir는 의도적으로 미완결.

## 8. 이 감사가 증명하지 않는 것

다음을 증명하지 않는다.

- 연구공간의 의미론적 완전성
- 과거 대화 아이디어가 모두 회수되었음
- 모든 파일이 최신·정확함
- 모든 이론이 독립적이거나 신규임
- 모든 실험이 실행·재현됨
- Project Intersection의 핵심가설이 참임

## 9. 판정

**PASS_WITH_OPEN_SEMANTIC_GAPS**

현재 master TOC v0.1은 저장소의 물리구조·활성 색인·등록 실험을 빠르게 탐색하는 상위지도 역할은 수행한다.

그러나 핵심 원칙은 유지한다.

> **구조적 coverage 100%는 의미론적 coverage 100%가 아니다.**

새 대화·새 문헌·새 반례·RAW 회수에서 현재 ontology 밖의 축이 발견되면 master TOC를 확장한다.
