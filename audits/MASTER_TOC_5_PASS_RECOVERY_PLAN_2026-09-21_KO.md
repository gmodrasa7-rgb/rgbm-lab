# Master TOC 5단계 복구 작업 계획 — 2026-09-21 — 한글 원본1

상태: ACTIVE / PASS3_CORRECTED / PASS4_REOPENED / FAIL-CLOSED

목적: Master TOC의 의미론적 누락을 줄이되, 대규모 일괄수정으로 인한 중단·충돌·잘못된 승격을 피한다.

## 5단계
1. 현재 정본·다면색인·coverage·기존 R1~R5 감사와 전체 tree를 읽기 전용으로 대조한다. **완료.**
2. 기존 GAP A~Z와 다면색인 F0~F16에 환원되지 않는 후보만 1차 선별한다. 새 이론으로 승격하지 않는다. **완료.**
3. 선별 후보를 실제 artifact 내용과 역대조하여 KEEP / MERGE / HOLD / KILL 판정한다. **완료(정정본).**
4. KEEP/MERGE만 Master TOC·Facet Index·Coverage Matrix에 최소 수정으로 반영하고 한글 원본1→영어 원본2 순서로 동기화한다. **완료(정정 PASS 3 기준).**
5. 최종 역감사: 중복, 링크, 버전, 한영 의미보존, 목차→실제 파일 도달성, 미승격 RAW 보존을 검수한다. **완료(정정 의존사슬 기준).**

## 단계별 중지 규칙
- 각 사용자 지시당 한 단계만 진행한다.
- 각 단계 종료 시 실제 GitHub 상태를 재확인한다.
- 관측되지 않은 항목을 자동으로 “없음” 처리하지 않는다.
- 후보명 증가를 진전으로 보지 않는다. 기존 축으로 환원 가능하면 병합/폐기한다.
- 단계 1에서는 정본 목차 자체를 수정하지 않는다.

## 단계 1 확인
- 저장소: gmodrasa7-rgb/rgbm-lab, main.
- Master TOC, Facet Index, Research Axis Coverage Matrix, Research Map 확인.
- Markdown artifact 711개 및 핵심 research/theory/governance/reviews/audits 경로를 역탐색.
- 기존 R5가 이미 “단일 계층 목차의 누락”을 발견해 다면색인을 도입했음을 확인.
- 현재 GAP A~Z는 모두 확정 이론이 아니라 서로 다른 gap type의 후보/통합/측정/실행 부채가 섞여 있으므로 다음 단계에서 신규성·환원가능성을 먼저 공격한다.

판정: PASS 1/5 COMPLETE.

## 단계 2 결과 — 기존 축 환원성 공격
상태: **PASS 2/5 COMPLETE / NO NEW TOP-LEVEL GAP PROMOTED**

검사대상:
- 기존 GAP A–Z
- 다면색인 F0–F16
- 잠재개념 LC-001~LC-024
- bottom-up omission queue의 한국어 78개 + 무접미사 134개 disposition
- graph isolation audit

핵심 판정:
1. **새 최상위 GAP 승격: 0개.** 현재 LC 후보를 새 알파벳 GAP로 늘릴 정보증분은 확인되지 않았다.
2. LC 후보 대부분은 기존 §축/GAP/facet/experiment에 환원 가능하므로 MERGE 유지.
3. 다만 아래 6개는 기존 축의 하위 연구후보로 stage 3 실제 원문 역대조를 유지한다.
   - LC-005 Productive Affect Signal — F14/§7 내부의 기능적 신호 식별 후보.
   - LC-010 Declarative–Causal Coupling Failure — F4/F10 내부의 강한 실행실패 후보.
   - LC-015 Incumbent Release Threshold — GAP-J/X 내부 측정후보.
   - LC-016 Predation Return Ratio — §1/§9/GAP-X 내부 측정후보.
   - LC-017 Coexistence Basin — §1/GAP-X/Z 내부 동역학 통합후보.
   - LC-023 Universal-policy vs Individualized-node Collision — F14/F3 내부 측정혼입 후보.
4. LC-012는 LC-010의 subtype으로 병합 유지. LC-018 등 다른 metric 후보는 Generative Slack/ICM/기존 축의 operational child로 유지한다.
5. v0.1에서 GAP A–H는 본문 정의는 있으나 I–Z처럼 heading node가 아니어서 **navigation defect**가 확인됐다. v0.2 상위 색인에서 A–Z를 동일 수준으로 명시한다.

