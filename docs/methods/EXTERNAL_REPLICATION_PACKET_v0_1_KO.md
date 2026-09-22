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
