# 저장소 역할 재분류 v0.2 — 한국어 정본

날짜: 2026-09-30
상태: **ACTIVE NAVIGATION / 구조 재분류 / 과학적 타당성 판정 아님**

## 목적

저장소의 스파게티화 원인은 파일 수 자체보다 **물리 폴더·현재성·연구역할·증거등급·역사계보가 서로 다른 기준으로 겹친 것**이다.

따라서 파일을 대량 이동하지 않고 모든 확인 경로를 하나의 **1차 역할(primary class)** 에 귀속한다. 개념적으로 여러 축에 속하는 것은 정상이며 그 관계는 Master TOC·facet·relation graph에서 다룬다.

기계 정본: `state/REPOSITORY_CLASSIFICATION_v0_2.json`

## 11개 1차 역할

1. **NAVIGATION_CORE** — README, L0, 연구질문, Master TOC, 연구지도, 하위 INDEX.
2. **THEORY_ACTIVE** — 현재/지원 이론과 운영정의. 검증완료를 뜻하지 않는다.
3. **RESEARCH_DESIGN** — 연구프로그램, 가설보고서, 로드맵, 분석설계.
4. **EVIDENCE_TESTS** — 실험, 반례, edge case, 실행 산출물.
5. **GOVERNANCE_PROCESS** — 연구 운영·권한·저장·연속성·언어·안전 규칙.
6. **EXECUTION_REPRODUCTION** — 코드, 런타임, 테스트, 도구, 어댑터, 자동화.
7. **STATE_REGISTRY** — 상태, 스키마, 레지스트리, 관계그래프.
8. **REVIEW_AUDIT** — 감사, 검토, 평가추적.
9. **PROVENANCE_ARCHIVE** — 과거버전, recovered, pointer, checkpoint, incident, history.
10. **METHODS_SUPPORT** — 방법론, 문헌, 설명, 외부참조.
11. **PUBLIC_OUTPUT** — 외부 공개·재현용 산출물.

## 확인된 경로 분포

- **NAVIGATION_CORE**: 29
- **THEORY_ACTIVE**: 92
- **RESEARCH_DESIGN**: 77
- **EVIDENCE_TESTS**: 294
- **GOVERNANCE_PROCESS**: 126
- **EXECUTION_REPRODUCTION**: 121
- **STATE_REGISTRY**: 65
- **REVIEW_AUDIT**: 166
- **PROVENANCE_ARCHIVE**: 261
- **METHODS_SUPPORT**: 113
- **PUBLIC_OUTPUT**: 13

총 **1357개 확인 경로**를 재분류했다.

- 기반: 검증된 1,294-path 고정 스냅샷.
- 이후 명시적으로 확인한 생성 경로: 63개.
- 이 숫자는 현재 HEAD를 새로 전수 tree-enumeration한 closed-world 선언이 아니다.

## 읽기 흐름

사람과 AI 모두 다음 순서로 읽는다.

`NAVIGATION_CORE → THEORY_ACTIVE → RESEARCH_DESIGN → EVIDENCE_TESTS → REVIEW_AUDIT`

필요할 때만:

`GOVERNANCE_PROCESS / EXECUTION_REPRODUCTION / STATE_REGISTRY / METHODS_SUPPORT`

과거 계보 확인 시에만:

`PROVENANCE_ARCHIVE`

즉 과거 문서와 현재 이론을 같은 깊이에서 읽지 않는다.

## 스파게티 방지 규칙

- 새 개념이 생겼다고 새 최상위 폴더·새 Master TOC를 만들지 않는다.
- 새 파일은 먼저 11개 역할 중 하나에 들어간다.
- 같은 semantic unit의 새 버전은 새 이론으로 세지 않고 version lineage로 연결한다.
- 실험설계, 실행결과, 해석, 현실검증을 같은 파일상태로 취급하지 않는다.
- 체크포인트·감사·복구문서는 연구주장의 수를 늘리지 않는다.
- 영어 과거본은 한국어 최신 정본과 경쟁하는 별도 정본으로 세지 않는다.
- 물리 경로 이동은 `참조조사 → 이동/포인터 → read-back → 링크/실행 검수` 순서로 소단위 수행한다.