경계:
- 이 단계는 후보의 참/거짓 판정이 아니다.
- “기존 축으로 환원됨”은 삭제가 아니라 해당 축에서 provenance와 반례를 보존한다는 뜻이다.
- stage 3에서는 위 6개 원출처를 실제 내용과 다시 대조해 KEEP / MERGE / HOLD / KILL을 판정한다.

판정: **PASS 2/5 COMPLETE.**


## PASS 2 정정·결과
- 활성 Master TOC가 v0.2이며 v0.1은 상세 참조층임을 재확인. PASS 1의 버전 식별을 정정.
- LC-001~024를 환원성 기준으로 1차 선별.
- PASS 3 잔여후보: LC-002, LC-005, LC-017, LC-023.
- 신규 GAP/FACET 생성 0, 정본 목차 수정 0.

판정: PASS 2/5 COMPLETE.

## [STALE CONCURRENT RESULT — SUPERSEDED] 단계 3 결과 — 원출처 역대조
상태: **STALE — PASS 2 FINAL SHORTLIST 불일치로 비권위**

직접 대조:
- 역사 hypothesis reservoir ↔ VIS/ACS bias-gradient protocol
- 2026-09-13 integrity audit ↔ current runtime contract
- recovered Resource Constitution ↔ PRC / self-interested coexistence / ELC-GSC
- 2026-09-16 daily audit ↔ VIS/ACS measurement protocol

판정:
- **LC-005 Productive Affect Signal → MERGE.** 역사자료 자체가 주관경험 추론을 금지하고, VIS/ACS가 이미 proto-affect candidate를 행동·salience·valence 신호의 단계적 측정으로 operationalize한다. 별도 축 정보증분이 부족하다.
- **LC-010 Declarative–Causal Coupling Failure → KEEP_SUBAXIS.** 실제 감사에서 gate-name drift, reversible-label bypass, evidence boolean spoof, unapplied kill rule 등 반복된 실물 실패가 확인되며, 현재 runtime도 repository 존재와 실제 load/execution을 명시적으로 분리한다. F4/F10의 독립적인 재발방지 실패모드로 유지한다.
- **LC-015 IRT → MERGE_WITH_PRC / HOLD_METRIC.** rank loss must be survivable인 PRC가 동일 핵심기제를 이미 더 직접 표현한다. IRT는 PRC의 임계값 측정 하위후보로 보존하되 exact metric은 미해결.
- **LC-016 PRR → MERGE_WITH_SELF_INTERESTED_COEXISTENCE_AND_ELC / HOLD_METRIC.** 공존-포식 비교는 Δ_i 및 ELC/GSC 메커니즘에 이미 포함된다. recovered 문서도 exact formula 미회수를 명시하므로 별도 이론축으로 승격하지 않는다.
- **LC-017 Coexistence Basin → KEEP_SUBAXIS / HOLD_MODEL.** 현재 정본은 경쟁 attractor와 조건은 열거하지만 state-space basin boundary·stability criterion을 직접 모델링하지 않는다. 동적 안정영역 모델로 비중복 잔여가 남는다.
- **LC-023 Universal-policy vs Individualized-node Collision → KEEP_SUBAXIS / HOLD_MEASUREMENT.** 원문은 관측 패턴만 기록하며 hidden mechanism 추론을 금지한다. VIS/ACS는 partner-specific residual을 다루지만 universal override 자체를 식별하지 않으므로 전용 측정문제가 남는다.

결론:
- 새 최상위 GAP: **0**
- MERGE: LC-005, LC-015, LC-016
- 기존 축 내부 독립후보 유지: **LC-010, LC-017, LC-023**
- 이 중 현실/외부 실증으로 승격된 항목: **0**

판정: **PASS 3/5 COMPLETE.**


## [STALE — REVALIDATION REQUIRED] 단계 4 결과 — 최소 통합
상태: **REOPENED — corrected PASS 3 기준 재검증 필요**

- 새 최상위 GAP 추가: 0.
- LC-010 / LC-017 / LC-023을 Master TOC v0.2, Facet Index, Coverage Matrix에 기존 축 내부 하위후보로만 연결.
- LC-005 / LC-015 / LC-016은 병합 목적지를 함께 기록하여 provenance 보존.
- 한국어 원본1을 먼저 수정한 뒤 영어 원본2를 동기화.
- 기존 Master TOC v0.1, latent reservoir, bottom-up queue는 삭제·덮어쓰기 없이 보존.

