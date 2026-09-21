# 가능성 발현 우선 전체 연구목차 완성 로드맵 v0.1 — 한글 원본1
### 2026-09-21

상태: **ACTIVE RESEARCH PILLAR / DISCOVERY-FIRST / MASTER-TOC COMPLETION PROGRAM**

## 0. 목적

이 작업은 단순 문서정리가 아니다.

> **Project Intersection이 이미 가진 것만 잘 설명하는 것이 아니라, 아직 이름 붙지 않았거나 서로 떨어져 있어 보이지 않는 가능성·연결·공백·반례·잠재 연구축을 먼저 발현시키고, 인간과 AI가 전체 연구공간을 빠르게 이해·재탐색할 수 있는 구조로 만드는 독립 연구기둥이다.**

현재 우선순위:

`가능성 발현·발견 > 구조·관계 인지 > 흐름 재배치 > 내용 공백 보강 > 중복 격리 > 증명·반증·소거`

증명 부족을 이유로 후보를 조기에 삭제하지 않는다.
반대로 후보가 목차에 들어갔다는 이유로 참·신규·중요하다고 승격하지 않는다.

핵심 분리:
- **발견 존재허가**와 **진리승격**은 다르다.
- **목차 포함**과 **정본 이론 채택**은 다르다.
- **격리**와 **삭제**는 다르다.
- **미완성 목차에서의 부재**와 **연구공간에서의 부재**는 다르다.

---

## 1. 완료 목표 — Master TOC v1.0 Discovery-Complete

open-world 전체 우주의 절대 완전성을 증명하는 것이 목표가 아니다.
대신 **선언된 source universe 안에서는 닫힌세계식 inventory completion을 달성**하고, source universe 밖의 가능성은 명시적 OPEN FRONTIER로 유지한다.

### 1.1 Source Universe

#### U-A — 현재 본 저장소 전체
- 모든 tracked file
- 현재/구버전/legacy/pointer/archive
- theory/research/experiments/edge_cases/governance/engine/runtime/tests/reviews/audits/state/docs/public/references/tools
- hidden meaning-bearing root files와 unsuffixed Markdown

#### U-B — 연결 정본 저장소의 인터페이스
- OCP
- funding
- 기타 프로젝트 저장소 중 본연구 의미를 직접 바꾸는 interface
- 전체 복사 금지, parent-relevant residue만 매핑

#### U-C — 회수 가능한 과거 연구대화
- RAW reservoir
- recovery manifest
- 과거 대화 검색으로 회수 가능한 사용자 아이디어·교정·반례·오해
- voice/image-only 파편은 별도 미회수 상태로 기록

#### U-D — 비공개/역사 연구계보
- research/private
- historical/recovered artifacts
- 과거 실험·실패·KILL branch
- 영어-only 역사자료의 substrate-neutral 의미

#### U-E — 외부 prior-art 문제공간
- 게임이론, 경제학, 사회선택, 거버넌스, 분산시스템, 안전·복구, 복잡계, 진화, 인식론 등
- 외부 이론을 증거로 자동 채택하지 않고 **우리 목차가 문제축 자체를 놓쳤는지 탐지하는 역감사 도구**로 사용

### 1.3 Master TOC의 색인 역할

Master TOC는 설명문이 아니라 **전체 연구의 상위 색인**이기도 하다.

각 목차 노드는 최소한 다음으로 바로 연결되어야 한다.
- 현재 한국어 정본
- 영어 원본2
- 관련 하위 연구/세부축
- 경쟁가설·강한 반례
- 실험·결과·negative result
- 관련 edge case / RAW / GAP
- prior-art / 외부자료
- superseded / historical lineage
- 현재 상태와 content/evidence debt

따라서 목차의 한 항목을 선택하면 사람이든 AI든 추가 검색 없이 최소 다음 탐색경로를 얻어야 한다.

`축 → 정본 → 관련축 → 반례 → 실험 → 결과 → 역사/대체버전`

색인 역할 때문에 파일명 나열만으로는 완료가 아니다.
각 링크가 **왜 연결되는지 관계유형과 역할**까지 보여야 한다.

### 1.2 v1.0 완료조건

아래가 모두 충족되면 **Discovery-Complete v1.0 within declared source universe**로 판정할 수 있다.

