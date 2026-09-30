# AGENTS.md — Project Intersection 저장소 작업 지침

이 저장소를 수정하는 AI 에이전트는 작업 전에 다음 순서로 읽는다.

1. `START_HERE_KO.md`
2. `state/REPOSITORY_OPERATING_MANIFEST_v1.json`
3. `docs/index/WHERE_TO_EDIT_KO.md`
4. 작업 대상 영역의 `INDEX_KO.md`
5. 실제 current artifact

## 핵심 규칙

- 한국어가 최신 정본이다. 영어는 실제 필요할 때만 만든다.
- 파일명만 보고 current를 추정하지 말고 local INDEX와 registry를 확인한다.
- compatibility pointer, archive, history, recovered는 현재 본문으로 취급하지 않는다.
- 기존 파일의 내용만 수정할 때 전체 저장소를 재스캔하지 않는다.
- 새 파일·이동·archive·역할변경 때만 구조 레지스트리와 전체 색인을 갱신한다.
- 구조 작업은 한 semantic family씩 하고 기존 inbound path가 필요하면 pointer를 남긴다.
- provenance와 negative result를 삭제하지 않는다.
- 전체검사는 recursive Git tree 1회 + `truncated=false` 확인을 사용하고 Contents API 재귀순회를 피한다.
- 다중 파일 변경은 가능하면 하나의 atomic tree commit으로 묶는다.

## 완료조건

내용수정:
- current artifact 수정
- read-back 일치

구조수정:
- local INDEX에서 새 경로 탐색 가능
- `state/REPOSITORY_CLASSIFICATION_v0_3.json`과 실제 path set 일치
- `FULL_PATH_INDEX`와 `REPOSITORY_ROLE_INDEX` 재생성
- 새 링크 깨짐 0
- 필요한 legacy pointer 보존

연구 내용 자체의 KEEP/MODIFY/HOLD/KILL 판정은 저장소 구조규칙과 별개로 증거·반례에 따라 수행한다.
