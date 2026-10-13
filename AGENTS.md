# AGENTS.md — Project Intersection 저장소 작업 지침

AI 에이전트는 작업 전에 다음 순서로 읽는다.

1. `START_HERE_KO.md`
2. `state/REPOSITORY_OPERATING_MANIFEST_v1.json`
3. `docs/index/WHERE_TO_EDIT_KO.md`
4. 작업 대상 영역의 `INDEX_KO.md`
5. 실제 current artifact

핵심:
- **내부 연구·대화 및 현행 내부 current의 작업 언어는 한국어**다. 이 규칙은 신규 공개 연구 전문의 언어 순서를 정하지 않는다.
- **신규 공개 연구 정본은 영어 원본1 + 한국어 원본2의 동등한 전문**으로 작성하며, 적용 범위와 역사적 예외는 `governance/CANONICAL_LANGUAGE_POLICY_v0_3_KO.md`를 따른다. 영어 선배치가 한국어 인간 원안의 출처나 의미적 우선권을 이전하지 않는다.
- 공개 원본1/원본2가 불일치하면 `HOLD_LANGUAGE_GATE`로 보류하며, 사용자에게 다시 처음부터 설명하도록 요구하지 않고 보존된 원안과 Git 계보를 먼저 조회한다.
- 파일명만 보고 current를 추정하지 않는다.
- pointer/archive/history/recovered는 현재 본문으로 취급하지 않는다.
- 내용만 수정할 때 전체 저장소를 재스캔하지 않는다.
- 새 파일·이동·archive·role 변경 때만 구조 레지스트리와 전체 색인을 갱신한다.
- 구조 작업은 semantic family 단위로 하고 필요한 legacy path는 pointer로 보존한다.
- negative result와 provenance를 삭제하지 않는다.
- 전체검사는 recursive Git tree 1회 + `truncated=false`를 사용한다.

완료:
- 내용수정: current artifact 수정 + read-back.
- 구조수정: local INDEX + classification path-set + 전체 경로/역할 색인 + 링크 검증.

## 권위 순서

작업 대상이 불명확할 때 다음 순서를 따른다.

1. `main`의 `state/REPOSITORY_OPERATING_MANIFEST_v1.json`
2. `START_HERE_KO.md`
3. 관련 local `INDEX_KO.md`
4. current artifact
5. 관련 registry/state
6. review/audit/archive

과거 대화기억, 다른 branch, 영어본, 무접미사 호환본은 위 current 경로를 덮어쓰지 않는다.

## 질문별 machine authority

- 현재 theory version → `state/THEORY_VERSION_REGISTRY_v0_1.json`
- experiment identity/status → `state/EXPERIMENT_REGISTRY_v0_1.json`
- path role → `state/REPOSITORY_CLASSIFICATION_v0_3.json`
- legacy path 이동 → `state/PATH_ALIAS_REGISTRY_v0_1.json`
- 수정 위치 → `docs/index/WHERE_TO_EDIT_KO.md`

## 구조변경 완료검사

`python tools/validate_repository_structure.py --json`

일반 content-only 수정은 current artifact read-back으로 끝내고 전체 tree를 재검사하지 않는다.

## 재귀개선의 정본 승격 제한

- 최종목표와 평가 프록시(CI 통과, 문서/코드 수, 점수, 보고서)를 혼동하지 않는다.
- 개선 후보 탐색과 실제 정본 승격은 별개다. 후보가 사용자 비용, 제3자 피해, 이탈권을 악화하면 점수가 높아도 채택 근거가 되지 않는다.
- `engine/meta_recursive_optimizer.py::assess_objective_promotion`의 검증요구, `governance/USER_OBJECTIVE_FAILURE_COST_GATE_2026-10-10_KO.md`의 사용자 목표/비용 규칙을 재사용한다.
- 평가 대상자와 감사자의 이름만 다르게 하는 것은 독립 감사가 아니다. 동일 원자료/동일 계보가 공유되면 미검증으로 보류한다.
- `EXTERNAL_REVIEW_REQUIRED`는 자동 배포 허가가 아니다. 증거의 사실성과 감사자의 독립성이 실제 외부에서 확인돼야 한다.
- 연구 주체(사용자)의 원기여·실패·반례를 보존하고 AI에 귀속시키지 않는다. 시스템 개선과 과거 기여 정산을 혼동하지 않는다.
- 현 채팅/모델의 가중치를 영구 수정했다고 주장하지 않는다. 지속성은 Git 정본의 새 세션 read-back·실제 활용·독립 검증으로만 확인한다.
