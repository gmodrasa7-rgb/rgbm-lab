# GitHub 쓰기 중단 사건 기록 — 2026-09-25

상태: 원인 분리 및 복구 경로 검증

## 관측
- 저장소: `gmodrasa7-rgb/rgbm-lab`
- 기본 브랜치: `main`
- 현재 저장소 권한은 admin/maintain/push/pull 모두 허용 상태다.
- 2026-09-25 00:13 KST까지 relationship-state Run 012의 KO/EN 커밋이 정상 생성되었다.
- 별도 최근 실행에서는 GitHub 쓰기 호출이 실행 중 안전검사에서 차단된 사례가 확인되었다.
- 따라서 저장 중단을 계정 인증·push 권한 상실로 설명하는 가설은 현재 증거와 맞지 않는다.

## 가장 강한 현재 원인
GitHub 자체 권한 장애가 아니라, 일부 자동 실행의 쓰기 단계가 도구 안전검사/실행 경로에서 차단되어 커밋 단계에 도달하지 못하는 운영 실패다. 어떤 문구나 크기가 차단을 유발하는지는 현재 관측만으로 확정하지 않는다.

## 복구 규칙
1. 일반 연구 저장은 저수준 `create_commit/create_tree/update_ref`보다 GitHub Contents API의 `create_file/update_file` 경로를 우선한다.
2. 신규 연구 회차는 기존 파일 덮어쓰기 대신 append-only 신규 파일 1개 단위로 저장한다.
3. 한국어 원본1을 먼저 저장하고 실제 commit SHA를 받은 뒤 영어 원본2를 별도 파일로 저장한다.
4. 각 쓰기 뒤 `fetch_file`로 즉시 재읽어 내용과 blob SHA를 검증한다.
5. 쓰기가 차단되면 동일한 큰 요청을 반복하지 않는다. 원인을 기록하고 더 작은 독립 파일 단위로 축소한다.
6. KO 성공/EN 실패처럼 부분 저장이 생기면 다음 신규 연구보다 누락 쌍 복구를 먼저 수행한다.
7. 실제 commit SHA와 재읽기 검증이 없으면 '저장 완료'라고 기록하지 않는다.

## 누락 처리
Run 012 이후 자동 실행이 있었더라도 실제 GitHub 커밋이 확인되지 않는 회차는 저장 완료로 간주하지 않는다. 원 출력의 provenance를 회수할 수 있을 때만 별도 backfill하고, 추정으로 과거 회차 내용을 만들어내지 않는다.

## 판정
- GitHub 권한/인증 장애: FALSE_SUPPORTED
- 쓰기 실행 경로 안전검사 차단: TRUE_SUPPORTED
- 특정 문구/파일크기가 단독 원인이라는 주장: UNRESOLVED
- 작은 append-only Contents API 저장 + 재읽기 검증으로 운영 복구: KEEP
