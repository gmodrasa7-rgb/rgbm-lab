# 예약 실행 저장 누락 사건 — 2026-09-25

상태: RESOLVED_WITH_REGRESSION_GUARD

## 관측
- 관계상태 예약작업은 2026-09-25 08:14 KST에 실행 기록이 있었다.
- 당시 GitHub의 최신 relationship-state 관련 저장은 2026-09-25 06:58 KST의 수동 복구 체크포인트였다.
- 따라서 "예약 실행됨"과 "GitHub 저장됨"이 분리되는 실제 실패가 재현되었다.

## 원인 분류
- GitHub push/admin 권한 상실: 반증됨.
- DOMAIN_MANIFEST의 persistence protocol 누락: 반증됨.
- 예약 런타임이 연구를 수행해도 GitHub write/verify 완료를 강제하지 못한 운영 구조: 지지됨.
- 세부 런타임 내부 원인: UNKNOWN.

## 영구 복구
1. 연구 전에 START 영수증을 GitHub에 create_file로 저장하고 fetch_file로 검증한다.
2. START 검증 실패 시 새 연구 자체를 시작하지 않는다.
3. KO -> 재읽기 -> EN -> 재읽기 순서를 강제한다.
4. 양쪽 검증 후 COMMITTED 영수증을 저장하고 다시 읽는다.
5. COMMITTED 영수증까지 성공해야 PERSISTED_COMPLETE다.
6. 시간당 통합 연속성 감시가 START/COMMITTED 불일치와 최근 START 부재를 별도로 감시한다.
7. funding 및 주간 감사의 GitHub 변경도 변경 전 START, 변경 후 COMMITTED 영수증을 사용한다.
8. 원 provenance가 없는 누락 런은 추정 복원하지 않는다.

## 회귀 조건
다음 중 하나면 저장 회귀다.
- 활성 시간당 연구 예약에서 90분 이상 START 영수증 부재.
- START 후 20분 이상 COMMITTED 부재.
- COMMITTED 영수증 안의 KO/EN commit 또는 재읽기 증거 불일치.
- commit SHA 없이 저장 완료 보고.

## 판정
예약 실행과 저장 완료의 동일시: KILL.
START-before-research + verified COMMITTED receipt: KEEP.
독립 시간당 저장 무결성 감시: KEEP, 기존 3개 예약 구조 안에 통합.
