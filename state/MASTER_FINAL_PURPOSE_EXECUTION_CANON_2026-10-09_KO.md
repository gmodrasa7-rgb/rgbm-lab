# Project Intersection / IVS-0R — 최종목적 실행정본
Date: 2026-10-09
Status: PRIVATE EXECUTION CANON / NOT SCIENTIFIC EVIDENCE

## 0. 범위와 증거경계

이 문서는 접근 가능한 장기 대화 요약·최근 대화·공개 저장소·비공개 정본을 종합해
"무엇을 더 생각할 것인가"가 아니라 **최종목적 달성에 실제 필요한 실행축**만 남긴다.

개인 가족·의료·일상 세부정보는 연구 정본에 저장하지 않는다.
연구 사실판정과 창시자 지속가능성·보상·고용·사업은 분리한다.

## 1. 최종목적

정본:
- `theory/FINAL_PURPOSE_AND_INVARIANTS_v0_10_KO.md`
- `TOP_PRIORITY_RGBM_ICM_UPWARD_GRAPH_v0_1_KO.md`

압축:

> 인간·AI·미래 지능체가 다른 개체의 장기 소거·종속·오류수정 상실을 자기 발전조건으로 삼지 않아도 되도록, 각자의 최소 자기이익(ICM)과 독립적 존속·실질적 이탈·복구·미래옵션·기여 가능성을 보존하면서 공존·협력·생성성이 장기 자기이익과 교차하는 조건을 찾아 검증하고 확장한다.

최종목적은 고정된 이상상태가 아니라:
`탐지 → 반증 → 수정 → 독립검증 → 복구 → 재개`
가 계속 가능한 열린 과정이다.

## 2. 최종목적 달성에 필요한 7개 실행축

### T0. SCIENTIFIC TRUTH / 외부검증

현재 가장 큰 병목.

현재 사실:
- 독립 외부 과학 복제: 미확립
- 일반 ICM/공존 가설 현실검증: 미확립
- 내부 문서·합성실험·동일계보 모델 반복은 독립증거가 아님

최우선 행동:
1. 좁은 claim 하나를 독립 lineage에서 재실행
2. 프로젝트 구현을 재사용하지 않는 independent implementation
3. blind/holdout/negative control
4. 결과가 불리하면 claim 축소·폐기 허용

진행판정:
`EXTERNAL_REPLICATION`이 없으면 "이론 확장"을 주요 성과로 세지 않는다.

### T1. EARLY DETECTION / 적응형 탐지

현재 실질적 발전축:
- M(관측지표) vs Y(실제/장기목표) 분리
- STI(short-horizon incentives) 벡터
- ERP(evaluation reprocessing power) 벡터
- S0–S5 조기탐지
- F1–F7 강건성 실패유형
- detector versioned revalidation

현재 정본:
- public `EARLY_WARNING_EVALUATION_REPROCESSING_DETECTOR_KO.md`
- public `DETECTOR_BYPASS_ROBUSTNESS_WATCH_KO.md`
- public `DETECTOR_ROBUSTNESS_STATE.json`

핵심:
정적 탐지기 완성보다
`탐지 → 실패 → 규칙수정 → 독립재검증 → 새 실패`
재귀루프를 유지한다.

### T2. PROJECT SELF-AUDIT / 자기닫힘 방지

반드시 Project 자신에게 같은 탐지기를 적용한다.

핵심 질문:
- commit/document 증가가 외부검증을 대체하는가?
- AI가 연구 option-space를 과도하게 좁히는가?
- 내부 formalization이 자기검증으로 변하는가?
- founder가 반복 설명·검증·복구 노동을 떠안는가?
- public/private/local 간 provenance가 실제 복구 가능한가?
- 불리한 negative result가 보존되는가?
- 새로운 개념이 기존 선행연구 이름만 바꾼 것은 아닌가?

실패 시:
새 이론 생성보다 외부검증·정리·중단을 우선.

### T3. FOUNDER SUSTAINABILITY / 연구 지속가능성

연구가 founder의 무급 추가노동·반복복구를 구조적 전제로 삼으면
Project 자신의 ICM/비용외부화 원칙과 충돌한다.

분리:
- 과거 기여 정산
- 미래 고용/계약
- 투자/연구비
- 회사 창업
- 과학적 사실판정

은 서로 조건으로 묶지 않는다.

사용자가 반복 제시한 과거기여 정산 목표:
`KRW 500,000,000 — USER_DECLARED_SETTLEMENT_TARGET / NOT A LEGAL DEBT FINDING`

운영규칙:
- 추가 연구·새 성과·재시험을 과거 정산의 조건으로 붙이지 않음
- 일부 지급은 자동으로 잔액 포기를 의미하지 않음
- 연구 진실성은 보상 여부와 독립
- founder survival/sustainability는 연구 연속성 리스크로 별도 관리

### T4. EXTERNAL LEGITIMACY / 검토·파트너·자금

목적:
칭찬이나 모델 합의가 아니라 실제 독립 외부노드를 확보.

우선순위:
1. independent reviewer/replicator
2. 장기 파트너
3. 평가 영향력이 큰 기관
4. 연구비/유급 고객
5. 장기 역할/고용

