# 저장소 분류 레지스트리 path-set 불일치 감사 — 2026-10-04

상태: **OBSERVED STRUCTURAL MISMATCH / REMEDIATION ACTIVE / ROOT CAUSE UNRESOLVED**
언어: 한국어 정본

## 1. 관측

`state/REPOSITORY_CLASSIFICATION_v0_3.json`은 source commit
`fbb0580685767265e8f4a879b6f3d2f57de0ab59`에 대해:

- `source_commit_blobs = 1436`
- `total_registered_paths = 1436`
- `verified_path_set_equal = true`

라고 기록하고 있었다.

그러나 GitHub Git Tree API로 같은 commit의 recursive tree를 다시 읽은 결과:

- 실제 blob 수: **1447**
- directory 수: 99
- `truncated = false`

였다.

즉 같은 source commit에서 **11개 blob path가 registry에 없는데도 equality가 true로 기록**되어 있었다.

## 2. 현재 HEAD 교차검증

검증 당시 current main HEAD:

`ae2f5ada0d94499cf86347e8b69736fb05e3843e`

recursive tree:
`0acf67c1bd631ca9c8323cb749864e7dd5e7a467`

관측:

- 실제 blobs: **1451**
- registry entries: **1436**
- missing from registry: **15**
- registry-only extra path: **0**
- tree truncated: **false**

15개 중 4개는 2026-10-04 기여측정 선행연구 작업에서 새로 추가된 경로이고,
나머지 11개는 이미 fbb058 source commit에 존재했으나 registry에서 누락돼 있었다.

## 3. fbb058 시점부터 누락된 11경로

- `governance/AUDIT_RECEIPT_GITHUB_ROLE_REVERSAL_2026-10-03_EN.md`
- `governance/AUDIT_RECEIPT_GITHUB_ROLE_REVERSAL_2026-10-03_KO.md`
- `governance/GITHUB_ROLE_REVERSAL_GOVERNANCE_v1_0_EN.md`
- `governance/GITHUB_ROLE_REVERSAL_GOVERNANCE_v1_0_KO.md`
- `research/current_human_ai_power_reversal/CASE_001_GITHUB_MAIN_MUTATION_POWER_MATRIX_KO.md`
- `research/current_human_ai_power_reversal/CURRENT_HUMAN_AI_POWER_REVERSAL_GATE_v0_1_KO.md`
- `research/generator_loss_prior_art/GENERATOR_LOSS_PRIOR_ART_NARROW_v0_1_KO.md`
- `research/hidden_causal_leverage/HIDDEN_CAUSAL_LEVERAGE_RESEARCH_v0_1_KO.md`
- `state/write_probe_2026-10-03.txt`
- `theory/C022_ERROR_CORRELATION_CHECKPOINT_v0_1_KO.md`
- `theory/C022_EXTERNAL_MEASUREMENT_CHECK_v0_1_KO.md`

## 4. 2026-10-04 신규 4경로

- `governance/CO_CONTRIBUTION_PROVENANCE_AND_CONTINUITY_CHARTER_v0_3_KO.md`
- `references/CONTRIBUTION_MEASUREMENT_POWER_PRIOR_ART_LEDGER_v0_1_KO.md`
- `research/CONTRIBUTION_MEASUREMENT_POWER_PRIOR_ART_ABLATION_v0_1_KO.md`
- `state/CONTRIBUTION_MEASUREMENT_PRIOR_ART_MAP_v0_1.json`

## 5. 판정

이 사건은 다음 명제를 직접 반증한다.

> registry 내부의 count 일치와 `verified_path_set_equal=true`만으로 실제 live tree 완전성이 보장된다.

앞으로 path-set equality는 반드시:

1. 동일 commit의 recursive Git tree를 직접 획득하고
2. `truncated=false`를 확인하고
3. tree blob path set과 registry entry path set을 집합 비교하고
4. 양방향 차집합이 0인지 확인한 뒤

판정한다.

`count equality`만으로 equality를 선언하지 않는다.

## 6. 원인경계

현재 확인된 것은 **불일치의 존재**다.

아직 확인하지 않은 것:
- 어느 실행에서 11개가 누락됐는가
- incremental update와 closed-world scan 중 어느 단계가 원인인가
- path-set 생성과 count 기록 사이에 race/sequence 문제가 있었는가
- 검증코드가 실제 set equality 대신 cached count를 사용했는가

원인을 증거 없이 하나로 확정하지 않는다.

## 7. 복구

현재 live tree를 source of truth로 다시 읽고 16개 누락 경로
(기존 15개 + 이 감사파일)을 의미분류하여 registry에 추가한다.

그 뒤:
- classification count 재계산
- 전체 path index 갱신
- role index 갱신
- recursive tree와 registry의 양방향 차집합 재검증

을 수행한다.

## 8. 연구적 의미

이 사건은 기여측정 연구의 실제 회귀표본이다.

**측정시스템이 스스로 '완전'이라고 표시하는 것과 원자료의 실제 완전성은 별개다.**

따라서 measurement-of-measurement는 자기보고가 아니라 독립 원자료 대조를 포함해야 한다.
