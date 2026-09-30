# governance/incidents 목차 — 한국어 정본

상태: **ACTIVE INCIDENT NAVIGATION**

운영 중 발생한 실패를 일회성 오류로 버리지 않고 **원인·재현조건·탐지·복구·회귀방지 규칙**으로 남긴다.

## 2026-09-30

- `FULL_REPOSITORY_SCAN_TOOL_TIMEOUT_2026-09-30_KO.md` — 전수검사 시 connector round-trip/오케스트레이션 과부하. 해결: 고정 snapshot + recursive tree 1회 + 로컬분석 + 소배치 write.

## 2026-09-25

- `GITHUB_WRITE_INTERRUPTION_RECOVERY_2026-09-25_KO.md` — GitHub write 중단·복구
- `SCHEDULED_RUN_PERSISTENCE_GAP_2026-09-25_KO.md` — 예약실행 결과의 저장 지속성 공백

EN 파일은 당시 번역 provenance다.

## 규칙

같은 실패가 재발하면 새 incident를 무조건 늘리기보다 기존 원인모델의 재현범위와 회귀방지 실패를 먼저 갱신한다.
