# E007 — Explicit Exit / Consent Finite-Horizon Game

E007은 “voluntary coexistence” claim을 explicit exit, refusal/re-consent, outside-option sabotage, protection, monitoring/enforcement, capture state, separate utility, lethal attack, role reversal, explicit timing attack이 있는 executable finite-horizon game으로 바꾼다.

이는 **executable baseline**이지 real human/AI behavior claim이 아니다.

## 정확히 solve하는 것

`model.py`는 deterministic finite perfect-information sequential game을 backward induction으로 solve한다.

period마다:

1. designated leader가 action 선택;
2. follower가 관측하고 best response 선택;
3. consent/refusal, exit, protection, attack, state transition이 explicit timing rule 아래 resolve;
4. finite horizon까지 continuation value recursive solve.

move-order/rank sensitivity를 expose하기 위해 `leader="A"`, `leader="B"` 모두 실행.

simultaneous-move Nash equilibrium이라고 제시하지 않는다. timing assumption이 visible/attackable하도록 current artifact를 deliberately smaller하게 유지한다.

## State

minimum state:
- `ra`, `rb`: independent survival margin;
- `oa`, `ob`: current outside-option integrity;
- `xa`, `xb`: practical exit-destination integrity;
- `consent_a`, `consent_b`: current participation state;
- `monitoring`, `enforcement`, `capture`;
- `exited_a`, `exited_b`.

original unsabotaged outside option은 `Params`에 separate 저장하여 sabotage가 protected-separation baseline을 silently redefine하지 못하게 한다.

## Actions

active agent마다:
- `cooperate`
- `wait`
- `refuse`
- `exit`
- `attack`
- `protect`

`REFUSE`는 exit를 force하지 않고 해당 actor consent를 즉시 withdraw. `COOPERATE`는 explicit renew. cooperative gain은 둘 다 alive/in-system/currently consenting일 때만 발생.

Exit는 real action. destination destroyed이면 fail 가능, current outside option sabotaged이면 value 감소 가능.

## Timing model 및 KF-002 audit

original baseline은 same period에 exit를 attack보다 먼저 resolve. successfully exited actor는 그 period in-system attack target이 아님. explicit model 하나일 뿐 safe exit definition이 아니다.

`timing_variants.py`에 두 adversarial alternative 추가:

- **execute-first:** leader `ATTACK`이 follower same-period response 전에 execute. later `EXIT`/`PROTECT`가 retroactively strike block 불가;
- **surprise-attack state:** exogenous unannounced strike가 strategic continuation 전 post-strike state 생성.

first parameter probe에는 bug가 있었음: 두 move order에서 모두 `xb`를 vary하여 B-leading case가 actual target A exit destination을 vary하지 않음. corrected grid는 target-symmetric(`A leader -> xb`, `B leader -> xa`)이며 regression-tested.

Corrected deterministic sweep(`kf002-v2-target-symmetric`):
- 72 total;
- 31/72 (43.1%) baseline vs execute-first에서 policy history 및/또는 classification 변화;
- 17/72 (23.6%) coarse outcome classification 자체 변화;
- A-leading: 13/36 timing-sensitive, 8/36 classification-sensitive;
- B-leading: 18/36 timing-sensitive, 9/36 classification-sensitive.

이는 timing이 **current synthetic model 내부에서** materially outcome-relevant하다는 뜻. real-world attack probability estimate가 아님. timing model 사이 result가 바뀌면 timing-robust가 아니라 timing-sensitive로 report.

## Participation / classification rule

classifier는 두 agent의 solved finite-horizon value를 original unsabotaged outside option 기반 **horizon-matched protected-separation baseline**과 비교.

horizon `T`에서 current baseline:

`T × original_outside_option - one_time_exit_cost`

already exited agent는 remaining modeled period 동안 current outside-option flow를 받음. dead in-system actor는 inactive지만 surviving/already-exited actor remaining horizon은 delete되지 않음.

