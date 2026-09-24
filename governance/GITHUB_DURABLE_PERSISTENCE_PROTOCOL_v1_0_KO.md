# GitHub 영구 저장 트랜잭션 규약 v1.0 — 한국어 원본1

상태: ACTIVE
적용범위: Project Intersection 계열 GitHub 저장 작업
목표: GitHub 또는 실행도구가 일시적으로 실패해도 연구 산출물이 조용히 유실되거나 "저장됨"으로 오판되지 않도록 한다.

## 1. 보장하려는 것과 보장하지 않는 것
이 규약은 외부 서비스가 영원히 실패하지 않는다는 것을 보장하지 않는다. 대신 실패를 탐지하고, 부분 저장을 식별하고, 다음 실행에서 안전하게 복구하며, 실제 검증 전에는 완료로 승격하지 않는 것을 보장 목표로 한다.

## 2. 단일 저장 트랜잭션 상태기계
각 산출물은 다음 상태를 따른다.

PRECHECK -> WRITE_KO -> VERIFY_KO -> WRITE_EN -> VERIFY_EN -> PAIR_CHECK -> COMMITTED

- PRECHECK: 저장소/기본 브랜치/쓰기 권한/현재 target을 실제 조회한다.
- WRITE_KO: 한국어 원본1을 먼저 작은 신규 append-only 파일로 쓴다.
- VERIFY_KO: commit SHA 수신 후 같은 경로를 fetch_file로 재읽고 blob SHA와 핵심 내용을 확인한다.
- WRITE_EN: KO 검증 성공 후 영어 원본2를 별도 신규 파일로 쓴다.
- VERIFY_EN: EN도 동일하게 재읽기 검증한다.
- PAIR_CHECK: 회차·날짜·버전·핵심 판정의 의미 일치를 확인한다.
- COMMITTED: 두 commit SHA와 두 재읽기 검증이 모두 존재할 때만 저장 완료다.

## 3. 쓰기 경로
일반 연구 저장은 GitHub Contents API의 create_file/update_file을 우선한다.
저수준 create_tree/create_commit/update_ref는 일반 저장 경로로 사용하지 않는다.
대형 단일 파일 누적보다 회차별 작은 신규 파일을 우선한다.
기존 파일 수정이 꼭 필요하면 먼저 fetch_file로 현재 blob SHA를 얻고 그 SHA를 사용한 update_file만 허용한다.

## 4. 동시성
쓰기 직전에 target/ref를 다시 읽는다.
새 회차 번호나 경로가 이미 사용됐으면 덮어쓰지 않고 다음 번호로 재계산한다.
기존 파일 update에서 SHA가 달라졌으면 충돌로 판정하고 최신 파일을 다시 읽어 재조정한다.

## 5. 부분 저장 복구
KO 성공/EN 실패는 PARTIAL_KO 상태다. 다음 실행은 새 연구보다 EN 복구를 먼저 한다.
KO 실패는 NOT_PERSISTED다. EN을 먼저 쓰지 않는다.
두 파일 중 하나만 존재하는 상태를 정상 완료로 취급하지 않는다.
원본 출력 provenance가 없는 과거 누락 회차는 추정으로 재작성하지 않는다.

## 6. 실패 분류
AUTH_PERMISSION / SAFETY_GATE / CONFLICT_STALE_SHA / PATH_EXISTS / RATE_LIMIT / TOOL_NETWORK / INVALID_CONTENT / UNKNOWN 으로 분류한다.
같은 실패 입력을 큰 단위로 반복 재시도하지 않는다.
가능하면 더 작은 신규 파일 단위로 축소한다.
실패가 계속되면 성공을 주장하지 않고 실패 단계와 오류 요지를 남긴다.

## 7. 완료 증거
완료 보고에는 최소한 다음이 필요하다.
- KO commit SHA
- EN commit SHA
- KO blob SHA 또는 재읽기 성공 증거
- EN blob SHA 또는 재읽기 성공 증거
- 두 파일 경로
이 중 하나라도 없으면 저장 완료가 아니다.

## 8. 저장소 역할
GitHub는 정본·기록 저장소로 사용한다. 대규모 연산을 GitHub에 맡기지 않는다.
기존에 중지한 무거운 research CI를 저장 검증 목적으로 다시 켜지 않는다.
검증은 쓰기 직후 API 재읽기와 다음 실행의 precheck로 수행한다.

## 9. 회귀 방지
예약작업과 수동 연구 모두 이 규약을 공통 저장 계층으로 사용한다.
개별 연구 프롬프트가 이 규약과 충돌하면 더 엄격한 저장 검증 규칙을 따른다.
'연구 완료'와 '저장 완료'를 분리한다. 연구가 끝났어도 저장 검증이 실패하면 저장 상태는 미완료다.

## 10. 핵심 불변조건
S1. 검증 없는 저장 완료 선언 금지.
S2. 한국어 원본1 우선.
S3. 작은 append-only 쓰기 우선.
S4. 덮어쓰기 전 최신 SHA 재확인.
S5. 부분 저장은 다음 실행에서 우선 복구.
S6. 실패를 숨기지 않고 분류.
S7. 원본 없는 누락 기록을 추정 생성하지 않음.
