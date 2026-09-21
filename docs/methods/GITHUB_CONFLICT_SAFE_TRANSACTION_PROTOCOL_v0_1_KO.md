# GitHub 충돌 안전 트랜잭션 프로토콜 v0.1

상태: **ACTIVE METHOD / 한글 원본1**
목적: GitHub를 저장소로 사용할 때 stale SHA, main 이동, partial write, 호출 과부하, 교차파일 의미충돌 때문에 연구 흐름이 멈추는 것을 범용적으로 방지한다.
적용범위: Project Intersection의 GitHub 저장·정리·감사·상태동기화 작업.

## 0. 핵심 원칙

> **하나의 논리 상태 전이는 하나의 검증 가능한 Git transaction으로 저장한다.**

“파일 하나 = transaction”이 아니다. 같은 stage/count/pointer를 함께 바꾸는 파일들은 하나의 논리 transaction이다.

## 1. 쓰기 전 snapshot 고정

모든 쓰기 batch 시작 시 current main에서 동시에 기록한다.

- `H0`: current main commit SHA
- `T0`: `H0`가 가리키는 Git tree SHA
- 변경 대상 기존 파일의 blob SHA
- 필요한 경우 현재 semantic stage / counts / pointer

이 snapshot 이후 얻은 값과 이전 대화·기억의 값을 혼용하지 않는다.

### 금지
- 이전 turn의 blob SHA를 현재 write에 그대로 사용
- commit SHA를 tree SHA로 저장
- “아마 main이 그대로일 것” 가정
- 화면에 보인 완료문구를 current main 검증 대신 사용

## 2. 변경 집합을 먼저 완성

쓰기 전에 메모리상에서 전체 mutation set을 만든다.

예:
- KO 원본1
- EN 원본2
- index pointer
- state count/pointer
- audit note

서로 의존하는 산출물을 write하면서 즉석에서 다음 파일을 다시 계산하지 않는다. 먼저 전체 결과를 만들고 내부 불변량을 검사한다.

## 3. 쓰기 방식 선택

### A. 단일 독립 파일
한 파일만 바뀌고 다른 state와 결합되지 않으면 Contents API/update_file을 사용할 수 있다.

조건:
- write 직전 현재 blob SHA를 다시 확인
- 다른 writer가 없다는 가정에 의존하지 않음
- 성공 직후 main 재확인

### B. 2개 이상의 결합 파일 또는 state 동기화
기본 방식:
1. 각 새 내용으로 blob 생성
2. `T0`를 base tree로 새 tree 생성
3. 새 tree를 가리키고 parent=`H0`인 commit 생성
4. ref 변경 직전 current main을 다시 읽음
5. current main == `H0`일 때만 `update_ref(force=false)`
6. 다르면 ref를 움직이지 않고 새 HEAD 기준으로 재적용

즉 **blob/tree/commit은 준비 단계, ref update가 실제 commit point**다.

## 4. main 이동 감지 — optimistic concurrency

ref update 직전:
- `H1 == H0`: fast-forward 시도 가능
- `H1 != H0`: transaction abort/rebase

절대 `force=true`로 남의 변경을 덮어쓰지 않는다.

충돌은 실패가 아니라 “내 snapshot이 낡았다”는 관측이다.

재적용 순서:
1. 최신 main 읽기
2. 기존 mutation이 여전히 필요한지 의미적으로 비교
3. 이미 반영된 부분은 제거
4. 충돌하는 부분은 새 근거로 재계산
5. 새 H/T 기준으로 새 tree/commit 생성

## 5. 호출 과부하 방지

한 turn에서 여러 연구 stage를 연쇄 실행하지 않는다.

권장 경계:
- **한 논리 transaction → 저장 → 검증 → 다음 transaction**
- 대규모 저장은 파일을 임의로 쪼개는 대신 의미적으로 독립적인 batch로 쪼갠다.
- 읽기·분석은 넓게 할 수 있지만 write는 checkpoint 단위로 짧게 한다.

도구 오류가 발생하면 같은 호출을 무한 반복하지 않고 먼저 failure class를 판정한다.

## 6. 교차파일 semantic conflict 방지

같은 사실의 복제본을 최소화한다.

우선순위:
1. authoritative source/state 한 곳
2. 다른 파일은 pointer 또는 derived view
3. 중복 scalar를 저장해야 하면 source-of-truth와 derivation 규칙 명시

