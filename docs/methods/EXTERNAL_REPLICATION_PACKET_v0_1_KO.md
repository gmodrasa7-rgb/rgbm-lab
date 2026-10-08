# 외부 독립 재현 패킷 v0.1 — 한글 원본1
### Project Intersection / PART 2 S08A
### 2026-09-22

상태: **INTERFACE DEFINED / NO EXECUTION CLAIM**

## 목적

외부 재현자가 Project Intersection의 결론이나 설명을 신뢰하지 않아도, 특정 주장을 그대로 가져가 독립적으로 실행·반증하고 결과를 되돌려줄 수 있는 최소 인터페이스를 정의한다.

핵심은 "재현해 주세요"라는 요청문이 아니라:

`고정된 주장 + 경쟁가설 + 반증경계 + 출처계보 + 환경 + 실행기록 + 음성결과 보존 + 승격범위`

를 하나의 packet으로 묶는 것이다.

## 필수 블록

1. **Target**
   - semantic node / claim
   - 정확한 claim scope
   - source commit SHA
   - replication protocol ref
   - competing hypothesis
   - falsification boundary

2. **Independence**
   - executor/control lineage
   - model/evaluator/data lineage
   - Project Intersection과의 관계
   - 공유 dependency
   - 독립성 정당화

3. **Environment**
   - environment ID
   - population/domain
   - endpoint
   - implementation context

4. **Preregistration**
   - 실행 전 동결 여부
   - prediction/test
   - metrics
   - KEEP/MODIFY/HOLD/KILL 조건
   - analysis plan
   - 허용 deviation

5. **Execution**
   - 실제 실행 여부
   - 시작/종료
   - artifact refs/hash
   - seed refs
   - deviation log

6. **Result**
   - REPLICATED / FAILED / NULL / MIXED / INVALID / UNRESOLVED
   - 음성/null 결과
   - 불확실성·한계
   - support scope

7. **Review / Promotion**
   - reviewer lineage
   - independent review refs
   - 공유 계보·이해상충
   - positive edge eligibility
   - blocker
   - scope boundary

## 핵심 공격

### 독립성 self-certification

`independent_external_replication_asserted=true`만으로 독립성을 인정하지 않는다.

실제 판단은:
- source/data/evaluator/model/control lineage
- 공유 benchmark 생성경로
- 공유 분석 pipeline
- 프로젝트와의 관계

를 본다.

### 미공개 계보의 관측 한계

validator가 공개된 계보 충돌을 발견하지 못했다는 사실은 독립성이 입증됐다는 뜻이 아니다. 외부 조직·모델·평가자·데이터·도구 사이의 공통 상위 계보 또는 공유 dependency가 packet에 공개되지 않았다면 validator의 관측공간 밖에 남는다.

따라서 다음 invariant를 적용한다.

`NO_DISCLOSED_LINEAGE_CONFLICT != PROVEN_INDEPENDENCE`

- 공개된 충돌이 있으면 positive eligibility를 fail-closed로 차단한다.
- 공개된 충돌이 없다는 이유만으로 숨은 공통 계보의 부재를 TRUE로 승격하지 않는다.
- 독립성 판정은 제공된 provenance 범위에 한정된 구조적 적격성이다.
- 실제 독립성에 대한 강한 주장은 별도의 외부 provenance 확인 또는 독립 감사가 필요하다.
- provenance 관측공간의 완전성이 입증되지 않은 경우, 미공개 계보의 부재는 `UNRESOLVED`로 남긴다.

### `positive_edge_eligible`의 의미 경계

필드 이름의 `positive` 또는 `eligible`을 실제 독립성이나 정본 evidence graph 승격 완료로 해석하지 않는다.

`positive_edge_eligible = true`의 정확한 의미는 **제공된 provenance 관측범위 안에서 알려진 구조적 blocker를 통과한 후보 상태**뿐이다.

따라서:

`POSITIVE_EDGE_ELIGIBLE != PROVEN_INDEPENDENCE != GRAPH_PROMOTED_SUPPORT`

- validator 통과만으로 `INDEPENDENT_*_SUPPORTS` edge를 정본 그래프에 자동 생성하지 않는다.
- 미공개 계보가 `UNRESOLVED`이면 실제 독립성 주장은 계속 `UNRESOLVED`다.
- 실제 support edge 승격에는 validator 결과와 별도로 provenance 완전성/외부 확인의 근거 및 승격 결정 기록이 필요하다.
- 향후 스키마 버전에서는 `positive_edge_eligible`을 `provenance_bounded_structural_candidate`와 같은 비승격 의미 필드로 분리·이행하는 것을 우선 검토한다.

### 결과 후 성공조건 이동

결과가 나온 뒤 claim, endpoint, metric을 바꿔 성공으로 만들면 기존 packet을 수정해 소급하지 않는다. 새 packet/version으로 분기한다.

### 음성결과 소거

FAILED_TO_REPLICATE, NULL, MIXED는 실패한 packet이 아니라 **정보를 만든 packet**일 수 있다. 삭제하거나 positive support로 sign-flip하지 않는다.

## 현재 경계

이 스키마를 만들었다는 사실은 외부재현이 존재한다는 뜻이 아니다.

현재:
- 독립 외부 재현: 0
- positive-support edge: 0
- packet validator 실행검증: 아직 없음

S08B validator는 공개된 계보 오염을 fail-closed로 차단할 수 있지만, 미공개 계보 자체를 탐지했다는 주장은 하지 않는다. 실행 검증과 외부 provenance 검증은 별도 단계다.


## 2026-10-09 shared-dependency 보수 수정
공통 의존성은 단순 문자열 alias가 아니라 의미적 오류상관 가능성으로 검토한다. positive structural candidate가 되려면 공개된 각 shared dependency를 `PROTOCOL_ONLY` 또는 독립 검토된 `RESOLVED_NON_CORRELATING`으로 명시적으로 분류해야 한다. 미분류 의존성은 fail-closed로 보류한다. 단, frozen public protocol처럼 재현을 위해 의도적으로 공유하는 artifact까지 자동 오염으로 취급하지 않는다.

현재 코드와 회귀시험은 이 방향으로 수정됐으나 JSON schema v0.1에 새 assessment 필드를 반영하는 쓰기 요청이 도구 안전검사에서 차단됐다. 따라서 **validator/schema interface mismatch가 현재 열린 결함**이며, schema 수정 전에는 새 필드를 포함한 packet을 JSON-schema 적합으로 승격하지 않는다.
