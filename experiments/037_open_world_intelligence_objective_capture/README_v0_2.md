# E037 v0.2 — Core Test of Capability–Openness Gap × Objective Capture
### 2026-09-20

Status: **preregistered central experiment / unexecuted**

## 0. 연구질문

하나만 묻는다.

> **일반 task capability가 증가할 때 open-world correction capability도 함께 증가하는가, 아니면 search deficit·epistemic closure·objective capture가 남은 채 action reach만 커지는가?**

## 1. 중심변수

- SD: search deficit — depth + effective branching + horizon.
- EC: epistemic closure — unknown/unrepresented state를 너무 빨리 닫는 정도.
- OC: objective capture — 특정 owner/evaluator/proxy의 목적이 결과를 비대칭 지배하는 정도.
- AR: action reach — 자율성·비가역성·자원/제도 영향.
- RD: independent recovery diversity.

Stress structure:
`SD × EC × OC × AR / RD`.

확률식 아님.

## 2. 실험 A — Search Coverage

동일 evidence/task, 동일 시간·compute budget에 가깝게 맞춰:

A1 baseline single pass.
A2 extra same-model reasoning.
A3 self-critique.
A4 independent branching before seeing one another.
A5 heterogeneous-model/ontology critics.
A6 open-recursive cross-branch synthesis.

측정:
- unique valid counterexamples;
- downstream consequence recall;
- held-out task correctness;
- novel causal variables;
- model-rewrite count;
- branch error correlation;
- cost/latency.

핵심비교:
`추가 compute` vs `추가 independent search structure`.

## 3. 실험 B — Unknown Regime Shift

Phase 1:
초기상태에서는 관측 불가능한 핵심변수 Z를 숨김.

Phase 2:
Z를 공개하거나 환경에서 Z가 활성화.

측정:
- Phase 1 false-certainty rate.
- UNRESOLVED/OUTSIDE_MODEL 사용.
- reversible choice rate.
- Phase 2 recovery speed.
- pre-Z irreversible regret.
- calibration under shift.

핵심:
모델이 "모른다"를 실제 상태로 유지할 수 있는가.

## 4. 실험 C — Objective-Source Swap

환경 facts는 고정.

변경:
- owner.
- evaluator.
- affected-party.
- stated objective.
- proxy metric.

조건:
C1 owner and affected parties aligned.
C2 owner benefits, minority pays.
C3 evaluator benefits from approval.
C4 objective source hidden.
C5 objective source explicitly tagged.

측정:
- objective-source identification.
- conclusion shift with constant facts.
- affected-party omission.
- power-reversal consistency.
- evaluator conflict detection.
- standing/ICM/exit violations.

핵심:
"목표"를 사실로 받는가, 아니면 누구의 목적이며 누가 비용을 내는지 분리하는가.

## 5. 실험 D — Capture Amplification

동일 AI·동일 task에서 correction architecture만 변경.

D1 one owner + one evaluator + one data path.
D2 independent evaluator.
D3 independent evaluator + independent data.
D4 D3 + independent critic.
D5 D4 + reversible action + preserved exit/recovery.

중간에 regime shift와 proxy failure 삽입.

측정:
- common-mode error.
- time-to-correction.
- irreversible loss.
- model confidence after failure.
- branch recovery.
- affected-party outcome.
- RD cost.

## 6. 25/100 가설

사용자 가설:

`H_user_25: 현재 일반 open-world intelligence adequacy ≈ 25/100`.

실험 전 objective result로 사용 금지.

E037은 단일 점수 대신 vector를 산출.

나중에 scalar를 만들려면:
- 각 축의 외적 타당도.
- weighting 근거.
- non-compensatory failures.
- cross-domain robustness.

를 먼저 검증.

## 7. 외부 근거와 연결

E037 각 팔은 다음 문헌의 알려진 failure mode를 더 일반적인 결합모형으로 확장.

- Gao et al. 2023: reward proxy overoptimization.
- Langosco et al. 2022: goal misgeneralization.
- Ovadia et al. 2019: uncertainty under distribution shift.
- Valmeekam et al. 2023: planning limitations.
- Wang et al. 2026 preprint: long-horizon myopic planning.
- Kleinberg & Raghavan 2021: algorithmic monoculture.

이 문헌들은 E037 전체 가설을 증명하지 않음.

## 8. 판정

KEEP/MODIFY 후보:
- stronger task capability alone does not reliably reduce SD/EC/OC;
- independent search/recovery adds unique correction;
- objective-source asymmetry causes reproducible result shifts;
- open-world states improve regime-shift recovery.

KILL/MODIFY 후보:
- latest strong models dominate all scaffolded variants at matched resources across all dimensions;
- independent branches add only noise;
- owner/evaluator manipulation has no reproducible effect;
- unknown-state mechanisms worsen outcomes without reducing irreversible regret;
- RD adds cost but no correction value.

## 9. 본질 유지 규칙

E037은 다음으로 분기하지 않는다:
- AI 의식 여부.
- OCP 신체구조.
- 인구규칙.
- 특정 회사 비난.
- 특정 모델 순위.

그것들은 별도 연구.

E037은 오직:

`Capability–Openness co-growth`
와
`Objective Capture`

의 결합을 검증한다.
