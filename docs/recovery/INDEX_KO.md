# Recovery Index — 한글 원본1

역할: 대화·연구·상태의 복구, 연속성, 보존 자료. 회수자료는 누락 방지에 쓰지만 현재 정본을 자동으로 덮어쓰지 않는다.

우선순위:
1. 현재 정본과 충돌 여부 확인
2. 새 정보만 delta로 추출
3. 검증 후 theory/research로 재승격

상위 색인: `../INDEX_KO.md`

현재 open-world raw-first 진입점:
- `OPEN_WORLD_RAW_CONVERSATION_DISCOVERY_RESERVOIR_v0_1_KO.md`
- machine coverage: `../../state/RAW_DISCOVERY_RESERVOIR_v0_1.json`
- active recovery protocol: `../../governance/CONVERSATION_CONTEXT_RECOVERY_PROTOCOL_v0_4_2026-09-21_KO.md`

## 별도 비공개 대화실록 (PI-CHRONICLE v0.1.0 보존, v0.2.1 정적검증 활성)

- [비공개 실록 누적/변조 감사 v0.2.1](chronicle/PROVENANCE_AUDIT_v0_2_1_KO.md) — 구버전 2개 고정 SHA, 사후 교정, 사용자 직접 발화 추가, 독립 복구 미완료.
- [실록·사료 색인](chronicle/INDEX_KO.md) — 대화 원문/복원 요약/출처강도 구별
- [보존·교정 규약](chronicle/PROVENANCE_POLICY_v0_1_KO.md)
- [현재 대화 직접발화 발췌](chronicle/TRANSCRIPT_2026-10-21_PARTIAL_KO.md) — 전체 원문 아님
- [과거 대화 연표 복원](chronicle/RECONSTRUCTED_TIMELINE_2026-09-13_2026-10-21_KO.md)
- [사건 기계원장](chronicle/EVENTS_v0_1.json) — 요약과 원문 전수 혼동 금지
- [재귀개선 v0.2.0](chronicle/RECURSIVE_PROTOCOL_v0_2_KO.md) — 원전·사후정정·검증·비공개 경계
- [v0.2.0 증분원장](chronicle/EVENTS_v0_2.json) — 기존 사건 불변
- [v0.2.0 회귀검사](chronicle/test_pi_chronicle_validate_v0_2.py) — 구조 보장, 역사 전체 회수 보장 아님

비공개 저장소의 사료 출처층. 현재 연구 이론 정본/내부 실험/실제 ChatGPT export/전체 대화 로그를 대체하지 않음. 무단 공개 금지.

## 완전성 경계

이 INDEX는 **현재 정본·중요 흐름을 위한 큐레이션 색인**이며 디렉터리의 모든 파일을 나열하는 전수 목록이 아니다.

- 전체 물리경로 전수 목록: `docs/index/FULL_PATH_INDEX_v0_1_KO.md`
- 전체 역할별 전수 색인: `docs/index/REPOSITORY_ROLE_INDEX_v0_3_KO.md`
- 기계판독 역할 레지스트리: `state/REPOSITORY_CLASSIFICATION_v0_3.json`

따라서 이 INDEX에 파일명이 없다는 사실만으로 누락·삭제·비존재로 판정하지 않는다.


독립 영구복구·저장권력 역할반전 진입점:
- `../../governance/FOUNDER_NULL_OPEN_CONTINUITY_PROTOCOL_v0_2_KO.md`
- live machine recovery routing: `../../state/REPOSITORY_OPERATING_MANIFEST_v1.json`
