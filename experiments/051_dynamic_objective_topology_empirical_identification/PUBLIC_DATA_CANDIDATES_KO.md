# E051 공개 실증자료 후보 v0.1
### 2026-09-30

상태: **SOURCE SCOUT / NO EMPIRICAL RESULT**

## 0. 2026-09-30 공식원천 재검증

- SEC 공식 문서 기준 `data.sec.gov/submissions/CIK##########.json`과 `data.sec.gov/api/xbrl/companyfacts/CIK##########.json`가 공개 데이터 접근 경로이며, 대량 수집에는 nightly bulk ZIP 사용을 권장한다.
- SEC companyfacts는 실시간 공시 반영형이고 bulk archive는 야간 재생성된다. EDGAR Next 제출용 토큰 API와 공개 `data.sec.gov` 읽기 API를 혼동하지 않는다.
- USPTO 공식 PatentsView는 2026년 ODP(Open Data Portal)로 데이터 다운로드를 이전했다. 공식 페이지 기준 granted/pre-grant disambiguated data가 2025-12-31까지 갱신되어 있다.
- 따라서 기존 “API/query/bulk download” 표현은 유지하되, 실제 재현 파이프라인은 **ODP bulk/annualized data를 우선**하고 legacy PatentsView endpoint 의존을 피한다.


## 1. SEC EDGAR — 실행가능 후보

공식 EDGAR data API:
- 인증/API key 없이 공개 접근.
- submissions history와 XBRL company facts 제공.
- 10-K, 10-Q 등 재무공시의 표준 taxonomy facts.
- bulk companyfacts/submissions archive 제공.

E051 후보변수:
- R&D expense가 표준/기업별 공시에 존재하는 경우 current generative investment proxy 후보.
- 현금·자산·매출·부채 등 capacity/control 변수 후보.
- 기업별 시계열 구축 가능.

한계:
- R&D expense 하나는 G 전체가 아니다.
- 기업별 taxonomy extension과 missingness 검수 필요.
- EDGAR만으로 A/recursive advantage를 직접 식별하기 어렵다.

판정: **ZERO-INCREMENTAL-COST / PARTIAL EXECUTION CANDIDATE**

## 2. USPTO PatentsView — 실행가능 후보

USPTO 공식 연구데이터:
- 약 40년의 특허 데이터에 대한 API/query/bulk download 제공.
- 2026-05 공개 업데이트 기준 disambiguated patent data가 2025-12-31까지 갱신됨.
- 발명자·assignee·특허 연결을 이용한 innovation output 시계열 후보.

E051 후보변수:
- patent count보다 citation/technology class/new-combination 등 여러 생성성 지표를 병렬 사용.
- 과거 patent/knowledge stock H_t 후보.
- EDGAR 기업명/식별자와의 entity resolution 필요.

한계:
- patent != innovation 전체.
- 특허전략·산업차이·품질차이.
- 특허 stock 자체가 market power와 동시에 관련될 수 있어 단순 인과해석 금지.

판정: **ZERO-INCREMENTAL-COST / PARTIAL EXECUTION CANDIDATE**

## 3. LobbyView — 보조 후보, 즉시실행 보류

LobbyView는 미국 연방 lobbying report의 client/report/issue/text 자료를 제공한다.
현재 공개 페이지상 report-level 자료는 1999–2024 범위를 포함한다.
다운로드/API 사용에는 로그인/토큰 절차가 있다.

중요한 분류금지:

> **lobbying expenditure != capture / appropriation**

lobbying은 정보제공·규제대응·정당한 이해표현 등 여러 목적을 가질 수 있다.
따라서 E051의 A proxy로 단독 사용하지 않는다.

사용한다면:
- issue text,
- entry barrier와 직접 연결되는 정책내용,
- 경쟁자/소비자 outside option,
- 기업의 innovation·productivity 변화

를 함께 검토해야 한다.

판정: **CONTEXTUAL CANDIDATE / LOGIN REQUIRED / NOT DIRECT A MEASURE**

## 4. 현재 가장 낮은 비용의 첫 실증

1단계:
`SEC EDGAR + USPTO PatentsView`

목적:
- G/H 측의 history dependence만 먼저 검사.
- current R&D/capacity를 통제한 뒤 과거 knowledge stock이 미래 생성 output에 추가 설명력을 주는지 본다.

이는 E051 전체를 검증하지 못한다.

2단계에 별도 A/K 측정자료가 필요하다.

## 5. 실행 전 필수

- entity matching rule 사전고정.
- 산업별 patent propensity 통제.
- survivor bias와 public-firm selection 기록.
- outcome 정의를 결과 확인 전에 고정.
- 최소 1개 negative-control outcome.
- static model vs dynamic model out-of-sample 비교.
- A proxy가 확보되기 전 capture 관련 실증결론 금지.

## 6. 출처

- U.S. SEC, EDGAR Application Programming Interfaces / Data Resources.
- U.S. Patent and Trademark Office, Research Datasets / PatentsView.
- LobbyView, Dataset and API documentation.

이 파일은 자료가 있다는 사실과 측정가능성만 기록한다. 분석결과가 아니다.
