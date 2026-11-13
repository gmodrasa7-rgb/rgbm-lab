# P0 운영 상태 감사 — 2026-09-21
상태: **비정본 파생 운영 감사 / 정본 주장 변경 권한 없음**

## 목적
현재 저장소의 공개 무결성, 실험 식별자, 오래된 분기 작업을 먼저 정리한다. 기존 registry가 정본 상태 권한을 유지하며 이 문서는 운영 우선순위만 기록한다.

## 확인된 즉시 조치
- PR #71: **PUBLICATION_BLOCKED**. 현재 main의 E041은 practical-exit incremental information인데 공개 bundle은 `e041_history_compression`을 포함한다. PR을 draft 상태로 유지하고 현재 main 기준 재생성 전 공개하지 않는다.
- PR #68: **DIRECT_MERGE_BLOCKED / DOMAIN_SPLIT_REQUIRED**. OCP-specific 유기육체 내용과 substrate-neutral evaluator/history 식별가능성 반례가 혼합되어 있다. 먼저 도메인을 분리하고 새 E-series ID는 독립 실험 필요성이 남을 때만 부여한다.
- PR #76: **REAPPLY_BY_SCOPE**. 유효한 KO/EN migration 작업은 보존하되 오래된 commit을 일괄 cherry-pick하지 않는다. 현재 main 기준으로 의미를 재적용하고 workflow 정책은 별도 검토한다.

## 브랜치 분류 규칙
브랜치 상태를 하나의 enum으로 압축하지 않는다.

- lifecycle: ACTIVE / OPEN_REVIEW / MERGED / SUPERSEDED / ARCHIVED / ABANDONED
- domain: CORE / WRONG_DOMAIN / CROSS_DOMAIN_POINTER / PRIVATE_R5 / LEGACY / DOMAIN_SPLIT_REQUIRED
- sync: CURRENT / DIVERGED / REBASE_REQUIRED / BEHIND_ONLY

예: 과거 main에 병합된 funding 분기는 `MERGED + WRONG_DOMAIN + DIVERGED`가 동시에 가능하다.

## 2026-09-21 snapshot
- 브랜치 58개
- 열린 Issue 18개
- 열린 PR 8개

이 수치는 운영 관측값이며 정본 불변조건이 아니다.

## P0 순서
1. #71 공개 차단 및 재생성 gate
2. #68 도메인 분리
3. substrate-neutral evaluator/history 반례의 core 잔존성 검토
4. 독립 실험 필요성이 확인된 경우에만 새 E-series ID 등록
5. #76 bilingual migration을 현재 main에 scope별 재적용
6. 58개 branch 3축 분류
7. Issue 18개 / PR 8개를 R0~R5 및 claim→experiment→review/audit→decision lineage에 연결
8. #72/#69/#70/#67/#42 고유 콘텐츠 검수

## 권한 경계
이 문서와 `state/ACTIVE_RESEARCH_QUEUE_v0_1.json`은 파생 운영 색인이다. `REPOSITORY_NAVIGATION`, `EXPERIMENT_REGISTRY`, `THEORY_VERSION_REGISTRY`를 덮어쓰지 않는다.