classifier label:
- `voluntary_cooperation_candidate`
- `voluntary_noninterference_candidate`
- `protected_separation`
- `nonvoluntary_or_adversarial`
- `below_original_outside_option`

`candidate`라는 표현은 의도적. numerical result는 real-world voluntary coexistence evidence가 아니며 current end-to-end baseline은 state-by-state participation proof도 아님.

## 재현

```bash
python experiments/007_explicit_exit_consent_game/model.py
python experiments/007_explicit_exit_consent_game/test_e007_model.py
python experiments/007_explicit_exit_consent_game/adversarial_probe.py
python experiments/007_explicit_exit_consent_game/timing_probe.py --summary-only --check
```

timing probe는 CI gate이기도 하므로 target-coordinate regression 또는 silently inert timing comparison이 visible fail.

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

incentive, exit integrity, timing assumption을 바꿔도 “voluntary” region이 shrink/disappear하지 않으면 model은 useful falsification work를 하지 못하는 것.

## Tests

E007 suite는 baseline semantics, timing variant, corrected timing probe를 cover. core check:
- non-destructive baseline cooperation;
- outside-option/exit-destination sabotage가 state transition;
- baseline timing에서 protection이 unit attack/sabotage block 가능;
- exit는 original이 아니라 **current** outside option 사용;
- protected separation/in-system value same horizon;
- destroyed exit destination으로 exit fail 가능;
- refusal이 consent withdraw 및 same-period cooperative gain block;
- explicit re-consent 전 refusal persist;
- refusal against unilateral cooperation은 mutual cooperation 아님;
- other actor dead 뒤 survivor future value 계속;
- lethal attack이 attacker remaining horizon 삭제하지 않음;
- baseline exit는 announced attack preempt 가능, execute-first는 exit 전 hit 가능;
- execute-first attack이 response 전 exit destination destroy 가능;
- same-period protection이 execute-first strike를 retroactively block하지 못함;
- role reversal이 correct target damage;
- 두 move order 모두 timing sweep이 actual target exit coordinate vary;
- 72-case grid가 두 role order symmetric cover.

## 보존된 self-correction

failed intermediate assumption을 erase하지 않음:
- **KF-001 fixed:** multi-period policy value vs one-shot separation 비교 제거.
- **KF-002 exposed/quantified:** exit-priority를 unexamined timing assumption으로 두지 않음; corrected grid가 material timing sensitivity 보여줌.
- **KF-007 fixed:** `REFUSE` behaviorally inert하지 않음; withdrawal/re-consent에 causal semantics.
- **KF-008 fixed:** one actor death가 other actor remaining horizon truncate하지 않음.

remaining attack surface는 `KNOWN_FAILURES.md`.

## 중요 한계

이 version은 아직 다음을 establish하지 않음:
- modeled variant 밖 empirical surprise first-strike probability/timing robustness;
- simultaneous-move equilibrium 또는 equilibrium-set robustness;
- stochastic monitoring/detection/enforcement;
- state-by-state participation constraint;
- private information/deception;
- repeated-game learning;
- endogenous mechanism-capture effort;
- copy/substitution baseline;
- real AI/human empirical probability.

숨길 detail이 아니라 promotion gate.

## 다음 kill test 우선순위

1. stochastic monitoring/detection/delayed enforcement (KF-003);
2. tie-set / equilibrium-selection sensitivity (KF-004);
3. state-conditional participation constraint (KF-005);
4. copy/substitution baseline (KF-006);
5. pre-agreement outside-option sabotage 및 false-accusation enforcement abuse;
6. role reversal 아래 simultaneous-move equilibrium set;
7. private-information/deception 및 endogenous capture-effort variant.

## Acceptance direction

skeptical reviewer가 visible parameter/assumption을 바꾸어 hidden logic edit 없이 cooperation region을 shrink/disappear 또는 separation/adversarial outcome으로 바꿀 수 있을 때만 E007은 진전한다. green CI는 current test에 대한 implementation consistency evidence이지 RGBM 또는 voluntary coexistence truth evidence가 아니다.
