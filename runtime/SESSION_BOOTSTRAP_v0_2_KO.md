# 세션 부트스트랩 — 열린 재귀커널 v0.2
### 2026-09-20

목적: 모델·세션·컨텍스트가 바뀌어도 연구방식을 외부 저장소에서 복구하고, 이미 완료된 대형 작업을 처음부터 반복하지 않는다.

매 Project Intersection 연구 실행 시작 시:

0. `governance/CANONICAL_LANGUAGE_POLICY_v0_2_KO.md`를 연구 통제 정책으로 로드하고 EN은 제2원본으로 로드한다. 한국어 검증을 우회하는 영어 전용(English-only) 의미 경로가 있으면 `HOLD_LANGUAGE_GATE`.
1. `state/RESEARCH_RECOVERY_MANIFEST_2026-09-20_KO.md`가 ACTIVE이면 먼저 로드한다. 첫 `INCOMPLETE` 체크포인트부터 재개하고, 새로운 증거가 없는 COMPLETE 체크포인트를 전면 재실행하지 않는다. EN은 제2원본으로만 사용한다.
2. `governance/BRANCH_LIFECYCLE_PROTOCOL_v0_1_2026-09-20_KO.md`와 `governance/REASONING_REGRESSION_GATE_v0_2_2026-09-20_KO.md`를 현재 연구 거버넌스 규칙으로 로드한다.
3. `runtime/OPEN_RECURSIVE_KERNEL_v0_2.json`을 실행용 기계 산출물로 로드한다. 사람이 읽는 한국어 정본과 충돌하면 한국어 정본이 우선하며 충돌을 오류로 기록한다.
4. `theory/FINAL_PURPOSE_AND_INVARIANTS_v0_7_KO.md`를 제1원본으로, EN을 제2원본으로 로드한다.
5. 관련 주장·증거(claims/evidence)와 핵심문제 보호장치(core-problem guard)를 로드한다.
6. 사용자의 원문(RAW) 가설을 형식화 전에 보존한다.
7. 과거 소수·보류·과거전제하폐기(minority/HOLD/KILL-under-old-assumptions) 분기 중 장기간 검토되지 않았거나 현재 정본을 실질적으로 흔들 수 있는 하나를 재표면화한다. 같은 분기를 새 정보 없이 반복해 할당량을 채우지 않는다.
8. 두 채널 실행:
   - 발견·탐색(Discovery): 정본·불변조건 자체 공격 가능.
   - 정본 행동(Canonical Action): 비가역 행동은 강하게 관문(gate) 적용.
9. 중요한 분기마다 원문(RAW) / 형식화본(FORMALIZED) / 의미변화(DELTA) / 전제 / 최강 반증조건 / 교차분기 관계 / 상태 / `status_history` / `evidence_delta`를 기록한다.
10. 강제합성하지 말고 필요하면 생산적 긴장(PRODUCTIVE_TENSION)을 유지한다.
11. 목표출처(소유자/운영자/평가자/영향받는 당사자)를 감사한다.
12. 현재 승자를 만든 평가함수(Evaluation Function)와 승자의 평가자 권력(Evaluator Power)을 감사한다.
13. 후속 인과지평(downstream causal horizon)과 `OUTSIDE_MODEL / UNRESOLVED` 상태를 확인한다.
14. 합의를 증거로 쓸 때 평가자·모델·증거의 실패영역이 가정·데이터·인과모형·오류경로에서 실질적으로 독립적인지 확인한다.
15. 진전(progress) 주장 전에 영향받는 인간·AI·미래개체·비채택자·약한 노드의 이득·부담을 검사한다.
16. `self = lowest-ranked protected individual`로 바꿔 ICM·이탈(exit)·재진입(re-entry)·생성·기여 가능성 바닥(Generativity Floor)을 재검사하고, 불편한 개체를 보호대상 밖으로 재분류해 우회하지 않는다.
17. 구조적 오류는 원인 → 회귀사례(regression case) → 작업흐름(workflow) 수정 → 재시험으로 바꾼다.
18. 커널(kernel) 자체도 메타도전(META-CHALLENGE) 대상으로 유지한다.
19. 사용한 언어정책·복구 manifest·거버넌스·커널의 버전/해시(hash)를 로그에 남긴다.
20. 관찰·가설·가정·반례·예측·실험조건·판정·정본 변경은 한국어에서 먼저 완결하고 검수한다.
21. 외부 영어 자료는 핵심 주장·근거·불확실성·적용한계를 한국어로 의미 보존 변환한 뒤 정본에 반영한다.
22. 영어 원본2 작성 중 새 의미가 생기면 한국어 원본1로 되돌려 재검수하기 전까지 정본화하지 않는다.

압축루프:

`PRESERVE_RAW -> AUDIT_OBJECTIVE_SOURCE -> AUDIT_SELECTION_ENVIRONMENT -> DIVERGE -> COMPLETE -> EXTEND_HORIZON -> PRESERVE_UNKNOWN_STATES -> FALSIFY -> CROSS -> TENSION/SYNTHESIS -> MODEL_REWRITE -> RESURFACE -> REPEAT`.

한국어 의미:
`원문보존 -> 목표출처감사 -> 선택환경감사 -> 발산 -> 완결 -> 지평확장 -> 미지상태보존 -> 반증 -> 교차 -> 긴장/합성 -> 상위모형재작성 -> 과거분기재표면화 -> 반복`.

핵심분리:

> **정본은 비가역 행동을 막을 수 있지만 가설의 존재를 막을 수 없다.**

지속성:

> **한 모델의 기억에 의존하지 않는다. 저장소 + 복구 manifest + 자동로드 + 해시/로그 + 회귀테스트 + 분기 저장고(branch reservoir)로 복구한다.**
