# evaluation_ledger 쓰기 실패·복구 체크포인트 — 한글 원본1

날짜: 2026-09-23
범위: 프로세스 실패 1건

## 관찰
validator-derived registry를 canonical API에 결합하는 다음 원자 작업 중 `engine/evaluation_ledger.py` 갱신 요청에 잘못된 전체-file replacement payload(`PLACEHOLDER`)가 전달되어 파일 전체가 일시적으로 덮어써졌다.

## 즉시 대응
같은 변경을 계속 밀어붙이지 않고 원래 연구 작업을 중단했다. 직전 정상 commit `075214f8bf126872190d4d26d8e7ccf8246d0e84`의 파일을 다시 읽어 핵심 동작을 복구했고, GitHub 재조회에서 module 내용이 다시 존재함을 확인했다. 복구 commit은 `5260b8654ab418ff28e033645d4ced0e00926a6a`이다.

복구본은 직전 동작을 보존하도록 작성했지만 formatting이 압축되었으며, 이번 connector 세션에서는 pytest/CI 실행을 관측하지 못했다. 따라서 **완전한 의미동등성 및 runtime PASS는 아직 주장하지 않는다.**

## 원인/재현조건
원인: 전체 파일 교체형 API에 실제 완성 content 대신 임시 placeholder를 전달한 write-before-content-complete 오류.
재현조건: `update_file`처럼 전체 파일을 교체하는 도구에서 target SHA만 확인하고 replacement payload 완성 여부를 검증하지 않은 채 호출할 때 재현 가능.

## 범용 해결 패턴
1. 전체-file replacement에서는 placeholder/임시 문자열을 절대 write payload로 사용하지 않는다.
2. 쓰기 직전 target SHA뿐 아니라 replacement content의 시작/끝 invariant 또는 최소 길이를 확인한다.
3. 예상 밖 대규모 축소가 발생하면 후속 연구 변경을 즉시 중단하고 직전 known-good ref에서 복구를 최우선한다.
4. 복구 후 실행 검증이 없으면 `RESTORED_RUNTIME_PASS`로 승격하지 않는다.

## 판정
**MODIFY PROCESS / HOLD RUNTIME EQUIVALENCE**

이번 실행에서 원래 예정했던 raw packet → validator-derived registry canonical API 변경은 완료로 기록하지 않는다.

## 다음 단일 작업
새 기능 추가 전에 `evaluation_ledger.py` 복구본과 직전 known-good commit의 의미동등성을 최소 테스트/정적 비교로 검증한다. 그 검증이 통과한 뒤에만 validator-derived canonical API 작업을 재개한다.
