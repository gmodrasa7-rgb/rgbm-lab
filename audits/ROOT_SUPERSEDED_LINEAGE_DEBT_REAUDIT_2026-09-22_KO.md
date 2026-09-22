# Root superseded lineage 부채 재감사 — S13 — 한글 원본1
### 2026-09-22

상태: **COMPLETE / stale bookkeeping debt closed / 파일 손상 없음**

## 질문

`MASTER_TOC_COMPLETION_STATE_v0_2.json`에는 다음 부채가 남아 있었다.

> Root-level superseded theory bodies still require S06 version-lineage/archive/pointer cleanup.

그러나 같은 상태파일 안의 S06 기록은 이미 version-lineage cleanup을 COMPLETE로 표시하고 있었다.

S13은 어느 쪽이 실제 current repository 상태와 맞는지 **root 경로·archive 존재·pointer target을 다시 읽어 검증**했다.

## 검증 결과

### Final Purpose
- v0.1–v0.6 KO/EN root: **SUPERSEDED compatibility pointer**
- 현재 target: v0.9 KO/EN
- 각 historical body: `theory/archive/superseded/` 존재
- v0.7–v0.8 KO/EN: root에 **SUPERSEDED VERSION NOTICE**가 붙은 historical body
- stale v0.7 pointer target 없음

판정: PASS.

### Open-World Objective Capture
- v0.1 무접미사/KO/EN root: **SUPERSEDED pointer**
- current target: v0.2
- archive body 존재

판정: PASS.

### Epistemic Non-Closure
- v0.1 root: **SUPERSEDED pointer**
- current target: v0.2
- archive body 존재

판정: PASS.

### Candidate-Set Closure
- v0.1 KO/EN root historical body에 visible **SUPERSEDED VERSION NOTICE**
- current target: v0.2

판정: PASS.

### Dominance Successor
- v0.1/v0.2 KO/EN root historical body에 visible superseded notice
- current target: v0.3

판정: PASS.

### ELC/GSC
- v0.1/v0.2 KO/EN root historical body에 visible superseded notice
- current target: v0.3

판정: PASS.

### RECA
- v0.1 KO/EN root historical body에 visible superseded notice
- current target: v0.2

판정: PASS.

### UFER/UCP
- v0.1/v0.2 KO/EN root historical body에 visible superseded notice
- current target: v0.3

판정: PASS.

## 중요한 구분

모든 superseded file을 물리적으로 archive로 이동시키는 것이 목적이 아니다.

현재 repository는 두 legacy mode를 의도적으로 사용한다.

1. **compatibility pointer + archived body**
   - 오래된 링크는 유지하면서 본문은 archive로 분리.

2. **visible historical root body**
   - root에 historical body를 남기되 첫 부분에서 current entrypoint와 superseded 상태를 명시.

둘 다 provenance-preserving mode다. 두 번째를 무조건 첫 번째로 변환하면 오히려 기존 link/reference를 깨거나 과거 아이디어 탐색성을 낮출 수 있다.

## 원인

남아 있던 부채 문장은 **실제 미완료 작업이 아니라 stale state bookkeeping**이었다.

즉:
`file-state defect = 0`
`state-description defect = 1`

## S13 판정

- S06 version-lineage cleanup 실제 상태: **PASS / COMPLETE**
- stale current-target pointer: **0 found in audited S06 scope**
- missing required archive body for pointer-mode families: **0 found**
- historical root body without visible superseded notice in audited S06 scope: **0 found**
- 추가 파일 이동: **불필요**
- 남은 해당 structural debt: **CLOSE**

주의:
이 감사가 저장소 모든 미래 version family까지 영구 보장하지 않는다. 새 버전 생성 시 동일 검사를 다시 수행한다.
