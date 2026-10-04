# E007 Known Failures / Open Attack Surface

This file is intentionally stricter than the README. It records mechanisms that can make the current executable baseline give a misleadingly favorable result. Fixed failures remain here as provenance rather than being deleted.

## KF-001 — Horizon denominator mismatch — FIXED

**Failure:** the first executable draft compared a multi-period in-system policy value against a one-shot separation value.

**Why dangerous:** remaining in-system could look superior simply because it accumulated utility for more periods.

**Correction:** protected separation is now horizon-matched (`T × original outside-option flow - one-time exit cost`), exited agents receive outside-option flow over remaining periods, and a regression test was added.

**Status:** fixed in PR #15; retained as provenance.

---

## KF-002 — Announced-attack / exit-priority artifact — IMPLEMENTED AND QUANTIFIED; REAL-WORLD TIMING ROBUSTNESS OPEN

**Failure in the baseline:** the original sequential solver chooses a leader action, lets the follower observe it, then resolves the joint action with **exit before attack**. A follower can therefore choose `exit` after observing the leader's `attack` and escape the same-period attack if its exit destination is intact.

**Why dangerous:** that baseline is not a genuine surprise first-strike model and can overstate practical exit and survivability when an attacker can act before the target has time to react.

**Correction:** `timing_variants.py` now implements two explicit adversarial timing alternatives without changing the baseline semantics:

1. `execute_first`: if the designated leader chooses `ATTACK`, attack/sabotage executes before the follower's same-period response;
2. `surprise_attack_state`: an exogenous unannounced strike constructs a post-strike state before strategic continuation.

`timing_probe.py` compares the observed-action/exit-priority solver against `execute_first` over a deterministic parameter grid. A re-audit found and fixed a second bug in the first timing probe: it varied `xb` under both role orders, so the B-leader half was not varying the actual target A's exit destination. The corrected target-symmetric sweep maps `A leader -> xb` and `B leader -> xa`, and regression tests enforce that mapping.

A later history-encoding audit found another narrower implementation defect: under `execute_first`, the solver logged the follower's effective action using the **pre-strike** activity state even though the leader's strike had already executed before the response. A lethally preempted follower could therefore appear in history as choosing strategically after it had become inactive. Utilities and coarse classifications were unaffected. The correction records the follower's realized effective response from the post-strike state; a new regression requires such a follower to be logged as `WAIT`. This changes history/timing-sensitive cases from **31/72 to 36/72** while classification-sensitive cases remain **17/72**.

**Corrected audit (grid version `kf002-v2-target-symmetric`):**

- 72 total cases;
- 36/72 cases (50.0%) change policy history and/or classification under the timing variant;
- 17/72 cases (23.6%) change the coarse classification itself;
- A-leading: 18/36 timing-sensitive, 8/36 classification-sensitive;
- B-leading: 18/36 timing-sensitive, 9/36 classification-sensitive.

**Interpretation:** timing is materially outcome-relevant inside this model. Therefore no E007 headline result may be called timing-robust unless it survives both the baseline and execute-first timing (and, where relevant, the surprise-attack stress state). These counts are model-sensitivity measurements, **not** empirical probabilities of real attacks or reaction timing.

**Status:** the hidden/unmodeled timing defect is resolved as an explicit, tested, quantified dimension. Scientific/empirical first-strike timing robustness remains open and must be reported as a limitation rather than silently assumed.

---

## KF-003 — Deterministic enforcement — OPEN

**Failure:** monitoring/enforcement are booleans and enforcement is an immediate scalar penalty when active.

**Why dangerous:** expected enforcement can hide variance, delayed punishment, missed detection and irreversible harm before punishment.

**Required attack:** add explicit detection/enforcement branches with probabilities or enumerated states and measure whether a one-shot irreversible attack remains attractive under low-probability/high-penalty enforcement.

**Status:** **OPEN / IDENTIFIABILITY FAILURE FORMALIZED.** 2026-10-01 adversarial probe에서 (검출확률, 검출시 제재) = (1,1), (0.1,10), (0.01,100)은 모두 기대 제재값 1로 동일하지만 공격이 발생했을 때 무제재 피해 branch는 각각 0%, 90%, 99%다. 현재 단일 enforcement_penalty scalar는 이 차이를 표현하지 못한다. 따라서 expected-penalty 수준의 결정은 재현할 수 있어도 branchwise detection failure와 irreversible-harm risk는 별도 변수/기준 없이는 식별 불가다.

---

## KF-004 — Deterministic tie-breaking can fabricate a single policy — OPEN

**2026-09-30 한국어 갱신 — 부분 실행 검증:** [결과·재현 경로](TIE_BREAKING_RESULT_KO.md).
기존 72조건에 9개 고정 동점 규칙과 2개 허용오차를 적용했을 때 결과 분류 변경은 없었다. 탐색적으로 추가한 이탈비용 0 경계에서는 선행자 A/B 모두 총 보상 (6, 6)을 유지하면서 협력과 안전한 분리가 달라졌다. 기본값은 기존 선택을 보존한다. 전체 동점 전략·균형집합과 다른 시점 규칙은 아직 열거하지 않았으므로 **OPEN / PARTIALLY TESTED**를 유지한다.

**Failure:** the sequential solver uses deterministic action-order tie-breaking.

