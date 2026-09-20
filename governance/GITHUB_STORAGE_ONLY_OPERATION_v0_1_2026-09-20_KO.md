# GitHub 저장 전용 운영 모드 v0.1
### 2026-09-20

상태: **현재 운영 규칙 / 임시 모드**
원본 역할: **한국어 원본1**

## 1. 관찰

2026-09-20 최신 `main` 기준 자동 GitHub Actions 실행은 연구 코드의 개별 테스트 실패 이전 단계에서 중단되었다.

확인된 사례:
- `research-ci` run `35503949865`, HEAD `c85957be4d870ecbef1170726749f4c1d94b8b7a`: `failure`
- `domain-boundary-ci` run `35503949812`, 동일 HEAD: `failure`
- 두 job 모두 약 수 초 내 종료되었고 실행 step 정보가 생성되지 않았다.
- job log 조회도 실행 로그 부재 상태와 일치했다.

따라서 현재 증거는 **연구 코드 자체의 실패를 지시하지 않는다.**
runner/Actions 실행이 실제 연구 연산 단계까지 도달하지 못한 상태와 합치하지만, 계정·과금·플랫폼 정책 등 정확한 외부 원인은 현재 저장소 증거만으로 확정하지 않는다.

판정: **UNRESOLVED_INFRA_CAUSE / COMPUTE_UNAVAILABLE**

## 2. 현재 역할 분리

GitHub의 현재 역할:
- 정본 저장
- 버전관리와 commit provenance
- KO 원본1 / EN 원본2 보존
- 실험 사전등록
- 입력·출력·negative result 저장
- 감사·검수 기록
- 독립 재현에 필요한 코드와 절차 보존

GitHub가 현재 맡지 않는 역할:
- 자동 연산
- CI 결과를 이용한 현재 정본 승인
- Actions 성공 여부를 연구 타당성의 대리변수로 사용
- 자동 실험 실행을 완료 증거로 사용

## 3. 연산과 검증

연산은 GitHub 외부의 실제 실행 가능한 환경에서 수행한다.
어떤 환경에서 실행했든 저장소에는 최소 다음을 남긴다.

1. 사전등록 또는 실행 목적
2. 사용 코드/입력의 commit 또는 파일 버전
3. 실행 환경과 핵심 조건
4. 원시 출력 또는 결과 요약
5. 한국어 해석과 반례 검토
6. 영어 원본2 동기화
7. 재현 여부와 미해결 차이

연산되지 않은 코드는 **실험 결과가 아니다.**
문서 검토만 된 가설은 **실증 검증으로 승격하지 않는다.**

## 4. 검증 상태

현재부터 상태를 구분한다.

- `STORED`: 저장과 provenance만 확인
- `TEXT_REVIEWED`: 논리·문서 검수 완료, 실행 검증 아님
- `EXECUTED_EXTERNAL`: GitHub 외부 환경에서 실제 실행됨
- `REPRODUCED_INDEPENDENTLY`: 독립 환경/노드에서 재현됨
- `UNRESOLVED`: 원인 또는 결과 판정 미완료

GitHub Actions의 현재 실패는 연구 claim을 자동 KILL하지 않는다.
반대로 Actions를 실행하지 못했다는 이유로 연구 claim을 KEEP하지도 않는다.

## 5. workflow 처리

`.github/workflows/domain-boundary-ci.yml`과
`.github/workflows/research-ci.yml`은 삭제하지 않는다.

현재는:
- 자동 push/PR trigger 제거
- `workflow_dispatch` 전용
- 향후 runner/compute가 독립적으로 복구 확인될 때 재활성화 가능한 **휴면 검증 명세**로 보존

자동 재활성화 금지.
복구 후 먼저 작은 smoke test를 실행하고, 실제 step/log 생성과 결과 검증을 확인한 뒤 확대한다.

## 6. 정본 판정 규칙

과거 CI SUCCESS는 그 당시 특정 commit에 대한 provenance로만 보존한다.
현재 HEAD의 검증 상태를 과거 SUCCESS에서 상속하지 않는다.

현재 정본 판정은:
`저장 상태 + 실제 실행 증거 + 한국어 의미 검수 + 반례/재현 상태`
를 분리 기록한다.

## 7. 재활성화 조건

GitHub 연산을 다시 사용하려면 최소:
1. runner가 실제 step을 시작함
2. 로그가 생성·조회됨
3. 최소 smoke test PASS
4. 동일 commit 재실행 결과 일치
5. CI 성공이 연구 주장 자체의 진실 판정이 아니라 회귀검사임을 유지

그 전까지 GitHub는 **연산기 아닌 저장소**다.
