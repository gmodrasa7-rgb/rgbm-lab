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
