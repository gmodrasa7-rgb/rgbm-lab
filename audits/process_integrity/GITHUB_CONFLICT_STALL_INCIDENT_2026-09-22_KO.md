# GitHub 충돌·정지 사건 원인 분석 — 2026-09-22

상태: **INCIDENT ANALYSIS / 범용 재발방지 규칙 채택**
대상 저장소: `gmodrasa7-rgb/rgbm-lab`
직접 기준점: `c75ba7bc35845e2dc8a808277750c1fdec2d5cfc` — S08 관계그래프 공격검수 완료
관련 선행 수리: `4feb0233eb11d215ee92ab893b53891001b27479` — semantic-review anchor / relation-graph pointer 수리
한글 원본1. 영문 원본2는 병렬 보존한다.

## 1. 사건 경계

S08은 main에 정상 저장되었고, 그 이후 S09로 진행하는 단계에서 작업이 정지했다. 현재 main의 마지막 커밋은 S08 완료 커밋이며 S09 결과 커밋은 존재하지 않는다.

중요한 구분:
- **CONFIRMED**: 저장소에서 직접 확인된 사실.
- **STRONGLY SUPPORTED**: 도구 구조·직전 운용 실패와 GitHub의 동시성 규칙으로 강하게 지지되는 원인.
- **UNRESOLVED**: 당시 커넥터가 반환한 정확한 HTTP/도구 오류 문자열은 저장소에 남아 있지 않아 재구성할 수 없는 부분.

따라서 이 문서는 보지 못한 오류코드를 지어내지 않는다.

## 2. 직접 확인된 증거

### E1 — S08 이후 main이 멈춤
현재 최신 커밋은:
`c75ba7bc35845e2dc8a808277750c1fdec2d5cfc`
메시지: `state: complete Part 1 S08 relation-graph attack audit`

즉 S08 저장은 성공했고, 정지는 그 다음 논리 단계에서 발생했다.

### E2 — 직전에도 snapshot identity 혼동이 실제 발생
`4feb0233...` 커밋은 다음을 수리했다.
- commit SHA를 tree SHA 자리처럼 사용한 상태를 분리
- `path_snapshot_commit_sha`와 `path_snapshot_tree_sha`를 별도 필드로 정정
- 관계그래프 pointer와 981-path snapshot 상태 동기화
- “관련 state update는 가능하면 한 커밋으로 묶는다”는 operational guard 추가

이것은 단순 문구 오류가 아니라 **상태 정체성(state identity)과 트랜잭션 경계가 흐려졌을 때 교차파일 불일치가 생길 수 있음**을 실제로 보여준다.

### E3 — S08은 여러 연동 상태를 동시에 변경
S08은 relation graph, completion state, semantic queue/inventory 계열의 파생 상태를 함께 바꿨다. 이런 파일들은 독립 문서처럼 보여도 논리적으로 하나의 상태 전이를 표현한다.

따라서 파일별 순차 write는 Git 차원에서 성공하더라도 중간 시점에는 서로 다른 세대의 상태가 공존할 수 있다.

## 3. 가장 설명력이 높은 원인 모델

### RC1 — 논리 트랜잭션과 저장 트랜잭션의 경계 불일치
가장 큰 원인이다.

논리적으로는 “S08 한 단계 완료”가 하나의 상태 전이인데, 실행을 여러 `update_file`/contents write로 쪼개면 각 write가 main HEAD를 움직인다. 다음 write가 이전 read에서 얻은 blob SHA나 HEAD를 전제로 하면 그 순간 snapshot이 stale이 된다.

GitHub Contents API는 기존 파일 갱신 시 현재 blob SHA를 요구하며, 충돌 시 409를 반환할 수 있다. GitHub도 contents 변경 작업의 동시 실행이 충돌할 수 있음을 명시한다.

핵심은 **파일 수가 많아서가 아니라, 하나의 논리 상태를 여러 독립 CAS(compare-and-swap) write로 구현한 것**이다.

