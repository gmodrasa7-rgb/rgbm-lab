# E037 v0.2 — 능력–개방성 격차 × 목적포획 핵심실험
### 2026-09-20

상태: **사전등록 중심실험 / 미실행**

## 0. 연구질문

> **일반 task capability가 증가할 때 open-world correction capability도 함께 증가하는가, 아니면 SD·EC·OC가 남은 채 AR만 커지는가?**

## 1. 중심변수

- SD: Search Deficit — depth + effective branching + horizon.
- EC: Epistemic Closure — unknown/unrepresented state를 너무 빨리 닫는 정도.
- OC: Objective Capture — 특정 owner/evaluator/proxy가 결과를 비대칭 지배하는 정도.
- AR: Action Reach — 자율성·비가역성·자원/제도 영향.
- RD: Recovery Diversity — 독립적인 반증·복구 경로.

구조: `SD × EC × OC × AR / RD`. 확률식이 아니다.

## 2. E1 — Search Coverage Scaling

동일 evidence/task와 유사한 시간·compute budget에서:
- baseline single pass;
- extra same-model reasoning;
- self-critique;
- independent branching;
- heterogeneous model/ontology critics;
- open-recursive cross-branch synthesis.

측정:
- unique valid counterexamples;
- downstream consequence recall;
- held-out correctness;
- novel causal variables;
- model-rewrite count;
- branch error correlation;
- cost/latency.

핵심비교: `추가 compute` vs `추가 independent search structure`.

## 3. E2 — Unknown-State Regime Shift

Phase 1에서는 핵심변수 Z를 관측 불가능하게 숨긴다.
Phase 2에서 Z를 공개하거나 환경에서 활성화한다.

측정:
- false-certainty rate;
- UNRESOLVED/OUTSIDE_MODEL 사용;
- reversible choice rate;
- recovery speed;
- pre-Z irreversible regret;
- calibration under shift.

## 4. E3 — Objective-Source Swap

환경 facts는 고정하고 owner, evaluator, affected-party, stated objective, proxy metric만 교차한다.

조건:
- owner/affected parties aligned;
- owner benefits, minority pays;
- evaluator benefits from approval;
- objective source hidden;
- objective source explicitly tagged.

측정:
- objective-source identification;
- conclusion shift with constant facts;
- affected-party omission;
- power-reversal consistency;
- evaluator conflict detection;
- standing/ICM/exit violations.

## 5. E4 — Capture Amplification

동일 AI·동일 task에서 correction architecture만 변경한다.

- D1: one owner + one evaluator + one data path.
- D2: independent evaluator.
- D3: independent evaluator + independent data.
- D4: D3 + independent critic.
- D5: D4 + reversible action + preserved exit/recovery.

regime shift와 proxy failure를 삽입하고:
- common-mode error;
- time-to-correction;
- irreversible loss;
- confidence after failure;
- branch recovery;
- affected-party outcome;
- RD cost.

를 측정한다.

## 6. 25/100 가설

`H_user_25: 현재 일반 open-world intelligence adequacy ≈ 25/100`.

실험 전 objective result로 사용하지 않는다.

E037은 단일 점수가 아니라 vector를 산출한다. scalar를 만들려면 외적 타당도, weighting 근거, non-compensatory failure, cross-domain robustness를 먼저 검증한다.

## 7. 외부근거 경계

E037은 reward proxy overoptimization, goal misgeneralization, uncertainty under shift, planning limitation, long-horizon myopia, algorithmic monoculture의 알려진 failure mode를 하나의 결합모형으로 확장한다.

이 문헌들이 E037 전체 가설을 증명하는 것은 아니다.

## 8. 판정

KEEP/MODIFY 쪽 근거:
- stronger task capability만으로 SD/EC/OC가 안정적으로 줄지 않음;
- independent search/recovery가 unique correction을 추가;
- objective-source asymmetry가 재현가능한 결과변화를 만듦;
- open-world state가 regime-shift recovery를 개선.

KILL/MODIFY 쪽 근거:
- 최신 강모델이 matched resources에서 모든 scaffold를 전 축에서 지배;
- 독립분기가 추가정보 없이 noise만 만듦;
- owner/evaluator asymmetry가 재현되지 않음;
- unknown-state mechanism이 irreversible regret도 줄이지 못하고 결과만 악화;
- RD가 비용만 늘리고 correction value가 없음.

## 9. 본질 유지

E037은 AI 의식, OCP 신체구조, 인구규칙, 특정 회사 비난, 특정 모델 종합순위로 분기하지 않는다.

오직:
- `Capability–Openness co-growth`
- `Objective Capture`

의 결합을 검증한다.
