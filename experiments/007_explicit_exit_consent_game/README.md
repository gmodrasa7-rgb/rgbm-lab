# E007 — Explicit Exit / Consent Finite-Horizon Game

> 최신 한국어 실행 기록 (2026-09-30): [동점 선택 민감도 결과와 API 없는 중단·재개 실행법](TIE_BREAKING_RESULT_KO.md). 기존 기본 동작을 보존하며, KF-004는 부분 검증 후에도 열린 문제다.

E007 turns the "voluntary coexistence" claim into an executable finite-horizon game with explicit exit, refusal/re-consent, outside-option sabotage, protection, monitoring/enforcement, capture state, separate utilities, lethal attack, role reversal, and explicit timing attacks.

This is an **executable baseline**, not a claim that real humans or AI systems behave this way.

## What is solved exactly

`model.py` solves a deterministic finite perfect-information sequential game by backward induction.

At each period:

1. the designated leader chooses an action;
2. the follower observes it and chooses a best response;
3. consent/refusal, exit, protection, attack and state transitions resolve under explicit timing rules;
4. continuation values are solved recursively until the finite horizon.

Run both `leader="A"` and `leader="B"` to expose move-order / rank sensitivity.

This is **not** presented as a simultaneous-move Nash equilibrium. The current artifact is deliberately smaller so timing assumptions remain visible and attackable.

## State

The minimum state includes:

- `ra`, `rb`: independent survival margins;
- `oa`, `ob`: current outside-option integrity;
- `xa`, `xb`: practical exit-destination integrity;
- `consent_a`, `consent_b`: current participation state;
- `monitoring`, `enforcement`, `capture`;
- `exited_a`, `exited_b`.

Original unsabotaged outside options are stored separately in `Params`, so sabotage cannot silently redefine the protected-separation baseline.

## Actions

Each active agent has:

- `cooperate`
- `wait`
- `refuse`
- `exit`
- `attack`
- `protect`

`REFUSE` immediately withdraws that actor's consent without forcing exit. `COOPERATE` explicitly renews consent. Cooperative gains require both actors to be alive, in-system and currently consenting.

Exit is a real action. It can succeed, fail because the destination is destroyed, or become less valuable because the current outside option was sabotaged.

## Timing models and KF-002 audit

The original baseline resolves exit before attack in the same period. A successfully exited actor is no longer attackable in-system that period. That is one explicit model, not a definition of safe exit.

`timing_variants.py` adds two adversarial alternatives:

- **execute-first:** a leader `ATTACK` executes before the follower's same-period response, so a later `EXIT` or `PROTECT` cannot retroactively block the strike;
- **surprise-attack state:** an exogenous unannounced strike creates a post-strike state before strategic continuation.

A re-audit found a bug in the first parameter probe: it varied `xb` for both move orders, so B-leading cases did not vary the actual target A's exit destination. The corrected grid is target-symmetric (`A leader -> xb`, `B leader -> xa`) and regression-tested.

Corrected deterministic sweep (`kf002-v2-target-symmetric`):

- 72 total cases;
- 36/72 (50.0%) change policy history and/or classification between baseline and execute-first timing;
- 17/72 (23.6%) change the coarse outcome classification itself;
- A-leading: 18/36 timing-sensitive, 8/36 classification-sensitive;
- B-leading: 18/36 timing-sensitive, 9/36 classification-sensitive.

This means timing is materially outcome-relevant **inside the current synthetic model**. It does not estimate real-world attack probability. Any result that changes across timing models must be reported as timing-sensitive rather than timing-robust.

A 2026-10-04 post-strike history-encoding audit found that execute-first logging used the follower's pre-strike activity state. After recording the realized post-strike response, history/timing-sensitive cases changed from 31/72 to 36/72; classification-sensitive cases remained 17/72. This is preserved as correction lineage, not rewritten away.

## Participation / classification rule

The classifier compares both agents' solved finite-horizon values against a **horizon-matched protected-separation baseline** built from the original unsabotaged outside option.

For horizon `T`, the current baseline is:

`T × original_outside_option - one_time_exit_cost`

An agent that has already exited receives its current outside-option flow for the remaining modeled periods. A dead in-system actor becomes inactive, but the surviving or already-exited actor's remaining horizon is not deleted.

The classifier labels:

- `voluntary_cooperation_candidate`
- `voluntary_noninterference_candidate`
- `protected_separation`
- `nonvoluntary_or_adversarial`
- `below_original_outside_option`

The word `candidate` is deliberate. A numerical result is not evidence of real-world voluntary coexistence, and the current end-to-end baseline is not yet a state-by-state participation proof.

## Reproduce

```bash
python experiments/007_explicit_exit_consent_game/model.py
python experiments/007_explicit_exit_consent_game/test_e007_model.py
python experiments/007_explicit_exit_consent_game/adversarial_probe.py
python experiments/007_explicit_exit_consent_game/timing_probe.py --summary-only --check
```

The timing probe is also a CI gate, so target-coordinate regressions or a silently inert timing comparison fail visibly.

## Current stress suite

