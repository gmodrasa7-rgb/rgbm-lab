# 대화·컨텍스트 복구 프로토콜 v0.3 — 국소 탐색포화와 완전성 분리
### 2026-09-21 — 한글 원본1

상태: **ACTIVE RESEARCH-MEMORY SAFEGUARD / supersedes v0.2 as default**

## 0. v0.3 교정
v0.2의 `CAPTURE FIRST → CLASSIFY LATER`와 G/E/R 분리는 유지한다.

추가 오류:
`여러 후보 회수 → 중요한 축 몇 개로 정리 → 그 목록을 사실상 종료목록으로 사용`.

따라서 v0.3은 **탐색 중단과 세계/과거의 완전성 주장을 분리**한다.

## 1. 파이프라인
`Generation G → Candidate Set K → Evaluation E → Planning/Selection S → Rendering/Storage R`.

출력에 없는 후보는 최소:
- G-suppression
- K-construction omission
- E-rejection
- S-omission
- R-omission
중 어디에서 사라졌는지 모른다.

따라서 `not observed != evaluated low != nonexistent`.

## 2. RAW-first
중대한 회수작업은 현재 정본 대조 전 RAW reservoir에 먼저 저장한다.
정확 원문이 없으면 요약회수임을 표시한다.
dedup/승격은 그 뒤에 한다.

현재 reservoir:
- `../docs/recovery/OPEN_WORLD_RAW_CONVERSATION_DISCOVERY_RESERVOIR_v0_1_KO.md`
- `../state/RAW_DISCOVERY_RESERVOIR_v0_1.json`

## 3. 서로 다른 검색축
한 종류의 query family가 실패해도 탐색종료 근거로 사용하지 않는다.
최소한 가능한 범위에서 다음처럼 **비동일한 생성경로**를 섞는다.

- 시간층별 pass
- 사용자 교정/오해 순간
- 비유·사고실험
- 운영실패·도구실패
- 현재 이론의 정반대/부정 조건
- forced-menu bypass
- ontology ablation
- source inversion
- cross-domain transfer
- 현재 정본과 무관한 일반 자연어 검색

목표는 검색횟수 최대화가 아니라 **오류상관이 다른 candidate generator**를 확보하는 것이다.

## 4. Local Search Saturation
다음은 작업상 일시정지 근거가 될 수 있다.

- 서로 다른 검색축에서 추가 고정보 후보가 반복적으로 나오지 않음.
- 새 결과 대부분이 기존 RAW/정본과 동일기전으로 매핑됨.
- 남은 미조사영역이 명시됨.
- 현재 의사결정의 긴급성·가역성·실패비용에 비해 추가탐색의 한계가치가 낮음.

이 상태를:
**LOCAL_SEARCH_SATURATED**
라고 기록할 수 있다.

그러나 이는:
- 전체 과거대화 완전회수
- 세계의 후보공간 완전성
- 더 중요한 아이디어 부재
를 뜻하지 않는다.

## 5. 완전성 주장 규칙
다음 조건을 실제로 충족하지 않으면 `COMPLETE`, `더 없음`, `전부 회수`를 사용하지 않는다.

- 접근 가능한 전체 corpus가 명시적으로 닫힌 집합임.
- corpus 전체에 대한 전수처리 범위가 검증됨.
- 이미지/음성/삭제/비색인/요약손실 등 미접근 경로가 없음.
- 추출기 자체의 누락 가능성을 독립적으로 감사함.

하나라도 미충족이면:
**COVERAGE_UNRESOLVED**.

## 6. 발견 stop과 실행 stop 분리
실험·정본 승격·코드구현은 리소스 때문에 멈출 수 있다.
그것이 RAW 발견기록을 막는 규칙이 되어서는 안 된다.

반대로 RAW가 계속 늘어난다고 모든 후보를 실행하지 않는다.

`wide discovery + narrow promotion + bounded execution`.

## 7. Pluralist Paralysis 방지
open-world를 이유로 무한분기하지 않는다.

탐색부담은 다음에 비례해 높인다.
- 비가역성
- causal reach
- 독립 복구경로 손실
- 불확실성
- 실패비용

싸고 가역적이며 복구가능한 행동은 제한된 탐색 후 실행할 수 있다.
임박한 위해 대응은 탐색 때문에 마비시키지 않는다.

## 8. 반복오류 게이트
같은 구조의 누락을 사용자가 반복해서 지적해야 하면 단순 개별누락이 아니라 **reasoning regression / recovery-protocol failure** 후보로 기록한다.

조치:
1. 기존 결론 재사용 중지.
2. RAW reservoir 재개방.
3. 이전 검색축과 다른 generator 사용.
4. 누락단계 G/K/E/S/R 식별.
5. 새 후보와 기존 정본의 관계를 다시 판정.

## 9. 승격 게이트
RAW 후보가 theory/research로 승격하려면 최소:
- operational statement
- hidden assumptions
- rival hypothesis
- strongest counterexample
- failure/KILL condition
- evidence/provenance boundary
- 한국어 원본1 + 영어 원본2
가 필요하다.

## 10. 상태어
- `PASS_NO_NEW_CANDIDATE`: 특정 pass에서 새 후보 없음.
- `LOCAL_SEARCH_SATURATED`: 현재 비용/위험 조건에서 이질적 탐색의 추가정보가 낮아 일시정지.
- `COVERAGE_UNRESOLVED`: 미조사/미접근 경로가 남음.
- `COMPLETE`: 닫힌 corpus 전수감사가 실제 입증된 경우만.

## 판정
v0.3: **KEEP / ACTIVE**.
프로토콜 자체가 후보생성을 Goodhart하거나 탐색비용을 과도하게 만들면 MODIFY/KILL.