반드시 함께 검증:
- stage
- path count
- node/edge count
- active/provenance 분리
- next_gate
- current graph version
- commit SHA / tree SHA 타입
- KO/EN 의미동등성

Git이 green이어도 위가 어긋나면 transaction은 완료가 아니다.

## 7. 완료 조건

“완료”라고 말하려면 모두 만족해야 한다.

1. main HEAD가 방금 만든 commit을 가리킨다.
2. 변경 대상 파일을 current main에서 다시 읽을 수 있다.
3. KO 원본1 / EN 원본2가 의도한 쌍으로 존재한다.
4. schema/JSON parse 및 필요한 구조 불변량 통과.
5. stale pointer/count 없음.
6. 새 commit 이후 예상치 못한 추가 writer가 없음을 확인하거나, 있으면 재검증.
7. 다음 gate가 현재 stage와 일치.

도구가 성공을 반환했다는 사실 하나만으로 완료를 선언하지 않는다.

## 8. 실패 후 복구 알고리즘

### `GIT_CONFLICT`
- 최신 HEAD를 다시 읽는다.
- stale snapshot을 폐기한다.
- 의미 diff를 재계산한다.
- force 없이 새 transaction.

### `TOOL_ORCHESTRATION`
- 어떤 ref/commit이 실제 생성·적용되었는지 먼저 확인한다.
- 부분 성공을 추측하지 않는다.
- 쓰기 batch를 더 작은 논리 transaction으로 줄인다.

### `SEMANTIC_STATE_CONFLICT`
- Git history를 되돌리기 전에 authoritative source를 정한다.
- derived state를 source에서 다시 생성한다.
- count/pointer를 수동 patch하는 대신 불변량 전체를 재검증한다.

### `HARNESS_OR_VALIDATION`
- 실행 실패와 연구 claim 실패를 분리한다.
- validator가 실제 intended invariant를 검사하는지 확인한다.

## 9. 멱등성과 재시도

모든 mutation은 재실행 가능해야 한다.

- 이미 동일 내용이면 NO-OP
- 같은 파일을 중복 생성하지 않음
- stage 번호를 “시도 횟수”로 증가시키지 않음
- 실패한 transaction이 연구진척으로 기록되지 않음
- retry는 current state를 읽고 의미 diff를 다시 계산한 뒤 수행

## 10. 한글/영문 원본 규칙

연구 판단과 검수의 정본은 한글 원본1이다.
영어 원본2는 한글 확정본에서 생성한 병렬 정본이다.

저장 transaction에서는 둘을 가능하면 같은 commit에 넣어 세대가 갈리지 않게 한다.
영문 생성 중 새 아이디어/오류를 발견하면 한글 원본1로 역반영한 뒤 다시 동기화한다.

## 11. 최소 검증 checklist

쓰기 전:
- [ ] current H0/T0 읽음
- [ ] authoritative source 확인
- [ ] mutation set 전체 완성
- [ ] 관련 KO/EN 및 state 영향 확인

commit 직전:
- [ ] current HEAD 재확인
- [ ] non-fast-forward면 abort
- [ ] force=false

commit 후:
- [ ] HEAD == 새 commit
- [ ] 파일 재읽기
- [ ] 구조·count·pointer 검증
- [ ] 다음 gate 확인

## 12. 이 프로토콜이 막지 못하는 것

이 방법은 다음을 자동으로 해결하지 않는다.
- GitHub 서비스 자체 장애
- 권한 만료/인증 실패
- 잘못된 연구 판단
- 서로 다른 두 사람이 같은 의미를 다르게 편집한 실제 내용충돌

따라서 “충돌 없음”은 “연구내용이 참”을 의미하지 않는다.

## 13. 현재 적용

2026-09-22부터 Project Intersection의 결합 GitHub write는 이 규칙을 기본으로 한다.

S09 재개 시:
1. current main을 새로 읽고,
2. S08 완료상태를 검증하고,
3. S09를 작은 의미 batch로 계산한 뒤,
4. 관련 KO/EN/state를 하나의 fast-forward transaction으로 저장하고,
5. 재읽기 검증 후 다음 단계로 넘어간다.

판정: **KEEP — 운영 프로토콜로 채택.**