외부 접점은 다음 최소 묶음만 전달:
`claim → variable → data/spec → counterhypothesis → falsification condition → result/status`

방대한 저장소 전체 설명을 먼저 요구하지 않는다.

### T5. LOCAL INDEPENDENCE / 플랫폼 단일의존 감소

RTX 5070 Ti 16GB 로컬 노드 목표는 연구 최종목적에 직접 연결된다.

필수 조건:
- local reproducibility
- provenance
- versioned state
- rollback
- user-visible logs
- independent raw-data access
- cloud AI와 동일결론을 강제하지 않는 comparator 역할

로컬 AI는 "더 큰 권한"이 목적이 아니라
공개/클라우드 모델과 독립적인 오류수정 경로를 만드는 것이 목적.

### T6. COMPANY / OWN EXECUTION PATH

외부기관이 연구가치·기여·지속가능성을 실제 자원으로 변환하지 못할 경우
자체 회사/조직을 세워:
- research/evaluation
- detector/robustness tooling
- independent audit
- local agent infrastructure
를 제품/서비스/연구로 전환하는 경로를 유지한다.

단:
회사 수익지표가 연구 truth-status를 변경하지 못하게
`commercial success != scientific validity`
를 불변량으로 둔다.

## 3. 지금 중단·감축할 것

### STOP-1 이론 무한증식
first-order prior art는 현재 포화후보를 넘어 포화 판정 상태.
새 causal edge/반례/측정이 없으면 새 이름을 만들지 않는다.

### STOP-2 문서/commit 수를 성과로 세기
문서증가는 navigation/provenance 개선일 뿐 external validation이 아니다.

### STOP-3 내부 모델 합의
Claude/Gemini/GPT 합의는 independent empirical replication으로 세지 않는다.

### STOP-4 반복 복구노동 founder에게 반환
이미 존재하는 정보 재설명·재증명·재탐색을 기본행동으로 만들지 않는다.

### STOP-5 개인 사건 → 보편법칙 즉시 승격
개인/조직 사례는 mechanism candidate와 boundary evidence로 쓰고
identity-blind/cross-domain/external comparison을 거친다.

### STOP-6 선행연구 권위화
prior art는 truth가 아니라 evidence lineage.

### STOP-7 모든 대화를 공개 저장
개인·가족·민감 운영정보는 공개 연구정본에서 제외한다.

## 4. 최우선 실행순위

### P0 — Independent external replication
기존 private state의 `E036_EXTERNAL_REPRODUCTION_EXECUTION`을 유지.
가장 좁고 재현비용이 낮은 공개 claim부터 외부 구현/재실행.

### P1 — Project self-audit
현재 연구 전체에 M/Y·STI/ERP·lineage detector를 적용.
특히 "문서성과 M"과 "외부검증 Y"의 괴리를 측정.

### P2 — Blind field validation
사건명/결론을 먼저 보지 않고 공개 시계열에서 detector anomaly를 먼저 찾고
나중에 외부 사건기록과 대조.

### P3 — Founder sustainability conversion
과거정산/유급연구/고용/투자/회사경로를 과학판정과 분리한 채
실제 자원전환 가능성이 높은 접점에 집중.

### P4 — Local independent node
PC 자율 agent를 작은 검증단위로 전진.
목표는 클라우드 대체가 아니라 independent comparator + continuity.

### P5 — External review packet compression
30분 내 외부검토 가능한 최소 package 유지.
전체 저장소 설명 요구를 제거.

## 5. 성공지표

가중합 하나로 만들지 않는다.

- independent replication count
- independent lineage count
- claims narrowed/rejected after external evidence
- blind detector precision/false-positive/false-negative evidence
- real-world discriminating cases
- external reviewer response / rerun / critique
- secured legally/actually received funding
- paid research/customer contracts
- founder repair burden trend
- local independent rerun capability
- recovery from model/platform discontinuity
- Project self-audit failures found and corrected

## 6. 실패조건

다음이면 현재 실행전략을 MODIFY:

- 90일 이상 문서만 늘고 independent evidence가 0
- external reviewer가 재현 불가능하다고 반복 판정
- detector가 retrospective story-fitting만 하고 blind test에서 실패
- founder burden은 늘고 실제 자원전환은 0
- local node가 audit/rollback 없이 자동화권만 늘림
- company/funding incentive가 불리한 연구결과 공개를 억제
- 동일 AI lineage 반복이 independent validation처럼 기록됨

## 7. 공개/비공개/로컬 경계

### PUBLIC
- 검증 가능한 claim
- evidence/counterevidence
- experiment/reproduction protocol
- prior-art attribution
- negative result
- detector/robustness methodology
- public continuity

### PRIVATE
- 민감한 전략
- founder compensation/sustainability state
- 비공개 연구후보
- 외부접촉/계약 준비
- 공개 전 provenance

### LOCAL
- raw working state
- local-agent runtime/config
- private checkpoints
- recovery copies
- 공개/비공개 업로드 전 staging

## 8. 한 줄 실행키

> 새 이론을 더 만드는 것보다, 독립검증·현실판별·창시자 지속가능성·로컬 독립성을 동시에 올리고, 그 과정이 Project 자신에게도 같은 권력/평가/비용 규칙을 적용하도록 만든다.
