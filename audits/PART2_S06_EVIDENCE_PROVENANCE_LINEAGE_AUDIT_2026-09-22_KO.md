# PART 2 S06 증거 출처계보·독립성 감사 — 한글 원본1
### 2026-09-22

상태: **COMPLETE / EXTERNAL REPLICATION FRONTIER OPEN**

## 핵심 관찰

현재 relation graph v0.3의 evidence node는 59개, typed evidence edge는 188개다.

출처계보를 분리하면:
- Project Intersection 내부 생산 evidence node: **58**
- 위 내부 node에서 나온 typed edge: **183**
- 외부 선행연구 map node: **1**
- 그 map에서 나온 `EXTERNAL_PRIOR_ART_INFORMS` edge: **5**
- 독립 외부 재현 node: **0**
- 독립 외부 재현 lineage: **0**
- positive support edge: **0**

따라서 `59 evidence nodes`, `188 edges`, 서로 다른 실험 ID, 서로 다른 리뷰 파일 수를 독립 확인 횟수로 바꾸는 것은 금지한다.

## 정정된 계보 모델

내부 evidence는 공통 상위 origin group `PROJECT_INTERSECTION_INTERNAL`로 표시한다. 각 실험·리뷰·edge-case의 차이는 `artifact_sublineage_id`로 보존한다.

이 구분은 중요하다.

> 공통 프로젝트 출처라는 이유로 내부 실험들이 모두 중복이라는 뜻은 아니다.  
> 서로 다른 메커니즘·실험·반례는 실제 정보증분을 만들 수 있다.  
> 그러나 그 정보증분을 **독립 외부 재현**으로 승격할 수는 없다.

외부 선행연구 map은 `EXTERNAL_PRIOR_ART_MAP_UNRESOLVED_SUBLINEAGES`로 분리한다. 그 안의 개별 논문들이 서로 독립일 수 있으나, 현재 graph node 하나만으로 각 논문의 독립성·본 프로젝트 직접 적용성·재현성을 검증했다고 보지 않는다.

## 독립성 금지규칙

1. 한 evidence node의 여러 outgoing edge ≠ 여러 독립확인.
2. 서로 다른 내부 실험파일 ≠ 자동 외부독립.
3. KO/EN mirror ≠ 독립증거.
4. 내부 review 수 증가 ≠ independent replication 증가.
5. external prior art ≠ 본 연구 직접 재현.
6. 독립확인은 파일 수가 아니라 **검증된 외부 source lineage**를 단위로 한다.

## 가장 강한 반례

내부 실험을 모두 하나의 계보로 묶으면 실제 방법론적 독립성까지 지워버릴 수 있다.

따라서 두 축을 분리한다:
- **origin independence:** 현재 외부 독립재현 0.
- **within-project information diversity:** 여러 sublineage가 존재하며 정보가치를 가질 수 있음.

전자를 0이라고 해서 후자를 0으로 만들지 않는다.

## 판정

- raw node/edge count → 독립확인 수: **KILL**
- typed provenance 보존: **KEEP**
- 내부 방법 다양성: **KEEP, 단 외부독립으로 승격 금지**
- external prior art → test/경쟁가설 생성: **KEEP**
- 현재 독립 외부 재현 주장: **FALSE_SUPPORTED**

## 구현 감사 보강

S06 재검수에서 의미규칙과 미래 consumer 사이의 잠재 불일치를 발견했다.

기존 구현은 현재 positive-support edge가 0개라 즉시 오염을 만들지는 않았지만, 향후 positive-support type이 활성화될 경우 같은 lineage에서 나온 여러 positive edge가 raw edge 수로 노출될 수 있었고, edge의 `lineage_id`가 source evidence node의 외부독립성 상태와 직접 결박되지 않았다.

수정:
- positive-support source node는 `independent_external_replication=true`이어야 한다.
- source node는 `project_claim_direct_validation=true`이어야 한다.
- edge `lineage_id`는 source node의 `source_lineage_group`과 정확히 일치해야 한다.
- 독립확인 수는 positive edge 수가 아니라 **서로 다른 검증 lineage 수**로 별도 계산한다.
- S07에서 추가된 support-scope/protocol/executor 필수 메타데이터와 회귀 테스트를 다시 정합화했다.

현재 실행증거 경계:
- 코드/회귀테스트 저장: **TRUE_SUPPORTED**
- 실제 pytest/CI PASS 관측: **UNRESOLVED**
- 외부 기관·데이터·평가자의 실제 인과적 독립성: **OUTSIDE_REPOSITORY_METADATA_SUPPORT**

따라서 저장소 메타데이터는 독립성 선언을 강제할 수 있지만, 현실 독립성 자체를 증명하는 대체물이 아니다.

## 다음 관문

**PART 2 S07 — External Validation Frontier & Minimum Replication Protocol**

어떤 최소 외부 검증이 들어와야 positive-support edge를 처음 허용할 수 있는지, population/domain·독립 reviewer lineage·provenance·falsification boundary를 사전 정의한다.
