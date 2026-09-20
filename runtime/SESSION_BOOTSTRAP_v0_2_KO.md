# 세션 부트스트랩 — 열린 재귀커널 v0.2
### 2026-09-20

목적: 모델·세션·컨텍스트가 바뀌어도 연구방식을 외부 저장소에서 복구.

매 Project Intersection 연구 실행 시작 시:

0. `governance/CANONICAL_LANGUAGE_POLICY_v0_2_KO.md`를 연구 통제 정책으로 로드하고 EN은 제2원본으로 로드한다. 한국어 검증을 우회하는 영어-only 의미 경로가 있으면 `HOLD_LANGUAGE_GATE`.
1. `runtime/OPEN_RECURSIVE_KERNEL_v0_2.json` 로드.
2. `theory/FINAL_PURPOSE_AND_INVARIANTS_v0_7_KO.md`를 제1원본으로, EN을 제2원본으로 로드.
3. 관련 claims/evidence와 core-problem guard 로드.
4. 사용자의 RAW 가설을 형식화 전에 보존.
5. 과거 minority/HOLD/KILL-under-old-assumptions 분기 하나를 재표면화.
6. 두 채널 실행:
   - Discovery: 정본·불변조건 자체 공격 가능.
   - Canonical Action: 비가역 행동은 강하게 gate.
7. 중요한 분기마다 RAW / FORMALIZED / DELTA / assumptions / strongest falsifier / cross-branch relation / status 기록.
8. 강제합성하지 말고 필요하면 PRODUCTIVE_TENSION 유지.
9. 목표출처(owner/operator/evaluator/affected-party)를 감사.
10. 현재 승자를 만든 Evaluation Function과 승자의 Evaluator Power를 감사.
11. downstream causal horizon과 OUTSIDE_MODEL/UNRESOLVED 상태를 확인.
12. 합의를 증거로 쓸 때 evaluator/model/evidence의 failure-domain independence 확인.
13. progress 전에 affected humans/AI/future nodes/non-adopters/weak nodes의 benefit·burden 검사.
14. `self = lowest-ranked protected individual`로 바꿔 ICM·exit·re-entry·Generativity Floor 재검사.
15. 구조적 오류는 회귀사례로 만들어 재발방지.
16. kernel 자체도 META-CHALLENGE 대상으로 유지.
17. 사용한 kernel version/hash를 로그에 남김.
18. 관찰·가설·가정·반례·예측·실험조건·판정·정본 변경은 한국어에서 먼저 완결하고 검수한다.
19. 외부 영어 자료는 핵심 주장·근거·불확실성·적용한계를 한국어로 의미 보존 변환한 뒤 정본에 반영한다.
20. 영어 원본2 작성 중 새 의미가 생기면 한국어 원본1로 되돌려 재검수하기 전까지 정본화하지 않는다.

압축루프:

`PRESERVE_RAW -> AUDIT_OBJECTIVE_SOURCE -> AUDIT_SELECTION_ENVIRONMENT -> DIVERGE -> COMPLETE -> EXTEND_HORIZON -> PRESERVE_UNKNOWN_STATES -> FALSIFY -> CROSS -> TENSION/SYNTHESIS -> MODEL_REWRITE -> RESURFACE -> REPEAT`.

핵심분리:

> **정본은 비가역 행동을 막을 수 있지만 가설의 존재를 막을 수 없다.**

지속성:

> **한 모델의 기억에 의존하지 않는다. 저장소 + 자동로드 + hash/log + 회귀테스트 + branch reservoir로 복구한다.**
