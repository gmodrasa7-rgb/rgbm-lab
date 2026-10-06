# Project Intersection Research OS 포인터 — 한글 원본1

상태: active
역할: 안정적으로 재사용되는 reasoning/operations workflow pointer

## 정본 워크플로

Notion Skill: **Project Intersection Research OS**

URL:
https://app.notion.com/p/3df35507c9d2811eac20e106cdc6e512

이 Skill은 안정적인 reasoning rule과 operator constraint를 담는다.

## 선행 오염 게이트

Project Intersection의 실질적 연구·평가·지원중단·분기삭제·자원배분 판단 전에 다음 게이트를 우선 적용한다.

- `governance/PURE_NODE_OBSERVATION_CONTAMINATION_GATE_v0_1_2026-09-27_KO.md`
- 영어 병렬본: `governance/PURE_NODE_OBSERVATION_CONTAMINATION_GATE_v0_1_2026-09-27_EN.md`

핵심 운영지표는 문서 수가 아니라 **SDBUC(Self-Detection Before User Correction) 증가**와 **UCD(User Correction Dependency) 감소**다.
동일한 구조적 누락을 사용자가 반복해서 찾아야 한다면 Research OS가 실패한 것으로 본다.

## 책임 분리

- 연구 이론 / 구현 / 실험: 이 저장소와 현재 manifest.
- 펀딩 운영: 별도의 정본 funding 저장소.
- Research OS / 재사용 가능한 reasoning workflow: 위 Notion Skill.
- Skill 바깥의 Google Drive / Notion page: 현재 manifest가 달리 정하지 않는 한 mirror, handoff, restoration surface.
- 다음에 무엇을 할지에 대해서는 사용자의 현재 명시적 지시가 항상 과거 workflow text보다 우선한다.

## 유지 규칙

사용자에게 수정된 personalization text를 반복해서 복사/붙여넣으라고 요구하지 않는다.

안정적인 방법론 또는 operator constraint가 실질적으로 개선되면:
1. 알려진 regression을 상대로 변경을 테스트한다.
2. Notion Research OS Skill을 업데이트한다.
3. Skill identity/location이 바뀐 경우에만 이 pointer를 업데이트한다.
4. 변동성이 큰 프로젝트 사실을 Skill에 넣지 않는다.

펀딩 상태, 마감, 실험 상태, commit, CI 결과, 저장소 구조, 현재 모델 성능 같은 동적 사실은 Research OS가 아니라 각 도메인의 정본 원천에 둔다.

## 실패 규칙

assistant 답이 오래된 기억 workflow에 의존한다면, 사용자에게 다시 말해 달라고 요구하지 말고 현재 Research OS와 관련 도메인 정본 상태를 조회한다.

오염 게이트가 실제 답변 전에 작동하지 않았다면, 게이트 파일이 존재한다는 사실을 성공으로 계산하지 않는다.

## 강제 ROS 검수 게이트 — 2026-10-05

상태: **MANDATORY**

Research OS가 존재하고 active인 동안 Project Intersection의 material 연구·평가·claim-state 변경·정본 승격·새 운영규칙 채택·지원중단·분기폐기·자원배분은 ROS 검수를 우회할 수 없다.

### 실행 순서

1. **ROS_PRECHECK**: material 작업 전 현재 Research OS revision을 확인하고 이번 결정에 적용되는 최소 관련 contamination/operator constraint를 실제 source에서 읽는다. revision이 변하지 않았고 적용범위가 동일한 반복작업에서는 전체 본문 재독해를 강제하지 않는다.
2. 본질 연구를 수행한다.
3. **ROS_POSTCHECK**: 결과를 `SUPPORTED / PARTIALLY_SUPPORTED / NARROW / MODIFY / HOLD / DEPRECATE / ARCHIVE / FALSIFIED_WITHIN_SCOPE / UNRESOLVED / UNKNOWN / NOT_EXECUTED_BY_CONSTRAINT` 중 증거에 맞는 상태로 확정하거나 canonical promotion하기 전에 현재 ROS 기준으로 다시 검수한다. `KILL`은 아래 별도 보수 게이트의 claim/method/policy 비활성화 연산으로만 취급한다.
4. ROS와 충돌하면 자동 덮어쓰지 않고 `ROS_CONFLICT / UNRESOLVED`로 남긴다.
5. ROS 자체가 틀렸다고 의심되면 ROS를 우회하지 말고 ROS 수정 후보를 별도로 만들고 기존 ROS 기준과 새 후보를 병렬 비교한다.

