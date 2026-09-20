# 저장소 분류·탐색 감사 — 2026-09-21 — 한글 원본1

상태: **PASS_WITH_REMAINING_DEBT**

## 목적

Project Intersection / RGBM 자료실을 다음 우선순위로 정리했다.

1. 주 목적에 맞는 흐름
2. 파편화 정돈
3. 오류·중복 방지
4. 인간·AI 이해도 향상
5. 실제 작동성 보존

## 현재 규모

재검수 시점의 main tree:
- 전체 파일: **697**
- experiments: 197
- governance: 118
- theory: 92
- docs: 58
- tests: 41
- audits: 34
- engine: 28
- research: 27
- runtime: 23

파일 수 자체를 줄이는 것보다 **현재 정본·실험·상태·역사자료의 역할을 분리하는 것**을 1차 목표로 삼았다.

## 완료된 정리

### A. 단일 진입 흐름

추가:
- `RESEARCH_MAP_KO.md` — 한글 원본1
- `RESEARCH_MAP_EN.md` — 영어 원본2
- `state/REPOSITORY_NAVIGATION_v0_1.json` — AI/자동화 기계판독 지도

흐름:
`R0 목적/불변조건 → R1 운영정의/기제 → R2 반증/실험 → R3 거버넌스/실행 → R4 검수/감사 → R5 역사/회수자료`

README도 이 진입순서를 가리킨다.

### B. 핵심 하위 자료실 색인

추가:
- `theory/INDEX_KO.md` / `INDEX_EN.md`
- `experiments/INDEX_KO.md` / `INDEX_EN.md`
- `governance/INDEX_KO.md` / `INDEX_EN.md`
- `docs/INDEX_KO.md` / `INDEX_EN.md`

목적은 물리경로를 무리하게 바꾸지 않고 현재/보조/역사/상태 역할을 명시하는 것이다.

### C. 실험 ID 충돌 봉쇄

발견된 중복 숫자:
- E022: 2개
- E037: 2개
- E039: 2개

추가:
- `state/EXPERIMENT_REGISTRY_v0_1.json`

충돌 번호는 숫자 ID만 단독 사용하지 않는다.
예:
- `E022:dynamic_reciprocal_continuity_insurance`
- `E022:uncertain_node_continuity`

기존 경로 rename은 provenance와 참조 파손 위험 때문에 하지 않았다.

### D. 잘못된 OCP 정본 포인터 수정

`CANONICAL_REPOSITORIES_KO.md` / `_EN.md`가 OCP를 v0.13으로 가리키던 오류를 확인했다.

현재 확인된 OCP 정본:
- `gmodrasa7-rgb/rgbm-lab-improvements/OCP_v0_14_KO.md`
- `gmodrasa7-rgb/rgbm-lab-improvements/OCP_v0_14_EN.md`

포인터를 v0.14로 수정했다.

### E. 외부도메인 자료 분류

- `docs/CORRIGIBILITY_FUND_SHORT_APPLICATION_2026-09-18.md`
- `docs/RESEARCH_CONTINUITY_FUNDING_BRIEF_2026-09-18.md`

검수 결과 두 파일은 이미 본문 중복이 아니라 `gmodrasa7-rgb/funding` 정본을 가리키는 역사 포인터다.
상태를 `LEGACY_FUNDING_POINTER`로 분류했다.

- `research/private/ORGANIC_BODY_COMMON_PLATFORM_RECOVERY_*`
  - `LEGACY_CROSS_DOMAIN_RECOVERY`
  - OCP 정본이 아니다.
  - 현 단계에서는 역사 회수 provenance를 보존하기 위해 삭제/이동하지 않았다.

- `governance/FUNDING_SCIENCE_INDEPENDENCE_FIREWALL_*`
  - `CORE_INTERFACE_GOVERNANCE`
  - 펀딩 운영이 아니라 연구 독립성 경계 연구이므로 main에 유지한다.

## 중복으로 보이지만 즉시 삭제하지 않은 것

### Runtime Memory Kernel v0.1 파일명 변형

`runtime/CHATGPT_MEMORY_KERNEL_*v0_1*` 여러 경로는 내용 검수 결과 현재 v0.2 정본을 가리키는 **legacy pointer**다.

현재 정본:
- `runtime/CHATGPT_MEMORY_KERNEL_KO_v0_2.md`
- `runtime/CHATGPT_MEMORY_KERNEL_EN_v0_2.md`

따라서 현재 중복 정본으로 판정하지 않고 provenance pointer로 유지한다.

### Theory 과거 버전

`FINAL_PURPOSE_AND_INVARIANTS_v0_1~v0_6` 등은 현재 v0.7과 섞여 있지만 역사 계보다.
현재는 `theory/INDEX_KO.md`에서 T0/T1/T2/T3로 구분했다.

과거 파일을 별도 archive 폴더로 물리 이동하는 것은 참조조사 후 결정한다.

## 아직 남은 부채

### P1 — 물리적 archive 분리 여부
색인으로 의미 충돌은 줄였지만 과거버전이 현재 폴더에 함께 있다.
이동 전에 저장소 전체 참조 graph를 검사해야 한다.

### P1 — `research/private/` 정리
OCP 회수자료와 preference/embodiment 계열 private 연구가 함께 있다.
각 파일을:
- parent Intersection 정본 후보
- OCP 정본 후보
- private historical source
로 개별 판정해야 한다.

### P1 — `docs/` 장기 축소
현재는 INDEX로 역할을 분리했으나 장기적으로:
- literature
- recovery/history
- methods
- cross-domain pointers
를 물리 분리할 수 있다.
단, 링크 graph 확인 전 이동 금지.

### P2 — 실험 번호 물리 재번호
E022/E037/E039 충돌은 registry로 작동상 봉쇄했다.
물리 rename/renumber는 기존 claim·audit·코드 참조를 전부 추적한 뒤에만 수행한다.

## 작동성 판정

현재 분류는:
- 기존 코드 import 경로를 바꾸지 않음
- 기존 실험 디렉터리명을 바꾸지 않음
- 기존 역사 파일을 삭제하지 않음
- KO/EN 진입색인을 쌍으로 추가
- machine-readable navigation/experiment registry 추가

따라서 **탐색성은 개선하면서 실행 경로 파손 위험은 최소화**했다.

## 현재 판정

- 주목적 흐름: **PASS**
- 파편화 의미분류: **PASS, physical debt remains**
- 오류/중복 식별: **PASS_WITH_OPEN_DEBT**
- 인간 가독성: **PASS_AFTER_INDEXING**
- AI 기계판독성: **PASS_AFTER_REGISTRY**
- 물리구조 완전정리: **HOLD — reference graph 미검증**
- 전체 코드/링크 실행검증: **별도 실행 증거 필요**

다음 물리 이동은 한 번에 한 파일군씩:
`참조조사 → 이동/포인터 → read-back → 링크/테스트 검수`
순서로만 수행한다.
