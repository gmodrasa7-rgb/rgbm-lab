# AGENTS.md — Project Intersection 저장소 작업 지침

AI 에이전트는 작업 전에 다음 순서로 읽는다.

1. `START_HERE_KO.md`
2. `state/REPOSITORY_OPERATING_MANIFEST_v1.json`
3. `docs/index/WHERE_TO_EDIT_KO.md`
4. 작업 대상 영역의 `INDEX_KO.md`
5. 실제 current artifact

핵심:
- 한국어 최신 current가 정본이다.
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