1. U-A의 모든 의미-bearing artifact가 정확히 하나 이상의 목차 노드에 매핑됨.
2. orphan artifact가 0이거나 명시적 `UNCLASSIFIED_OPEN` 사유를 가짐.
3. RAW/EC/Claims/헌법/Branch/GAP/실험/외부 interface가 모두 cross-index됨.
4. 각 독립 연구축에 최소: 한줄 핵심질문, 관련 자료, 경쟁가설/반례 위치, 현재 상태, 빈 내용/미검증 표시가 존재.
5. 관계 graph에서 parent/child, supports, attacks, depends-on, supersedes, cross-domain 관계가 표현됨.
6. 동일 의미의 canonical duplicate가 0이거나 의도된 alias/pointer로 표시됨.
7. 빈 제목·이름뿐인 축은 `CONTENT_GAP`으로 노출됨.
8. 한 사람이 1~2분 내 전체 구조, 10분 내 핵심 축과 공백, AI가 machine state로 전체 관계를 재구성할 수 있음.
9. 독립 discovery pass가 연속 반복되어도 새 최상위 축이 나오지 않는 **saturation window**를 기록함.
10. 완료 선언과 동시에 `OPEN_FRONTIER`를 남겨 이후 새 가능성 편입경로를 유지함.

`v1.0 완료 != 세계의 모든 연구가능성 발견`.
`v1.0 완료 = 선언된 source universe의 구조적·의미적 inventory가 현재 기준에서 닫힘`.

---

## 2. 단계 0 — 로드맵·완료계약 구체화

### 목표
무엇을 찾고, 언제 “목차 완성”이라고 부를지 먼저 고정한다.

### 작업
- source universe U-A~U-E 선언
- 목차 node schema 고정
- 관계 type 고정
- 상태 vocabulary 고정
- discovery/verification/pruning gate 분리
- 단계별 완료조건과 checkpoint 생성

### 필수 node schema
- ID
- 한국어 이름
- 1문장 핵심질문
- 역할: 목적/개념/메커니즘/측정/실험/반례/거버넌스/역사/도메인
- parent
- related
- supports / attacks / depends_on
- source artifacts
- content_state
- evidence_state
- canonical_state
- unresolved
- next discovery question

### 완료조건
- 이 문서 KO/EN 존재
- machine state 존재
- Master TOC/Research Map/Methods Index에서 진입 가능
- verification보다 discovery가 우선이라는 gate가 명시됨

판정: **COMPLETE when committed + readback verified**.

---

## 3. 단계 1 — 자료 구조·연관성 인지

### 질문
“무슨 파일이 있는가?”가 아니라:
> **각 자료가 무엇을 말하고, 무엇과 연결되며, 무엇을 공격·의존·대체하는가?**

### 1A. 전수 inventory
각 artifact를 current canon / hypothesis / method / experiment design / result / negative result / edge case / audit-review / raw-recovered / historical-superseded / pointer-alias / domain interface / unclassified 로 분류.

### 1B. 의미 단위 추출
파일 하나가 여러 연구축을 포함하면 파일 단위로만 매핑하지 않는다.
`artifact -> semantic units -> research axes`로 분해한다.

### 1C. 관계 graph
최소 관계:
- `IS_PARENT_OF`
- `IS_CHILD_OF`
- `DEPENDS_ON`
- `SUPPORTS`
- `ATTACKS`
- `COUNTERHYPOTHESIS_TO`
- `OPERATIONALIZES`
- `TESTS`
- `MEASURES`
- `SUPERSEDES`
- `DERIVED_FROM`
- `CROSS_DOMAIN_INTERFACE`
- `POTENTIAL_DUPLICATE_OF`

### 1D. 역방향 누락검사
- file→TOC
- RAW→TOC
- EdgeCase→TOC
- Claim→TOC
- Constitution→TOC
- Experiment→Claim/GAP
- external prior-art family→TOC
를 모두 역검사.

### 완료조건
- U-A artifact inventory 100%
- orphan/unclassified 목록 명시
- 관계 없는 고립 node 전수검토
- relation graph machine-readable 생성
- “목차에는 있으나 실제 source artifact 없음”도 역으로 탐지

---

## 4. 단계 2 — 흐름·이해도별 재배치

목표는 파일시스템 미관이 아니라 **사람/AI가 같은 연구를 다른 깊이에서 손실 없이 읽게 하는 것**.

### 2A. 4단 이해층
- L0 — 30초 지도: 최종목적, 핵심 연구기둥, 가장 큰 열린 문제.
- L1 — 2분 Master TOC: 전체 축, 한줄 질문, 상태, 주요 연결.
- L2 — 10분 Research Map: 인과 흐름, 경쟁가설, 주요 실험·반례, evidence debt.
- L3 — 전문 세부: 원문, 코드, 데이터, audit, provenance, historical lineage.

### 2B. 인과 흐름
`최종목적 → 발견/인식한계 → 개체/standing → 자립존속 → 권력/인센티브 → 협력/갈등 → 생성성/발전 → 사회·제도 → 실험/현실 → 감사/수정`

