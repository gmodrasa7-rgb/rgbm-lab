# 58개 브랜치 3축 상태 감사 — 2026-09-21
상태: **비정본 운영 감사**

원래 P0 snapshot의 58개 브랜치를 PR 이력과 main 비교에 따라 분류했다. 이후 생성된 P0 운영 브랜치는 이 snapshot에 포함하지 않는다.

## 집계
- lifecycle: {"MERGED":29,"ARCHIVED":16,"OPEN_REVIEW":8,"SUPERSEDED":4,"ACTIVE":1}
- domain: {"CORE":34,"LEGACY":12,"WRONG_DOMAIN":10,"DOMAIN_SPLIT_REQUIRED":1,"PRIVATE_R5":1}
- sync: {"DIVERGED":46,"BEHIND_ONLY":3,"REBASE_REQUIRED":8,"CURRENT":1}

## 핵심
- #71 공개 bundle은 재생성 전 차단한다.
- #68은 도메인 분리 후에만 잔존 연구와 OCP 내용을 나눈다.
- #76은 현재 main 기준 REAPPLY_BY_SCOPE로 회수한다.
- #72는 현재 R1 ICM 정본과 superseded-content review한다.
- funding/Hyundai/health/OCP 구 운영 분기는 현재 core 작업으로 재개하지 않는다.
- MERGED와 DIVERGED는 동시에 참일 수 있다. 전자는 PR 생애주기, 후자는 현재 branch head와 main의 관계다.

전체 기계 판독 표: `state/BRANCH_OPERATIONAL_STATUS_2026-09-21.json`
