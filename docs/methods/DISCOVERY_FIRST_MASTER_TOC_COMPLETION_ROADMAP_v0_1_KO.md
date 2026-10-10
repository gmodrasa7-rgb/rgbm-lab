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


---

## 10. 2026-10-10 비교연구 기반 개정 제안 — 지속적 연구지식체계 (설계후보, 미배포)

상태: **SOURCE-BACKED DESIGN CANDIDATE / NOT SCIENTIFIC VALIDATION**.
배경: 위의 단계 5에 선행연구 정밀대조를 일괄 연기한 방식은 지속적으로 등장하는 선행연구·반례·사례·기술을 놓칠 수 있다. 따라서 **외부 선행연구 수집과 기존 가설/현재 정본 수정은 초기부터 병행**하되, _새 자료 발견_과 _그 자료로 과학적 주장을 승격_하는 단계는 독립적으로 분리한다. 기존 단계 0~4 및 역사상태를 삭제하지 않고 아래의 증분 반복 규칙으로 보완한다.

### 10.1 실제로 존재하는 선행 구조와 재사용 가능 부분

| 구조 / 원안 | 검증된 제도·기능 | 우리 연구에 재사용할 원리 | 범위/주의 |
|---|---|---|---|
| Cochrane living systematic review | 계속된 검색 및 주기적 근거갱신, 사전에 명시한 빈도 | 전수 재작성 대신 살아 있는 문헌검토 | 실제 독립검증을 대신하지 않음 |
| PRISMA 2020 / PRISMA-S | 문헌 선정·배제·검색 질의·방법·재현성 기록 | 검색 로그, 제외 사유, 중복 제거, 출처 추적 | 보고 지침 ≠ 연구 자동 검증 |
| ORKG (Open Research Knowledge Graph) | 연구질문별 비교표와 표준 입력 템플릿 | 문제/논문/기여/방법/결과/차이 관계 | 설계 원리 참고, 타 저작물 무단 복제 금지 |
| W3C PROV-O | Entity / Activity / Agent / Attribution | 누가 어떤 자료를 언제 만들어/수정했는지 | 기여사실과 과학적 진위 분리 |
| RO-Crate 1.3 | 데이터·코드·출처·실험 산출물의 JSON-LD 패키징 | 실험별 이식 가능한 재현 패킷 | 장기보존·재현 가능성은 실제 검사 필요 |
| RDA SKG-IF | 연구 산출물, Agent, Venue, Topic 등 교환모형 | 향후 외부 지식그래프와 상호운용 | 내부 확장 온톨로지 대체 불필요 |
| W3C SKOS / SHACL / DCAT 3 | 개념계층·관계어, 스키마 검증, 데이터 카탈로그·버전 | 인간/AI 공통 라벨과 정적 품질검사 | 증거 내용 자체의 진위를 검사하지 않음 |
| Wikidata | 근거/한정자/랭크를 가진 주장 노드 | 주장마다 조건·시점·출처 보유 | 랭크/인기도를 과학적 확실성으로 착각 금지 |
| MITRE ATT&CK | 기법·관측 근거·개정, 폐기/대체 이력 | 실패 메커니즘/회피사례 분류와 변경 추적 | 주제 내용과 분류체계의 직접 동일시 금지 |
| OECD AI AIM / AI Incident Database | 보도 기반 사건·위험 수집과 분류 | 현실 사건의 후보·부정 사례 수집 | 보도·접수 사건 ≠ 확인된 인과관계 |
| Microsoft GraphRAG | local/global/DRIFT 형태의 범위별 검색 | 질문 규모에 따른 텍스트·관계 혼합검색 | 자동 추출 간선은 오류 가능. 검증된 주장으로 자동 승격 금지 |
| Diátaxis / Docusaurus | 이해·학습·실행·참조 문서 구분 / 문서 탐색 자동 생성 | 30초·2분·10분·원문 안내 계층 | 웹UI는 정본을 대체하지 않음 |

원출처 (직접 확인한 1차 문서, 2026-10-10):
- https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-22
- https://www.prisma-statement.org/prisma-2020
- https://www.prisma-statement.org/prisma-search
- https://orkg.org/about
- https://www.w3.org/TR/prov-o/
- https://www.researchobject.org/ro-crate/specification.html
- https://www.rd-alliance.org/groups/scientific-knowledge-graphs-interoperability-framework-skg-if-wg/outputs/
- https://www.w3.org/TR/skos-reference/
- https://www.w3.org/TR/shacl/
- https://www.w3.org/TR/vocab-dcat-3/
- https://www.wikidata.org/wiki/Wikidata:SPARQL_query_service/queries/examples
- https://attack.mitre.org/docs/changelogs/v17.0-v17.1/changelog-detailed.html
- https://oecd.ai/en/incidents-methodology
- https://incidentdatabase.ai/
- https://microsoft.github.io/graphrag/
- https://www.diataxis.fr/application/
- https://www.docusaurus.io/docs/sidebar/autogenerated

### 10.2 기존 저장소에 이미 있는 구성

