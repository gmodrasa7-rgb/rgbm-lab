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