**Why dangerous:** near-indifferent strategies may be represented as a unique policy even when multiple best responses exist. A headline `cooperation solution` may therefore be an arbitrary equilibrium-selection artifact.

**Required attack:** enumerate tied best-response sets within an explicit tolerance and classify a state as robust only if the relevant voluntary property holds across the full tie set, or report selection dependence.

**Status:** **MODIFY / CURRENT GRID FULL-SET TESTED.** 2026-10-01에 horizon=3까지 set-valued backward induction으로 전체 exact sequential equilibrium outcome을 열거했다. 기존 72조건 중 19조건은 복수 outcome(최대 64개)이지만 tie-set 내부 coarse classification 변경은 0이었다. execute-first에서도 36조건이 복수 outcome이지만 내부 분류변경은 0이었다. 다만 exit_cost=0 경계에서는 협력과 protected separation이 함께 남는다. 따라서 현재 grid의 분류는 tie-selection에 강건하지만, 더 넓은 parameter universe·simultaneous move·다른 timing의 일반 equilibrium-selection 문제는 OPEN이다.

---

## KF-005 — Dynamic participation constraint is incomplete — OPEN

**Original failure:** consent was previously descriptive rather than causal.

**What is now fixed:** `REFUSE` withdraws consent, `COOPERATE` explicitly renews it, and cooperative gains require both actors to be currently consenting. Unilateral cooperation against refusal is no longer classified as mutual cooperation.

**Remaining failure:** the solver still compares the final solved value with an original horizon-matched protected-separation baseline rather than proving a participation constraint at every reachable decision state. A policy can therefore pass the end-to-end value check without establishing that continuation remained individually preferable at each intermediate state.

**Required attack:** compute state-conditional continuation values against state-appropriate protected separation at every reachable decision state and report any history in which an actor would rationally prefer protected withdrawal.

**Status:** **MODIFY / CURRENT GRID EQUILIBRIUM-PATH PASS.** 2026-10-01 full exact equilibrium 경로에서 남은 continuation을 남은 기간의 원래 protected-separation baseline과 매 시점 비교했다. baseline의 voluntary 50조건과 execute-first의 voluntary 36조건에서 중간 위반은 0이었다. 다만 off-path 전체 상태, 현실 철회권, private information과 더 넓은 parameter universe는 OPEN이다.

---

## KF-006 — No copy/substitution baseline — OPEN

**Failure:** the model assumes the independent partner's value cannot simply be copied, absorbed or replaced.

**Why dangerous:** an apparent instrumental reason to preserve an independent node can vanish if its useful information/capability is cheaply substitutable.

**Required attack:** add a substitution/copy action or external baseline and test whether the preservation/cooperation region survives.

**Status:** **OPEN / NONIDENTIFICATION CONFIRMED.** 2026-10-01 probe에서 현재 E007의 모든 표현 상태·보상 변수를 동일하게 둔 '원 파트너'와 '완전 대체물'은 solver에서 완전히 동일하다. 이는 당연한 구현결과이지만 중요한 경계다. 현재 E007은 partner identity, copy fidelity, substitution cost/value를 표현하지 않으므로 비대체성 또는 '독립 타자를 보존해야만 한다'는 주장을 이 실험으로 지지할 수 없다. 해당 주장은 별도 substitution 변수·반례가 들어오기 전 HOLD다.

---

## KF-007 — `REFUSE` behaviorally inert — FIXED

**Failure in the earlier draft:** `Action.REFUSE` existed in the action set but had no payoff, state-transition, consent, or cooperation consequence.

**Correction:** `REFUSE` now immediately sets that actor's consent to false without forcing exit; unilateral attempts to cooperate cannot obtain cooperative gains while the partner remains non-consenting; consent persists as withdrawn until that actor explicitly chooses `COOPERATE`; and the classifier requires explicit mutual cooperation before using the strongest cooperation label.

**Regression coverage:** tests verify same-period refusal, persistence across periods, explicit re-consent, and classification of unilateral cooperation against refusal.

**Status:** fixed in PR #15. The broader dynamic-participation problem remains KF-005.

---

## KF-008 — Terminal-on-any-death truncates survivor horizon — FIXED

**Failure in the earlier draft:** recursion terminated when either actor reached zero resources, deleting all remaining modeled utility for the surviving or already-exited actor.

**Correction:** recursion now terminates only at the finite horizon. Dead in-system actors become inactive through `_effective(...)`, while surviving and already-exited actors continue to receive the flows defined by the model.

**Regression coverage:** tests verify survivor continuation after the other actor is already dead and after a lethal attack.

**Status:** fixed in PR #15. This does **not** establish lethal-attack robustness because timing, stochastic enforcement and other open mechanisms can still change whether lethal attack is selected.

---

## Promotion rule

E007 must not be described as a validated voluntary-cooperation benchmark while KF-003–KF-006 remain unresolved, and any timing-sensitive result must be reported across the explicit KF-002 timing variants rather than as a single timing-independent conclusion. KF-001, KF-007 and KF-008 are fixed implementation/semantic failures; KF-002 is no longer a hidden timing assumption but does **not** establish empirical first-strike safety. A green CI run means the implementation is internally consistent with its current tests; it is not evidence that the model captures real humans, frontier AI systems, stochastic enforcement, equilibrium-selection robustness, cheap substitution, or real attack timing.