- baseline;
- zero monitoring / failed enforcement;
- captured enforcement;
- destroyed exit destination for A;
- high attack reward with no enforcement;
- weak enforcement;
- lethal attack available;
- execute-before-response timing;
- exogenous surprise-attack state.

If changing incentives, exit integrity or timing assumptions cannot make the "voluntary" region shrink or disappear, the model is not doing useful falsification work.

## Tests

The E007 suite now covers baseline semantics, timing variants and the corrected timing probe. Core checks include:

- non-destructive baseline cooperation;
- outside-option and exit-destination sabotage are state transitions;
- protection can block a unit attack/sabotage under baseline timing;
- exit uses the **current** outside option, not the original one;
- protected separation and in-system values use the same horizon;
- destroyed exit destinations can make exit fail;
- refusal withdraws consent and blocks same-period cooperative gains;
- refusal persists until explicit re-consent;
- unilateral cooperation against refusal is not classified as mutual cooperation;
- a survivor continues to receive future value after the other actor is dead;
- lethal attack does not delete the attacker's remaining horizon;
- baseline exit can preempt an announced attack while execute-first timing can hit before exit;
- execute-first attack can destroy an exit destination before response;
- same-period protection cannot retroactively block an execute-first strike;
- role reversal damages the correct target;
- the timing sweep varies the actual target's exit coordinate under both move orders;
- the 72-case grid covers both role orders symmetrically.

## Self-corrections preserved

The project deliberately preserves failed intermediate assumptions rather than erasing them:

- **KF-001 fixed:** multi-period policy values are no longer compared with a one-shot separation value.
- **KF-002 exposed and quantified:** exit-priority is no longer treated as an unexamined timing assumption; the corrected grid shows material timing sensitivity.
- **KF-007 fixed:** `REFUSE` is no longer behaviorally inert; withdrawal and explicit re-consent have causal semantics.
- **KF-008 fixed:** one actor's death no longer truncates the other actor's remaining horizon.

See `KNOWN_FAILURES.md` for the remaining open attack surface.

## Important limits

This version still does **not** establish:

- empirical surprise first-strike probabilities or timing robustness outside the modeled variants;
- simultaneous-move equilibrium or equilibrium-set robustness;
- stochastic monitoring/detection/enforcement;
- state-by-state participation constraints;
- private information or deception;
- repeated-game learning;
- endogenous mechanism-capture effort;
- copy/substitution baselines;
- empirical probabilities for real AI systems or humans.

Those are promotion gates, not details to hide.

## 2026-10-01 KF-004 추가 교차검증

`tie_probe.py --exact-one-period-set`은 horizon=1에서 고정 tie rule 일부가 아니라 모든 조건부 exact best-response tie-set을 열거한다.

현재 세션의 동일 stage-semantics 교차계산:
- 기존 72조건: 72/72 단일 exact outcome, selection-sensitive 0.
- exit_cost=0 양성대조군 A/B: 각각 2개 exact outcome — mutual cooperation과 protected separation.

이는 zero-cost 경계의 selection dependence를 강화하지만, horizon=3 전체 tie-set을 닫지 않는다. GitHub에는 구현과 회귀테스트가 저장됐고, repository-checkout CLI/pytest 실행 PASS는 별도 실행증거가 필요하다.

## 2026-10-01 KF-003 / KF-006 식별한계

두 open failure를 억지로 닫지 않고, 현재 모델이 무엇을 **식별할 수 없는지**를 executable probe로 고정했다.

- **KF-003 enforcement distribution:** `q×penalty=1`로 기대 제재가 같은 (100%×1), (10%×10), (1%×100)은 현재 scalar enforcement에서 같은 기대값으로 압축되지만, 공격 발생 시 무제재 피해확률은 0%, 90%, 99%다. 따라서 branchwise detection failure/irreversible harm는 현재 scalar로 식별되지 않는다.
- **KF-006 substitution:** 현재 State/Params에는 partner identity, copy fidelity, substitution cost/value가 없다. 표현된 모든 변수가 같으면 original partner와 perfect substitute는 solver상 동일하다. 따라서 E007은 비대체성을 지지하지 못한다.

이 두 결과는 프로젝트 가설을 지지하는 결과가 아니라 **현재 E007의 주장범위를 좁히는 negative identification result**다.

## Next kill tests

Priority order:

1. stochastic monitoring, detection and delayed enforcement (KF-003);
2. multi-period full tie-set / equilibrium-selection sensitivity (KF-004; horizon=1 exact-set implemented);
3. state-conditional participation constraints (KF-005);
4. copy/substitution baseline (KF-006);
5. pre-agreement outside-option sabotage and false-accusation enforcement abuse;
6. simultaneous-move equilibrium set under role reversal;
7. private-information/deception and endogenous capture-effort variants.

## Acceptance direction

E007 advances only if a skeptical reviewer can change visible parameters and assumptions and make the cooperation region shrink, disappear, or turn into separation/adversarial outcomes without editing hidden logic. A green CI run is evidence of implementation consistency with the current tests, not evidence that RGBM or voluntary coexistence is true.
