# 대화·컨텍스트 복구 프로토콜 v0.2 — 개방세계 후보생성 우선
### 2026-09-21 — 한글 원본1

상태: **ACTIVE RESEARCH-MEMORY SAFEGUARD / supersedes 2026-09-20 v0.1 as default**

## 0. v0.2가 필요한 이유

v0.1은 다중 pass를 요구했지만 검색축 자체가 이미 현재 Project Intersection ontology에 강하게 조건화되어 있었다.
그 결과 다음 자기봉쇄가 가능했다.

`현재 정본 개념`
→ `그 개념으로 query 생성`
→ `비슷한 과거 아이디어만 retrieval`
→ `현재 정본이 과거를 잘 대표한다고 판단`
→ `이름 없는 과거 아이디어 미생성`.

이는 recovery 단계의 **Candidate-Set Closure**다.

따라서 v0.2는:
`CAPTURE FIRST → CLASSIFY LATER`
를 기본순서로 둔다.

## 1. 세 층 분리

### G — Candidate Generation
어떤 과거 조각이 검색 후보에 들어오는가.

### E — Evaluation / Classification
회수된 조각이 중복, 핵심, 반례, 오류, private, superseded인지 판정.

### R — Rendering / Storage
어떤 회수내용이 최종 문서와 정본 포인터에 실제 남는가.

핵심:
`not recovered`는 `low value`를 뜻하지 않는다.
G-suppression, E-rejection, R-omission을 분리한다.

## 2. RAW-first 의무

중대한 recovery pass에서는 canonical comparison 전에:
1. raw fragment/candidate를 임시 reservoir에 기록.
2. 가능한 경우 user-origin / assistant-formalization / mixed를 분리.
3. 정확 원문이 없으면 요약 회수임을 표시.
4. 현재 theory 이름으로 즉시 번역하지 않음.
5. 그 뒤에만 repository diff와 dedup 수행.

현재 RAW reservoir:
- `../docs/recovery/OPEN_WORLD_RAW_CONVERSATION_DISCOVERY_RESERVOIR_v0_1_KO.md`
- machine coverage: `../state/RAW_DISCOVERY_RESERVOIR_v0_1.json`

## 3. 필수 retrieval pass — ontology 의존을 깨기 위한 상이한 방법

한 번의 broad query나 현재 mechanism 목록만 사용하지 않는다.

### P1 — 시간층별 검색
- 초기 형성기
- 중간 변형기
- 최근 집중기
를 별도로 검색.

### P2 — 사용자 교정 순간
`빠뜨림`, `그게 아님`, `틀림`, `더 조사`, `오해`, `핵심은`, `아직도`, `왜`처럼 assistant ontology를 깨뜨린 순간을 우선 회수.

### P3 — 비유·사고실험
왕, 부모-자녀, 스승-제자, 게임, 투자, 회사, 가족, 취미, 생물, 복제, 재난 등 이론용어가 아닌 사례에서 메커니즘 회수.

### P4 — 실패·불만·운영사고
지원 실패, 도구 실패, 연구중단, 과도한 반복, 기억손실, 실제 자원의존처럼 이론 밖 현실사건에서 일반화 후보를 회수.

### P5 — 정반대/부정 검색
현재 이론이 무엇을 안 보는지 찾기 위해:
- cooperation이 필요 없는 경우
- diversity가 해로운 경우
- strong control이 이긴 경우
- weak node 보호가 해로운 경우
- exit이 불가능/불필요한 경우
- current theory vocabulary 없이도 남는 구조
를 검색.

### P6 — forced-menu bypass
현재 taxonomy와 무관한 후보 카테고리를 의도적으로 제시해 회수.
예:
- 보상
- 시간
- 사랑/관계
- 심심함
- 실패
- 자녀
- 복제
- 소유
- 업그레이드
- 세대
- 침묵
- 놀이
- 사생활
- 집단
- 환경
- 용서
- 경쟁자의 성공.

### P7 — candidate-generation audit
회수결과가 없는 경우:
`없음`이 아니라
`query가 후보를 못 만들었을 가능성`을 기록.
가능하면 다른 query family로 재검색.

### P8 — ontology ablation
Project-native 용어(UFER, ICM, PRS, RGBM 등)를 제거하고 일반 자연어로 다시 검색.

### P9 — source inversion
사용자 발상뿐 아니라 assistant가 오해했던 답, 수정된 답, 폐기된 답에서 숨은 문제를 회수.

### P10 — cross-domain transfer
연구와 직접 관련 없어 보였던 교육, 취미, 경제, 기술사용, 가족, 작업방식 등의 대화에서 구조적 메커니즘 후보를 찾되 개인 민감정보는 연구로 승격하지 않음.

## 4. 발견 stop rule과 실행 stop rule 분리

기존 백로그의 '새 major track을 더 열지 않는다' 같은 실행 stop rule은 유지할 수 있다.
그러나:
`실험/정본 트랙을 열지 않음 ≠ raw idea를 기록하지 않음`.

따라서:
- discovery reservoir는 계속 추가 가능.
- 실행 리소스는 별도 우선순위로 제한.
- 미실행 후보가 많다는 이유로 발견을 차단하지 않음.
- 발견이 많다는 이유로 모든 후보를 실행하지도 않음.

## 5. dedup은 capture 뒤에만

새 후보가 기존 개념과 비슷해 보여도 raw fragment는 먼저 보존한다.
그 후:
- SAME_MECHANISM
- PARTIAL_OVERLAP
- DISTINCT_CAUSAL_MECHANISM
- COUNTEREXAMPLE
- TRANSLATION_LOSS
- SUPERSEDED
- UNCLEAR
로 연결.

중복 prose를 정본에 계속 추가하지는 않지만, raw lineage 자체를 삭제하지 않는다.

## 6. coverage ledger

각 major recovery에서 기록:
- 사용한 query family.
- 시간 범위.
- source type.
- 회수 후보 수.
- 기존 정본과 무관한 후보 수.
- retrieval failure.
- 아직 조사하지 않은 영역.

coverage가 남아 있으면 `더 없음`을 선언하지 않는다.

허용 표현:
`이번 pass에서 추가 후보를 찾지 못함`.

금지 표현:
`과거 대화에 더 이상 중요한 아이디어가 없음`
— literal exhaustive audit가 없으면 사용 금지.

## 7. promotion은 여전히 엄격

RAW 보존을 넓히는 것은 truth gate를 낮추는 것이 아니다.
theory/research 승격에는 여전히:
- operational statement
- rival hypothesis
- strongest counterexample
- failure/KILL condition
- evidence/provenance boundary
- 한국어 원본1
이 필요.

즉:
`wide discovery + narrow promotion`.

## 8. anti-Goodhart

RAW count 최대화가 목표가 아니다.
의미 있는 성공은:
- 현재 ontology 밖의 후보 회수.
- 과거 correction의 원인 복구.
- 새 반례/실패모드 회수.
- candidate-generation bias 발견.
- formalization이 지운 변수 복원.

## 9. current repair

2026-09-21 recovery에서 기존 '4개 신규축' 결론이 과도하게 닫혔다는 사용자 지적을 반영.
현재 raw reservoir는 RAW-001 이후 계속 확장하며, 숫자를 종료점으로 사용하지 않는다.

## 판정

v0.2: **KEEP / ACTIVE**.
이 프로토콜 자체도 현재 ontology에 의해 새로운 후보생성이 줄어드는 증거가 나오면 MODIFY/KILL.