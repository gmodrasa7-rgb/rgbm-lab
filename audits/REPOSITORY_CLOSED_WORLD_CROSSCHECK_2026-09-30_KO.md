# 저장소 Closed-World 교차검증 감사 — 2026-09-30

상태: **STRUCTURAL COVERAGE VERIFIED FOR SOURCE COMMIT / SEMANTIC CLEANUP NOT YET COMPLETE**

## 기준점
- repository: gmodrasa7-rgb/rgbm-lab
- branch: main
- source commit: 4e0de309bb052dbb7a078191f7fd10642383b829

## 방법 A — Git recursive tree
- total tree entries: 1,486
- blobs: 1,393
- trees: 93
- truncated: false
- 따라서 source commit의 path enumeration은 Git tree 응답 범위 안에서 잘리지 않았다.

## 방법 B — Contents API 독립 spot-check
같은 source commit에서 직접 child 수를 비교했다.
- ROOT: 58 = tree 58
- theory: 169 = tree 169
- experiments: 54 = tree 54
- state: 64 = tree 64
- 네 표본 모두 file/dir 수까지 일치.

## 방법 C — 기존 역할분류와 path-set 비교
- REPOSITORY_CLASSIFICATION_v0_2 entries: 1,357
- current snapshot에 있으나 classification에 없는 path: 36
- classification에 있으나 current snapshot에 없는 stale path: 0

누락 36은 대부분 2026-09-30 후속 연구·감사·운영파일이며, state/ARTIFACT_INVENTORY_v0_3.json 자체의 자기누락도 포함한다.

## 방법 D — 이전 inventory와 path-set 비교
- ARTIFACT_INVENTORY_v0_3 entries: 1,294
- current snapshot 신규/누락: 99
- stale: 0
- 따라서 v0.3는 현 구조를 대표하는 최신 inventory가 아니다.

## 방법 E — commit-diff 역검증
마지막 역할분류 갱신 이후 HEAD까지의 Git diff에서 새 파일 수와 tree set-diff 누락을 대조했다.
- 분류 갱신 이후 새 파일: 33
- 기존 분류표 자기누락: 1
- 합계 34
- 당시 tree set-diff 누락 34와 정확히 일치.
- 이후 timeout 사고기록과 저부하 프로토콜 2개가 추가되어 현재 source commit 기준 classification gap은 36.

## 방법 F — Experiment registry vs physical directories
- experiments 최상위 실제 디렉터리: 48
- registry unique paths: 47
- registry가 가리키지만 물리경로가 없는 항목: 0
- 물리경로는 있으나 registry에 없는 항목: experiments/E_RACD_01_relational_affect_causal_decomposition

## exact duplicate
- 동일 blob SHA를 공유하는 duplicate groups: 42
- 해당 경로 수: 84
- 상당수는 접미사 없는 파일과 EN/KO 호환본 또는 역사적 compatibility copy다.
- exact duplicate는 자동 삭제 근거가 아니며 semantic lineage 확인 후 정리한다.

## 구조상 큰 영역
- experiments 262 blobs
- research 226
- theory 218
- docs 156
- governance 155
- audits 109
- state 64
- tests 48
- root 41
- engine 32
- runtime 27

## 결론
1. source commit의 실제 파일 존재목록은 1,393 blob으로 고정 가능하다.
2. 기존 1,294/1,357 기반 색인은 현재 HEAD보다 뒤처져 있다.
3. 먼저 closed-world inventory와 전체 path index를 정본화해야 한다.
4. 그 뒤 semantic role / current-vs-history / duplicate lineage / orphan / registry gap을 정리한다.
5. 대량 이동·삭제는 reference graph와 read-back 검수 전 금지한다.

## 운영 연결
- state/ARTIFACT_INVENTORY_v0_4.json
- docs/methods/LOW_LOAD_FULL_REPOSITORY_SCAN_PROTOCOL_v0_1_KO.md
- governance/incidents/FULL_REPOSITORY_SCAN_TOOL_TIMEOUT_2026-09-30_KO.md