### RC2 — 긴 단일 응답에서의 커넥터 호출 누적
이 저장소 작업에서는 이미 “한 응답에 GitHub 커넥터 호출을 과도하게 누적한 뒤 정지”하는 운용 실패가 관찰되었고, 이후 `create_tree → create_commit → update_ref` 방식의 묶음 커밋으로 정상화된 전례가 있다.

따라서 이번 정지는 Git 충돌만이 아니라 **호출 오케스트레이션 과부하와 partial completion 위험**이 결합되었을 가능성이 높다.

### RC3 — 파생 상태의 다중 저장
같은 사실을 completion state, relation graph, queue, inventory, audit 문서에 각각 숫자·pointer로 복제하면 일부만 갱신되었을 때 의미충돌이 발생한다.

예:
- edge count는 새 세대인데 next_gate는 이전 세대
- commit SHA와 tree SHA 혼동
- active graph pointer는 v0.2인데 다른 state는 v0.1
- KO는 새 상태인데 EN은 이전 상태

이 문제는 Git merge conflict가 없어도 발생하는 **semantic conflict**다.

### RC4 — write 성공 직후 재읽기 없는 연속 진행
커밋 성공 메시지를 곧바로 다음 단계의 base로 간주하면, 실제 main HEAD·blob SHA·파생 count가 기대와 같은지 확인하지 않은 채 다음 변이를 시작하게 된다.

## 4. 경쟁가설 및 반례

가장 강한 경쟁가설은 “Git 상태는 정상이고 단순히 커넥터 서비스 제한/시간초과만 발생했다”이다.

이 가설은 배제되지 않았다. 당시 정확한 오류 payload가 보존되지 않았기 때문이다.

그러나 이 경우에도 해결책은 동일 방향이다.
- 호출 수를 줄이고
- 한 논리 변경을 한 atomic commit으로 묶고
- 각 transaction 뒤 checkpoint를 만들고
- 다음 단계는 current main을 다시 읽은 뒤 시작한다.

즉 원인이 Git CAS 충돌이든 호출 한계든, 공통 취약점은 **긴 작업을 검증 가능한 원자적 상태 전이로 끊지 않은 것**이다.

## 5. 범용 실패 분류

이후 “충돌/정지”는 먼저 다음 네 층으로 분리한다.

1. `GIT_CONFLICT` — stale HEAD/blob SHA, non-fast-forward, 병렬 contents mutation.
2. `TOOL_ORCHESTRATION` — 호출량, timeout, partial tool completion.
3. `SEMANTIC_STATE_CONFLICT` — Git은 성공했지만 연동 파일의 세대/count/pointer가 불일치.
4. `HARNESS_OR_VALIDATION` — 실제 저장상태는 정상이나 검증기·스키마·테스트가 실패.

한 층의 실패를 다른 층의 연구 반증으로 승격하지 않는다.

## 6. 현재 사건 판정

- S08 연구내용: **저장 완료 / 현재 main에 존재**
- S09: **미실행 상태로 취급**
- 정확한 당시 오류코드: **UNRESOLVED**
- 재발 메커니즘: **MODIFY 후 재사용 가능한 범용 운영규칙으로 승격**
- 연구 claim 자체의 반증 여부: **해당 없음 — 실행/상태관리 사건**

재사용 프로토콜:
`docs/methods/GITHUB_CONFLICT_SAFE_TRANSACTION_PROTOCOL_v0_1_KO.md`

## 7. 외부 근거

GitHub 공식 문서:
- Repository contents API: 기존 파일 갱신에 현재 `sha`가 필요하며 409 Conflict가 가능함. 동시 contents 변경이 충돌할 수 있음을 명시.
- Git trees API: base tree에서 여러 파일 변경을 하나의 tree로 만든 뒤 commit과 ref update로 연결 가능.
- Git refs API: `force=false`는 fast-forward가 아닐 경우 기존 작업을 덮어쓰지 않도록 차단.

결론: 이 사건의 핵심 학습은 “충돌을 재시도하는 법”이 아니라 **논리 상태 전이를 atomic하고 검증 가능하게 설계하는 법**이다.