## 기존 구조와의 관계

기존 5분할 Master TOC는 **coverage shard**로 유지한다. 폐기하지 않는다. 그러나 그것은 파일이 어디에 있는지를 나눈 구조이고, 이 문서는 파일이 **무슨 역할을 하는지**를 나눈 상위 재분류층이다.

기존 `state/REPOSITORY_NAVIGATION_v0_1.json`은 세부 경로·과거 분류 provenance로 유지한다. 신규 작업의 1차 역할 판정은 v0.2 역할 레지스트리를 우선한다.

## 다음 물리정리 우선순위

1. **PROVENANCE_ARCHIVE** 중 현재 폴더에 노출된 과거 본문을 실제 archive/pointer로 단계적 격리.
2. `research/checkpoints/`를 실행증거가 아니라 계보/복구층으로 고정.
3. `audits/`와 `reviews/`가 새 연구주장처럼 색인되는 경로 제거.
4. 현재 이론의 구버전·무접미사 compatibility pointer를 active count에서 제외.
5. 각 연구프로그램은 `INDEX_KO.md 1개 + 현재 가설/로드맵 + evidence 링크`를 기본 형태로 수렴.

대량 이동은 하지 않는다. 역할 재분류로 먼저 읽기 그래프를 안정화한 뒤 참조가 검증된 묶음부터 물리 구조를 축소한다.

## 물리정리 진행

- 2026-09-30 1차: `Candidate-Set Closure v0.1` KO/EN 원본문을 `theory/archive/superseded/`로 격리하고, 기존 루트 경로는 compatibility pointer로 축소했다. 현재 v0.2 진입점은 변경하지 않았다.

- 2026-09-30 2차: `RECA v0.1` KO/EN 원본문을 `theory/archive/superseded/`로 격리하고, 기존 루트 경로는 compatibility pointer로 축소했다. 현재 v0.2 진입점은 변경하지 않았다.

- 2026-09-30 3차: `ELC/GSC v0.1·v0.2` KO/EN 원본문 4개를 `theory/archive/superseded/`로 격리하고, 기존 루트 경로는 compatibility pointer로 축소했다. 현재 v0.3 진입점은 변경하지 않았다.

- 2026-09-30 4차: `Dominance Successor v0.1·v0.2` KO/EN 원본문 4개를 `theory/archive/superseded/`로 격리하고, 기존 루트 경로는 compatibility pointer로 축소했다. 현재 v0.3 진입점은 변경하지 않았다.

- 2026-09-30 5차: `UFER/UCP v0.1·v0.2` KO/EN 원본문 4개를 `theory/archive/superseded/`로 격리하고, 기존 루트 경로는 compatibility pointer로 축소했다. 현재 v0.3 진입점은 변경하지 않았다.

- bookkeeping 교정: 이 재분류 문서와 `state/REPOSITORY_CLASSIFICATION_v0_2.json` 자체가 최초 생성 시 자기 목록에서 빠진 것을 확인해 2경로를 추가했다.

- 2026-09-30 6차: `Final Purpose v0.7~v0.9` KO/EN 원본문 6개를 archive로 격리하고 루트는 v0.10 compatibility pointer로 축소했다. 동시에 stale census 때문에 v0.9가 `THEORY_ACTIVE`로 남아 있던 오류를 `PROVENANCE_ARCHIVE`로 교정했다.

- 2026-09-30 7차: `HAC/ETS v0.1` KO/EN 원본문을 archive로 격리하고 루트는 EOA/ECS/FCS/ECTS v0.2 후속계보 pointer로 축소했다.

- 2026-09-30 8차: `Resource Constitution v0.1 recovered`와 `v0.3 recovered delta` 원본문을 `theory/archive/recovered/`로 격리하고 루트는 recovered pointer로 축소했다. `archive/recovered/INDEX_KO.md`를 새 진입점으로 추가했다.
