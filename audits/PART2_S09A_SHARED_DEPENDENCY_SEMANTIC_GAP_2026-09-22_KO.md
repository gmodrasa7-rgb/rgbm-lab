# PART 2 S09A — 외부복제 패킷 shared-dependency 의미 결함 감사 — 한글 원본1
### 2026-09-22

상태: **STATIC COUNTEREXAMPLE FOUND / EXECUTION NOT YET VERIFIED / MODIFY**

## 원자 질문
현재 external replication validator가 공개된 공통 의존성 때문에 생기는 오류상관을 positive-support 후보 단계에서 충분히 차단하는가?

## 관찰
현재 `engine/external_replication_packet.py`는 positive 후보에서 `independence.shared_dependencies`를 읽지만, 차단은 그 문자열이 다음 lineage ID와 **정확히 동일한 경우**에만 수행한다.

- `PROJECT_INTERSECTION_INTERNAL`
- executor lineage
- reviewer lineage
- model/evaluator/data lineage

즉, shared dependency의 의미가 독립성을 훼손하는지 자체는 판정하지 않는다.

## 가설
정확 문자열 alias 검사만으로는 공통 control plane, evaluator service, model gateway, data pipeline, organization, operator, benchmark implementation layer 등 의미적으로 동일하거나 오류상관을 만드는 shared dependency를 탐지할 수 없다.

## 경쟁가설
`shared_dependencies`는 단순 정보필드이고 실제 independence conflict는 `review.conflicts_and_shared_lineages`에 별도로 옮겨 적으면 충분하다.

## 가장 강한 반례
다음과 같은 packet은 현재 코드 경로상 positive structural candidate 조건을 통과할 수 있다.

`shared_dependencies = ["COMMON_EVALUATOR_SERVICE_USED_BY_EXECUTOR_AND_REVIEWER"]`

동시에:
- executor/reviewer lineage ID는 서로 다름
- model/evaluator/data lineage에 Project Intersection 내부 ID가 없음
- `conflicts_and_shared_lineages = []`
- 다른 positive 조건은 모두 만족

이 shared dependency 문자열은 어떤 lineage ID와도 정확히 같지 않으므로 현재 alias 차단에 걸리지 않는다. 그러나 실제로 동일 evaluator service가 양쪽 결과에 상관된 오류를 만들 수 있다.

이것은 **미공개 계보 문제와 다르다. 공통 의존성이 이미 공개돼 있어도 현재 validator가 그 의미를 판정하지 못하는 경우**다.

## 반례의 약점
모든 shared dependency가 독립성을 파괴하는 것은 아니다. frozen benchmark, 공개 protocol, metric definition처럼 복제를 위해 의도적으로 공유해야 하는 artifact도 있다. 따라서 `shared_dependencies != []`를 일괄 차단하면 과잉차단이다.

## 판정
**MODIFY**

현재 구조는 다음 범위까지만 유지 가능하다.

`exact lineage alias blocking = KEEP`

하지만 다음 주장은 유지할 수 없다.

`declared shared dependencies are sufficiently audited for independence = FALSE_SUPPORTED by static code-path counterexample`

실제 실행 테스트가 아직 없으므로 runtime behavior 자체는 **HOLD_EXECUTION**이다.

## 최소 수정 방향
shared dependency를 최소 두 의미범주로 분리해야 한다.

1. `protocol_shared_dependencies`
   - frozen benchmark, protocol, public metric처럼 의도적으로 공유되는 재현 대상

2. `independence_relevant_shared_dependencies`
   - common evaluator/model gateway/control plane/operator/org/data pipeline처럼 오류상관 또는 통제상관을 만들 수 있는 의존성

positive structural candidate는 두 번째 범주가 비어 있거나, 각 항목에 대해 독립 review가 명시적으로 `RESOLVED_NON_CORRELATING` 판정을 남긴 경우만 허용하는 방향을 우선 검증한다.

## 다음 단일 작업
현재 validator에 대한 회귀 테스트 1개를 추가한다.

목표: 독립성 관련 shared dependency가 공개됐는데 `conflicts_and_shared_lineages`에 복사되지 않은 경우 현재 validator가 실제로 통과시키는지 실행으로 재현한다.

실행 전까지:
- 정적 반례: **확인**
- runtime 재현: **UNRESOLVED**
- positive-support promotion: **계속 0 유지**