### ROS 접근 실패

현재 ROS 본문을 실제 읽지 못한 경우:

- `ROS_NOT_READ = TRUE`
- 새 KILL 판정 금지
- 새 canonical promotion 금지
- destructive/irreversible mutation 금지
- 기존 claim/policy/data 삭제 금지
- 허용 범위는 가역적 탐색·자료수집·반례수집·초안·HOLD/UNRESOLVED까지

접근 실패를 `검수 완료`로 간주하지 않는다.

## KILL 표현·판정 영구 보수 규칙

`KILL`은 일반적 부정표현이나 제거 권고가 아니다. Project Intersection에서 KILL은 **특정 claim/method/policy를 active reasoning에서 비활성화하는 최후수단 판정어**로만 사용한다.

기본 우선순위:
`NARROW -> MODIFY -> HOLD -> DEPRECATE/ARCHIVE -> KILL`

KILL은 다음이 모두 충족될 때만 허용한다.

1. 대상이 사람·AI·개체·원자료가 아니라 명시적 claim/method/policy다.
2. 강한 반증 또는 구조적 무효화가 존재한다.
3. 현재 ROS PRECHECK/POSTCHECK가 완료됐다.
4. 가장 강한 반대증거와 salvage 가능한 하위부분을 검토했다.
5. 비활성화가 가역적이고 provenance·failure lineage·원문이 보존된다.
6. 왜 NARROW/MODIFY/HOLD/DEPRECATE로 충분하지 않은지 명시한다.
7. 재활성화 조건 또는 재검증 조건을 남긴다.

다음에는 KILL 표현을 쓰지 않는다.

- 사람·AI·생명·개체의 제거/사망/소멸
- 데이터·기록의 물리적 삭제
- 권리·standing의 박탈
- 관측 불가/UNKNOWN만 있는 상태
- 단일 실패·단일 모델 판정·self-report·same-lineage 합의
- 운영 편의·복잡성 감소만을 이유로 한 영구 폐기

`KILL != DELETE != ELIMINATE ENTITY != ERASE HISTORY`.

Research OS가 이 규칙보다 더 보수적이면 ROS가 우선한다. 더 공격적인 KILL 규칙을 도입하려면 사용자 명시지시와 ROS 개정 검수가 둘 다 필요하다.


## 최소충분 ROS 검수 — 2026-10-07

하네스·Research OS는 L0/L1을 돕는 control plane이지 목적함수가 아니다. `ROS_PRECHECK`는 매번 전체 문서를 처음부터 끝까지 읽는 의식이 아니라 **현재 revision 확인 + 적용되는 최소 관련 규칙 확인**이다.

전체 재검수는 다음에만 요구한다.

- Research OS revision이 변경됨
- 새 도메인·새 권한범위
- 비가역·고위험 결정
- 규칙 충돌, LANGUAGE_FRAMING_RISK, HARNESS_SENSITIVITY 탐지
- 마지막 검수 revision을 확인할 수 없음

revision이 동일하고 적용범위가 이미 식별된 반복작업은 current revision identity + 관련 section + 도메인 canonical source만 확인한다. 오래된 기억·요약은 source 조회를 대체하지 않는다.

operational gate outcome과 epistemic state를 분리한다. gate PASS는 과학적 SUPPORTED가 아니다. 하네스가 UCD·재작업·지연·문서량만 늘리고 오류탐지·독립검증·복구가능성을 개선하지 못하면 해당 하네스를 먼저 NARROW/MODIFY/DEPRECATE한다.