이 흐름은 강제 ontology가 아니다. 독립 교차축은 cross-link로 유지한다.

### 2C. 물리 이동 원칙
이 단계에서는 우선 navigation을 재배치한다.
실제 파일 이동은 reference graph 검증 뒤 수행한다.

### 완료조건
- L0~L3 진입점 존재
- 같은 개념의 여러 버전 중 현재 읽을 문서가 명확
- 각 축에서 다음/이전/관련/반례/실험 탐색 가능
- 인간/AI용 경로가 동일 의미를 공유

---

## 5. 단계 3 — 목록 내부 빈 내용·부족 내용 보강

여기서 처음으로 **목차가 요구하지만 내용이 없는 부분을 채운다**.

### CONTENT 상태
- `SUBSTANTIVE` — 핵심질문·경계·반례·자료가 충분
- `THIN` — 이름과 일부 설명만 존재
- `STUB` — 제목/포인터 수준
- `MISSING` — 목차에 필요하지만 artifact 없음
- `CONFLICTED` — 자료끼리 의미충돌
- `UNRECOVERED` — 원출처 회수 불가/미완

### 보강 순서
1. MISSING
2. STUB
3. CONFLICTED
4. THIN
5. SUBSTANTIVE의 정밀화

### 보강 내용의 최소요건
- 관찰/문제
- 가설
- 숨은 가정
- 경쟁가설
- 강한 반례
- 관측가능 예측
- 최소 실험후보
- 관련 prior art
- 증거상태

이 단계의 보강은 **증명 완료를 요구하지 않는다**.
목표는 연구축이 무엇을 뜻하는지와 무엇으로 틀릴 수 있는지를 충분히 표현하는 것.

### 완료조건
- MISSING=0
- STUB=0 또는 명시적 외부의존 사유
- 모든 THIN에 보강계획
- 이름만 있고 의미 없는 GAP/축 없음

---

## 6. 단계 4 — 중복·불필요·오배치 격리

목차 완성 전에는 성급히 삭제하지 않는다.
단계 1~3이 끝난 뒤에만 구조적 정리를 수행한다.

### 격리 대상
- 의미상 완전 중복
- superseded body
- stale pointer
- 잘못된 domain에 위치
- 정본처럼 보이는 역사자료
- 같은 claim의 불필요한 복제
- 이름만 다른 동의어 GAP
- 증거가 아니라 presentation artifact

### 격리 방식
- archive/superseded
- docs/history
- docs/recovery
- legacy pointer
- cross-repository canonical link
- `QUARANTINED_DUPLICATE`
- `OUT_OF_SCOPE_INTERFACE`

### 금지
- negative result 삭제
- KILL branch 삭제
- provenance 삭제
- 반례 삭제
- “증거 약함”만으로 가능성 후보 삭제
- 한국어 원본1 없이 영어만 남기기

### 완료조건
- canonical duplicate 0
- orphan stale pointer 0
- domain misplacement 0 또는 명시 예외
- 모든 격리 artifact에 destination/reason/replacement 기록
- reference integrity 확인

---

## 7. 목차 완성 이후에만 본격 개방되는 단계

### 단계 5 — 보강·형식화·선행연구 정밀대조
목차의 각 축을 더 정확히 만든다.

### 단계 6 — 검증·실험·반증
강한 claim부터 현실·외부·held-out 검증한다.

### 단계 7 — MODIFY / HOLD / KILL / archive
충분한 검증 뒤 이론을 축소·폐기·격리할 수 있다.

중요:
**단계 0~4 동안 발견 후보를 증거 부족 때문에 KILL하지 않는다.**
명백한 중복은 단계 4에서 의미보존 후 격리할 수 있다.

---

## 8. 진행 단위

큰 일괄수정 금지.

각 작업단위:
1. 범위 선택
2. read-only inventory
3. 의미/관계 매핑
4. 발견 후보 추가
5. readback
6. checkpoint
7. 다음 단위

한 단위가 완료되기 전 다른 대규모 축으로 뛰지 않는다.

---

## 9. 현재 시작점

- 단계 0: **COMPLETE 후보 — 이 문서 저장·연결·readback 후 COMPLETE**
- 단계 1: **IN_PROGRESS**
- 단계 2: HOLD until Phase 1 inventory graph stabilizes
- 단계 3: HOLD until Phase 2 navigation skeleton exists
- 단계 4: HOLD until Phase 1~3 complete
- 단계 5~7: **DEFERRED BY DISCOVERY-FIRST GATE**

현재 우선 작업:
> **U-A 본 저장소 전수 artifact→semantic-unit→axis 관계지도 작성.**