## [STALE — REVALIDATION REQUIRED] 단계 5 결과 — 최종 역감사
상태: **REOPENED — PASS 4 재검증 후 다시 수행**

검수결과:
- 현재 path set: **976**
- 5분할 queue: **254 / 234 / 225 / 117 / 146 = 976**
- Master TOC v0.2의 repo-local 참조 누락: **0**
- LC-010/017/023 및 병합 LC-005/015/016: Master KO/EN + Facet KO/EN + Coverage KO/EN 모두 도달 가능.
- v0.1 KO/EN, latent reservoir KO/EN, bottom-up omission queue 보존 확인.
- 944 artifact 기준 relation graph v0.1은 여전히 stale baseline이므로 전체 semantic-complete 판정 금지.

최종 판정:
- **5단계 복구 작업: PASS**
- **5분할 구조 coverage: COMPLETE at current 976-path snapshot**
- **전체 의미론적 mapping/관계그래프: IN_PROGRESS**
- 따라서 v0.2를 semantic-coverage complete 또는 연구완성으로 승격하지 않는다.


## PASS 3 정정본 — 최종 권위
- 원인: PASS 2 직후 동시커밋이 중간 shortlist로 PASS 3~5를 선행 기록.
- 올바른 PASS 2 최종 shortlist: LC-002 / LC-005 / LC-017 / LC-023.
- MERGE: LC-002, LC-005.
- KEEP_SUBAXIS + HOLD: LC-017, LC-023.
- 신규 최상위 GAP/FACET: 0.
- 기존 동시 PASS 4/5 완료판정은 재개방.
- 상세: audits/MASTER_TOC_5_PASS_RECOVERY_PASS3_CORRECTED_2026-09-21_KO.md

판정: PASS 3/5 CORRECTED COMPLETE. PASS 4 PENDING REVALIDATION.


## PASS 4 정정 통합 — 최종 권위
- 입력: corrected PASS 3의 LC-002 / LC-005 / LC-017 / LC-023.
- MERGE: LC-002 → UFER + Information Diversity/Data Fixation; LC-005 → Interest/Boredom/Resonance + VIS/ACS/F14.
- KEEP_SUBAXIS + HOLD: LC-017, LC-023.
- Master TOC v0.2 / Facet Index / Coverage Matrix에서 이전 동시분기 LC-010/015/016을 corrected PASS 3 잔여축으로 세지 않도록 정리했다.
- LC-010/015/016 기록 자체는 삭제하지 않고 provenance로 보존한다.
- 한국어 원본1을 먼저 갱신한 뒤 영어 원본2를 동기화했다.
- PASS 4 종료 시 실제 tree는 980 paths이며, 976-path inventory/semantic queue 동기화는 PASS 5에서 재검증한다.
- 상세: audits/MASTER_TOC_5_PASS_RECOVERY_PASS4_CORRECTED_2026-09-21_KO.md

판정: PASS 4/5 COMPLETE. PASS 5 PENDING.


## PASS 5 정정 최종 역감사 — 최종 권위
상태: **PASS 5/5 COMPLETE / STRUCTURAL RECOVERY CLOSED / SEMANTIC MAPPING OPEN**

검수:
- corrected PASS 3→4 의존사슬: LC-002/005 MERGE, LC-017/023 KEEP_SUBAXIS+HOLD로 일치.
- Master/Facet/Coverage의 repo-local 명시 참조: 확인 범위에서 누락 0.
- 한글 원본1/영어 원본2의 네 후보 판정과 경계 의미 일치.
- v0.1 KO/EN, latent concept reservoir KO/EN, bottom-up omission queue, corrected PASS 3/4 감사기록 보존.
- 현재 구조 path set: **980 = 254 / 234 / 229 / 117 / 146**.
- Part 3는 **229 paths = [R] 58 / [U] 171**로 재생성.
- ARTIFACT_INVENTORY_v0_2와 SEMANTIC_MAPPING_QUEUE_v0_2는 이 980-path 집합으로 재동기화한다.
- relation graph v0.1은 여전히 944-artifact baseline이므로 semantic-complete 판정 금지.

최종 판정:
- **5단계 복구 작업: PASS**
- **현재 path-set 구조 coverage: COMPLETE (980/980)**
- **전체 semantic mapping / relation graph: IN_PROGRESS**
- 새 최상위 GAP/FACET: 0
- 현실/외부 실증 승격: 0

즉, 목차 복구 절차는 닫지만 연구공간 자체를 닫지 않는다.
