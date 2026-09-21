# GitHub 배치 저장 프로토콜 v0.1
### 2026-09-21

상태: **ACTIVE WRITE-OPTIMIZATION CONTROL**
언어: **한국어 원본1**

## 목적

ChatGPT↔GitHub 커넥터에서 파일별 `fetch_file → update_file` 반복은 한 응답의 커넥터 호출 상한에 걸릴 수 있다.

따라서 여러 파일을 같은 논리단위로 갱신할 때는 GitHub Git Data API의:

`current HEAD → base tree → create_tree → create_commit → update_ref`

경로를 우선한다.

## 기본 규칙

### 소규모 변경
- 1~2개 파일: 기존 `create_file/update_file` 허용.
- 같은 파일 연속 수정: 기존 blob SHA 기반 `update_file`.

### 다중 파일 변경
대략 3개 이상이거나 index/state/KO/EN을 동시에 맞춰야 하면 배치 커밋을 우선한다.

1. `refs/heads/main`의 현재 commit SHA 확인.
2. 그 commit의 tree SHA 확인.
3. `create_tree(base_tree_sha=...)`에 변경 파일들을 한 번에 전달.
   - 새/수정 텍스트 파일은 tree element의 `content` 사용.
   - 따라서 파일마다 `create_blob`을 별도 호출할 필요가 없다.
4. `create_commit(tree_sha, parent_sha=current HEAD)`.
5. `update_ref(branch_name="main", sha=new commit, force=false)`.
6. 최신 HEAD와 필요한 파일을 최소 검수.

## 호출량

파일별 Contents API:
- N개 파일이면 읽기/쓰기 호출이 대략 O(N).

배치 Tree 방식:
- 이미 내용이 준비된 경우 핵심 쓰기 호출은 거의 고정:
  - create_tree 1
  - create_commit 1
  - update_ref 1

즉 여러 파일 정본 갱신에서 커넥터 호출 상한을 크게 줄인다.

## 동시성 안전

배치 시작 시 읽은 HEAD를 parent로 고정한다.

배치 중 main HEAD가 다른 커밋으로 움직이면:
- force update 금지.
- 최신 HEAD/tree를 다시 읽고 변경을 재적용.
- fast-forward일 때만 update_ref.

따라서 `force=false`가 기본이다.

## 원자성

여러 관련 파일을 하나의 tree/commit에 넣으면:
- KO/EN 쌍
- theory/index
- state registry
- navigation pointer

등이 한 커밋에서 함께 바뀌므로 중간 불일치 상태를 줄인다.

## 실패 처리

- create_tree 실패: ref는 변하지 않음.
- create_commit 실패: ref는 변하지 않음.
- update_ref 실패: 새 commit이 고아로 남을 수 있으나 main은 손상되지 않음.
- ref 경합: 최신 HEAD 기준으로 다시 생성.

## 금지

- 오래된 parent SHA로 force push.
- 동일 path를 Contents API와 batch tree에서 동시에 수정.
- 검수 없이 대형 tree를 main에 반영.
- 호출 상한을 피하려고 검증 자체를 생략.

## 판정

현재 GitHub 저장 전용 모드에서 다중 파일 정본 갱신의 기본 쓰기 경로는 **batch tree commit**으로 한다.