- 본연구: \`state/REPOSITORY_CLASSIFICATION_v0_3.json\`, \`state/REPOSITORY_OPERATING_MANIFEST_v1.json\`, \`state/REPOSITORY_NAVIGATION_v0_1.json\`, \`docs/index/MASTER_REPOSITORY_TOC_v1_KO.md\`, \`state/EXPERIMENT_REGISTRY_v0_1.json\`.
- 공개 자료실: \`knowledge/schema-v1.json\`, \`knowledge/graph.json\`, \`knowledge/source-registry.json\`, \`knowledge/explorer.html\`, \`knowledge/validate.py\`.
- 이미 구축된 문서 경로를 그대로 유지하고, 중복 레지스트리를 추가로 정본화하지 않는다. **설계목표는 기존 지식그래프의 어댑터/증분 확장**이다.
- 기존 U-A~U-E 검색 경계는 존속한다. **외부 U-E의 새 연구 수집은 U-A 목차 완성 여부와 독립적으로 진행**한다.

### 10.3 연구 데이터 단위

모든 새 외부 자료를 기존 주장에 곧바로 합치지 말고 다음 분리된 엔티티와 시간정보로 저장한다.

- \`SOURCE\`: DOI·URL·작성자·발행일·조회일·라이선스·원문 경로·출처판본/체크섬·추후 철회/수정 상태.
- \`SEARCH_RUN\`: 원 출처/API·실행일·검색식·기간·접근오류·스캔 범위·포함/제외 사유.
- \`CLAIM\` / \`CLAIM_VERSION\`: 식별자, 한국어 한줄 정의, 주장 원문 위치, 범위, 반증조건, 증거수준, 관계 버전.
- \`ACTOR\` / \`DECLARED_GOAL\`: 실제로 공개 선언된 목적의 출처/시점. 미관측 내면 의도 추정 금지.
- \`INCENTIVE\` / \`CONTROL_RIGHT\`: 보상구조·선택권·평가권·의존성·비용부담 주체를 관측과 추론으로 분리.
- \`MECHANISM\` / \`CONVERGENCE_HYPOTHESIS\`: 단계별 작동기제·성립조건·경쟁기제·장기 귀결의 예상 경로.
- \`EVENT\` / \`OBSERVED_OUTCOME\`: 실제 발생한 사건과 시각·자료 종류·불확실성.
- \`EXPERIMENT\` / \`NEGATIVE_RESULT\` / \`CORRECTION\`: 사전등록·실행기록·반증·무효조건·정정 이력.
- \`CHANGE_EVENT\`: 어떤 원문·주장·간선이 왜 변했는가, 선후 버전·승인/보류 상태.

분리의 핵심:
\`DECLARED_GOAL != INFERRED_INCENTIVE != OBSERVED_OUTCOME != PREDICTED_CONVERGENCE\`.
내용을 읽지 않고 라벨·그래프 간선만으로 실제 의도나 과학적 진위를 확정할 수 없다.

### 10.4 관계 표현과 증거등급

노드: \`QUESTION -> CLAIM -> MECHANISM -> TEST -> RESULT -> REVISION\`.
보조 간선: \`PRIOR_ART_FOR\`, \`SUPPORTS_WITHIN_SCOPE\`, \`CHALLENGES\`, \`ALTERNATIVE_TO\`, \`SHARES_ASSUMPTION\`, \`OBSERVED_IN\`, \`INCENTIVIZES_HYPOTHESIS\`, \`BENEFITS_ACTOR\`, \`IMPOSES_COST_ON\`, \`REVISED_BY\`, \`HAS_NEGATIVE_CONTROL\`.
모든 주요 간선의 메타데이터: \`source_id\`, \`claim_span\` 또는 위치, \`relation_status\`(관측/보고/추론/가설), \`valid_from\`, \`valid_to\`, \`scope\`, \`contradicting_sources\`, \`review_state\`.

증거표시를 서로 다른 축으로 둔다:
- 출처 성격: 논문·정부기록·공식 발표·보도·후기·시뮬레이션 등
- 주장 상태: 발견후보 / 기술상세 확인 / 경합 / 합성지지 / 외부복제 / 현실검증 / 약화·철회
- 인과 확인수준: 시간선행 / 상관 / 자연실험 / 독립 반복 / 반사실 검증 등
- 계보 독립성: 동일 계보 / 부분 겹침 / 외부 독립 / 미상

'인기'·'인용수'·'복수 AI 답변 합치'는 자체로 인과증거나 독립 검증이 아니다.

### 10.5 증분 업데이트 루프

\`NEW_SOURCE/DOI_CHANGE/GIT_DIFF/INCIDENT_UPDATE\` → \`CANDIDATE\` → \`DEDUPLICATE\` → \`SOURCE_CHECK\` → \`CLAIM_LINK\` → \`COUNTEREVIDENCE_QUERY\` → \`IMPACTED_NODE_SET\` → \`PROPOSED_DELTA\` → \`VALIDATE\` → \`COMMIT + READBACK\` → \`REFRESH_AFFECTED_VIEWS\`.

- 저장소에서는 커밋과 path SHA 변경을 추적해 영향을 받은 노드만 갱신한다. 반복 전수 스캔은 경로집합 이상·검증 불일치·정기 복구감사 등 분명한 트리거가 있을 때.
- 외부 논문: Crossref(기본 무료/접근제한 준수), OpenCitations(인용연결), Semantic Scholar(검색·참조·문맥), OpenAlex(무료 기본 예산 및 유료 증분 동기화 구분) 조합. 새 자료를 발견하면 DOI·제목·저자·발행일 기반 중복 해소.
- 학술 문서 정정/철회: Crossmark 및 원 발행자 상태를 확인. 동일 DOI의 새 메타데이터가 기존 인용 주장에 미치는 영향 계산.
- 후보 검색은 빈번하게, 정본 승격은 근거 확인 후. 검색 실패·접근 한계는 0건과 다르게 보고.
- 시점별 원문·결정·제외 사유·부정적 결과는 append-only 계보로 보존. 요약/인덱스는 언제든 재생성 가능.
- 공개로의 이동은 별도 비공개 노출·저작권·기여/출처 게이트 필요.

### 10.6 인간·AI 공통 관문

- L0: 30초 '무엇을 위해, 무엇을 알고, 무엇이 아직 미해결인가'.
- L1: 2분 질문별 지도(현 주장·반례·중요 선행연구·변경점).
- L2: 10분 비교 카드(연구별 방법·유인·관측결과·반례·선후 영향).
- L3: 원문·코드·데이터·commit·실험 재현.
- 동일 식별자를 사람용 한국어 마크다운과 AI용 JSON-LD/JSON/검색 DB에 사용. 한국어 정본·영어는 필요한 경우 참고번역.
- 사용자 질문별 동선: \`목적\`, \`현재 무슨 연구?\`, \`무엇이 바뀜?\`, \`유사연구?\`, \`강한 반례?\`, \`실행법?\`, \`검증 수준?\`, \`기여·권리?\`.

### 10.7 로컬 실행후보와 비채택

- 초기: Python + SQLite (FTS5 \`trigram\`으로 한국어 부분문자열 실험), Git SHA 델타, JSON Schema, 가벼운 정적 HTML; 기존 공개 \`knowledge/explorer.html\` 재사용. 짧은 1~2글자 검색, 조사/어미, 동의어 탐색은 보완 필요.
- 선택적 다음 단계: ORKG식 비교표, 그래프/키워드/벡터 혼합검색, RO-Crate 실험 패키지, SKG-IF 교환 어댑터. GraphRAG는 기준검색보다 정확성과 비용효율이 증명될 때만 확대.
- 웹 문서도구: Docusaurus는 자동 사이드바 지원. Material for MkDocs는 2025-11 이후 유지보수 모드여서 신규 장기 표준으로 무조건 채택하지 않음.
- 큰 DB/상시 LLM 재분석/GraphRAG 일괄색인/전역 임베딩 재생성은 **초기 비채택**. 비용·정보 누락·보안 위험 증가에 비해 성능 이득을 측정하지 못했다.

### 10.8 실제 검증 기준

**검수자료는 설계자가 만든 긍정 예시만 사용하지 않는다.** 접근 가능한 기존 자료에서 독립 라벨링 가능한 금표준 질문셋을 고정하고 개정 전·후를 비교한다.

필수 검사:
1. 새 인간·AI가 30초/2분 안에 최종목적·현재 미해결·과학적 검증경계를 혼동 없이 설명하는가.
2. 선행논문/사례 검색과 중복 정규화에서 기존 정본과 다른 신규성 과장·원저자 누락이 없는가.
3. '의도적 조작'과 '구조적 유인 수렴'과 '관측 불충분'을 구별하는가.
4. 새 부정적 증거가 들어오면 영향받는 주장만 정확히 표시하고 이전 부정적 결과/기여를 남기는가.
5. 특정 파일 1건 변경 시 전체 재분석 없이 정확한 갱신·링크·감사가 가능한가.
6. 공개면의 기밀/원문 불법복제·사실승격·권한 침범이 0인가.
7. 갱신 시간·비용·검색 재현성과 누락률을 이전 방법과 비교하는가.

기준을 통과하지 못하면 기존 구조 유지; 별도 검토·rollback이 가능한 증분 변경만 허용한다. 이번 부록은 **원본과 기록을 보존하는 설계연구**, 아직 새 아키텍처 배포나 실증 성공이 아니다.

추가 운영 출처:
- https://www.crossref.org/documentation/retrieve-metadata/rest-api/
- https://www.crossref.org/crossmark/
- https://api.opencitations.net/index/v2
- https://api.semanticscholar.org/api-docs/
- https://help.openalex.org/access/pricing/
- https://help.openalex.org/api/filtering/
- https://www.sqlite.org/fts5.html
- https://www.docusaurus.io/docs/sidebar/autogenerated
- https://squidfunk.github.io/mkdocs-material/blog/2025/11/11/insiders-now-free-for-everyone/
