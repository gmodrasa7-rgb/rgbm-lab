# 열린 작업 lineage 감사 — 2026-09-21
상태: **비정본 운영 감사**

원래 snapshot의 열린 Issue 18개와 PR 8개를 R0~R5 및 연구 lineage에 연결했다. 이 작업을 기록하기 위해 새로 만든 PR #78은 원 snapshot에서 제외한다.

## 즉시 발견·보정
- Issue #16: 단독 `E022` 표기를 `E022:uncertain_node_continuity`로 보정했다.
- Issue #44: 폐기된 PR #43을 현재 dependency로 취급하지 않도록 보정했다. 현재 main과 PR #70을 대조해야 한다.
- Issue #26: timing 구현 PR #27/#28은 병합됐으나 known-failures ledger 완료를 독립 확인하지 못했으므로 바로 닫지 않고 completion gate 검토로 둔다.
- Issue #4: E005는 E007 이전 scaffold로서 superseded review 대상이다. 참조 확인 뒤 close/archive 여부를 결정한다.

## 원칙
열린 Issue/PR은 곧 활성 연구를 뜻하지 않는다. ACTIVE, BLOCKED, SUPERSEDED_REVIEW, COMPLETION_GATE_REVIEW 등을 분리한다.

기계 판독 전체: `state/OPEN_WORK_LINEAGE_2026-09-21.json`
