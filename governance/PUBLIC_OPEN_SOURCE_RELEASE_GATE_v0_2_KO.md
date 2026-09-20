# 공개 오픈소스 릴리스 게이트 v0.2 — 한글 원본1

날짜: 2026-09-20
상태: **현재 거버넌스 게이트**
변경 이유: GitHub Actions 자동연산을 현재 검증 전제로 사용할 수 없으므로 실행 환경과 검증 증거를 GitHub로부터 분리한다.

## 목적

Project Intersection의 공개 전환은 홍보가 아니라 연구 품질 전환이다. 외부 독자가 비공개 운영정보를 받지 않고도 연구를 읽고, 비판하고, 재현하고, 기여할 수 있어야 한다.

## 공개 전 필수 게이트

### G1 — 개인정보·도메인 분리

PASS 조건:
- 저장소 전체 도메인 경계 검토가 실제 실행 가능한 환경 또는 독립 수동 검수에서 통과하고, 사용한 commit·도구·결과가 기록됨
- 비공개 개인·가족·계정·결제·무관 운영 상태가 공개 대상에 없음
- 공개될 역사자료를 별도 개인정보 검수함
- 공개 문서가 비공개 workspace나 민감정보 위치로 독자를 유도하지 않음

GitHub CI 성공은 필수조건도 충분조건도 아니다. 사용 가능할 때 회귀검사 증거로 추가할 수 있을 뿐이다.

### G2 — 라이선스 결정

PASS 조건:
- 코드 license 명시
- 필요할 경우 문서/data license 명시
- third-party material과 license 양립성 확인
- 법적 재사용 조건이 미정인데 open source라고 표현하지 않음

라이선스 선택은 인간/법적 판단이며 자동 선택하지 않는다.

### G3 — 재현성

최소 하나의 좁은 benchmark가 다음을 갖는다.
- clean setup instruction
- pinned 또는 declared dependency
- deterministic control 또는 stochastic control 설명
- expected output
- known failure mode
- clean/external environment reproduction attempt

실행되지 않은 코드는 재현 완료로 세지 않는다.

### G4 — 반증 가능성

공개 선두 claim에 다음이 있어야 한다.
- operational definition
- strongest competing hypothesis
- kill condition
- failure region
- evidence-status label
- synthetic / external evidence 경계

### G5 — 독립 공격

넓은 공개 claim 전에:
- 원 artifact 작성자가 아닌 reviewer가 benchmark를 깨려는 시도를 최소 1회 수행
- unresolved criticism을 숨기지 않음
- failed replication을 보존

human 또는 실제 이질적인 외부 model review를 사용할 수 있으나, 같은 모델의 역할놀이를 독립 재현으로 부르지 않는다.

### G6 — 창립자 독립성

비공개 founder coaching 없이 reviewer가:
- target claim 이해
- baseline 하나 재현
- 의미 있는 약점 최소 1개 식별
- 다음 test 최소 1개 제안
할 수 있어야 한다.

### G7 — 기여 표면

공개 저장소는 최소:
- CONTRIBUTING
- code of conduct
- bug / replication / criticism / hypothesis 이슈 경로
- provenance/attribution 규칙
- correction/retraction 정책
- maintainer decision procedure
를 제공한다.

### G8 — claim 절제

공개 문서는 다음을 주장하지 않는다.
- 모든 인간/AI에 대한 universal benefit
- synthetic test만으로 empirical validation
- CI 성공만으로 scientific validation
- popularity·institutional attention·external support로 진리 판정
- 관련 literature comparison 없이 novelty 확정

### G9 — 안전·오용 검토

benchmark/tool 공개 전:
- plausible misuse 식별
- secret/private credential 제거
- 세부 공개가 해로운 capability를 실질적으로 높이는지 검토
- 필요하면 specification/result만 공개하고 위험 구현 세부는 보류

### G10 — 공개 영향 baseline

초기 public impact 상태를 사실대로 기록한다.

reach, view, star, citation, discussion은 outcome-level benefit이 아니다.
외부 benefit/harm 상태는 연구 impact ledger의 증거로만 바꾼다.

## 첫 공개 표면 원칙

전체 철학·헌법 프레임을 한 번에 선두에 두지 않는다.

다음 조건을 만족하는 1–2개 좁은 benchmark family를 우선한다.
- 실제 실행 가능
- 반증 가능
- 기존 AI safety 연구자에게 읽힘
- Project Intersection의 넓은 thesis가 실패해도 독립 가치가 있음

후보:
- open-world reasoning regression
- irreversible-action error
- independent correction-path evaluation

후보라는 이유로 자동 공개하지 않는다. G1–G10 통과가 필요하다.

## 릴리스 상태

`PRIVATE -> REVIEWER_SAFE -> LIMITED_PUBLIC -> OPEN_SOURCE_RESEARCH -> COMMUNITY_MAINTAINED`

상태 승격에는 해당 gate의 실제 증거가 필요하다.
낮은 공개 상태는 실패가 아니다. 개인정보·엄밀성·재현성을 훼손하는 성급한 공개가 실패다.

## 핵심 규칙

오픈소스는 단순 열람 허용이 아니라 외부인이 실제로 연구를 검사하고 반증할 수 있는 능력을 주는 것이다.
