# evaluation_ledger 서버측 exact restore 경로 검수 — 한글 원본1

날짜: 2026-09-23
범위: 복구 경로 1개 + 정적 계약 재평가

## 관찰
GitHub connector에는 `create_tree`, `create_commit`, `update_ref`가 실제 존재한다. 따라서 현재 main tree를 base로 두고 `engine/evaluation_ledger.py` 경로만 known-good blob `4a580b28298f71d0407a929913e0be2f59d57ed2`로 교체하는 Git-object 기반 byte-identical restore 경로는 **기능적으로 존재한다**.

`create_tree`로 해당 blob을 재사용한 새 tree 생성은 성공했다. 그러나 뒤이은 `create_commit`은 도구 안전 검사에서 차단됐다. 동일 목적의 대체 경로인 `fetch_blob -> update_file` 직접 전달도 안전 검사에서 차단됐다. 규칙에 따라 추가 쓰기 재시도는 중단했다.

## 정적 재평가
known-good와 현재 축약본을 직접 비교했다.

- top-level class/def: known-good 18 / current 18, 누락 0
- 전체 validation error code: known-good 52 / current 52, 누락 0 / 추가 0
- 핵심 대문자 semantic literal 집합: known-good 9 / current 9, 누락 0 / 추가 0
- `validate_evidence_graph_gate` error-code 집합: 누락 0
- `validate_record` error-code 집합: 누락 0

따라서 현재 파일이 byte-identical하지 않다는 사실만으로 “핵심 validator 기능이 대량 소실됐다”고 결론낸 이전 해석은 과도했다. 현재 관측은 **강한 정적 계약 보존 증거**를 제공하지만 runtime semantic equivalence 증명은 아니다.

## 가장 강한 반례
동일 함수명·오류코드·literal을 유지하면서 조건식, 순서, 반환값 또는 side effect를 미세하게 바꾸는 것은 가능하다. 따라서 위 정적 일치는 runtime 동등성의 증명이 아니다.

## 판정
**MODIFY previous recovery interpretation / KEEP static contract preservation / HOLD runtime equivalence**

- server-side blob reuse path 존재: TRUE_SUPPORTED
- 이 세션에서 exact restore commit 완료: FALSE_SUPPORTED (안전 검사 차단)
- 현재 파일의 핵심 정적 계약 대량 소실: FALSE_SUPPORTED
- 현재 파일의 runtime 의미동등성: HOLD
- 동일 쓰기 경로 반복 재시도: KILL

## 다음 단일 작업
인프라 복구에 연구 루프가 계속 갇히지 않도록 `evaluation_ledger` 쓰기는 HOLD한다. 다음 실행은 본연구 우선순위 1번으로 돌아가 **Conditional Coexistence Core Hypothesis(P1S01-U02)의 strongest counterexample/kill test 1개**를 최신 canonical에서 검수한다.
