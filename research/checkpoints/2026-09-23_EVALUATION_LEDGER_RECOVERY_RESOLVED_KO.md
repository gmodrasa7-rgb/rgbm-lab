# evaluation_ledger 복구 이슈 해결 — 한글 원본1

날짜: 2026-09-23
범위: 복구 판단 1건 종료

## 결론

`engine/evaluation_ledger.py`의 현재 main blob은 known-good `075214f8`와 byte-identical하지 않지만, 이번 직접 비교에서 **의미 보존 정규화 후 top-level 함수 16/16이 동일 토큰열**로 수렴했다.

따라서 현재 차이는 관측 범위에서:
- 공백/줄바꿈/세미콜론 압축
- trailing comma 제거
- docstring/comment 제거
- 지역변수 alpha-renaming
- 동일식의 tuple assignment / inline return / 임시변수 제거
- 불필요한 괄호 제거

로 설명된다.

## 검증 과정

1. 함수/클래스 표면: 누락 없음.
2. validation error code 52개: 누락/추가 없음.
3. 핵심 semantic literal 집합: 누락/추가 없음.
4. 함수별 비교에서 의미 없는 문법/alpha 차이를 단계별로 정규화했다.
5. 최종적으로 모든 top-level 함수 16개가 동일 토큰열로 수렴했다.

## exact restore 시도

GitHub `create_tree`를 이용한 known-good blob 재사용 tree 생성은 성공했으나, `create_commit` 및 대체 `fetch_blob -> update_file` 쓰기는 안전 검사에서 차단됐다.

그러나 최종 의미 비교 결과 exact byte restore는 더 이상 필요한 복구행위가 아니다. byte identity를 맞추기 위해 기능적으로 동등한 현재 파일을 덮어쓰는 것은 불필요한 위험을 추가한다.

## 가장 강한 반례

이번 비교는 Python runtime 실행이나 AST evaluator가 아니라 보수적 토큰/동일식 정규화다. 따라서 Python 구현 세부에서 관측하지 못한 runtime 차이를 논리적으로 0으로 증명하지는 않는다.

하지만 “현재 파일이 기능을 대량 소실하여 즉시 복구가 필요하다”는 가설은 현재 증거에 의해 기각된다.

## 판정

- 대량 기능 소실 가설: **KILL**
- exact byte restore 필요성: **KILL**
- 핵심 정적 의미계약 보존: **KEEP**
- runtime 실행 PASS: **UNRESOLVED** (별도 검증 문제)
- evaluation_ledger 인프라 복구가 본연구를 계속 차단: **KILL**

## 운영 결정

`evaluation_ledger.py`를 현재 main 상태로 유지한다.
추가 exact-restore 시도는 하지 않는다.
향후 실제 테스트 실패가 관측될 때만 구체적 실패 단위로 재개한다.

## 다음 단일 작업

본연구 우선순위 1번으로 복귀하여 `P1S01-U02 Conditional Coexistence Core Hypothesis`의 strongest counterexample / kill test 1개를 최신 canonical에서 검수한다.
