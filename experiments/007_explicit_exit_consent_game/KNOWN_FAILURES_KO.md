# E007 알려진 실패 / 열린 공격 표면

이 파일은 의도적으로 README보다 엄격하다. 현재 executable baseline이 misleadingly favorable result를 낼 수 있는 mechanism을 기록한다. 수정된 failure도 provenance로 남기며 삭제하지 않는다.

## KF-001 — Horizon denominator mismatch — FIXED

**Failure:** 첫 executable draft는 multi-period in-system policy value를 one-shot separation value와 비교했다.

**왜 위험한가:** in-system stay가 단지 더 많은 period에 utility를 accumulate하기 때문에 superior해 보일 수 있었다.

**수정:** protected separation을 horizon-match(`T × original outside-option flow - one-time exit cost`)했고, exited agent는 remaining period 동안 outside-option flow를 받으며 regression test를 추가했다.

**상태:** PR #15에서 fixed; provenance로 보존.

---

## KF-002 — Announced-attack / exit-priority artifact — IMPLEMENTED AND QUANTIFIED; REAL-WORLD TIMING ROBUSTNESS OPEN

**baseline failure:** original sequential solver는 leader action 선택 → follower 관측 → **exit before attack** 순서로 joint action resolve. follower는 leader의 `attack` 관측 후 `exit`를 선택해 exit destination이 intact하면 same-period attack을 피할 수 있다.

**왜 위험한가:** genuine surprise first-strike model이 아니며 attacker가 target reaction 전에 act할 수 있으면 practical exit/survivability를 과대평가할 수 있다.

**수정:** `timing_variants.py`에 baseline semantics를 바꾸지 않고 두 explicit adversarial timing alternative 추가:

1. `execute_first`: designated leader가 `ATTACK` 선택 시 follower same-period response 전에 attack/sabotage execute;
2. `surprise_attack_state`: unannounced exogenous strike가 strategic continuation 전 post-strike state 구성.

`timing_probe.py`는 deterministic parameter grid에서 observed-action/exit-priority solver와 `execute_first` 비교. re-audit에서 first timing probe의 두 번째 bug도 발견/fix: 두 role order 모두 `xb`를 vary해 B-leader half가 실제 target A exit destination을 vary하지 않았음. corrected target-symmetric sweep은 `A leader -> xb`, `B leader -> xa`; regression test가 mapping enforce.

**Corrected audit (grid version `kf002-v2-target-symmetric`):**

- 72 total cases;
- 31/72 (43.1%) policy history 및/또는 classification 변화;
- 17/72 (23.6%) coarse classification 자체 변화;
- A-leading: 13/36 timing-sensitive, 8/36 classification-sensitive;
- B-leading: 18/36 timing-sensitive, 9/36 classification-sensitive.

**해석:** timing은 이 model 내부에서 materially outcome-relevant. 따라서 baseline + execute-first timing(필요 시 surprise-attack stress state)을 견디기 전 E007 headline result를 timing-robust라 부르면 안 됨. count는 model-sensitivity measurement이지 real attack/reaction timing empirical probability가 아님.

**상태:** hidden/unmodeled timing defect는 explicit, tested, quantified dimension으로 전환됨. scientific/empirical first-strike timing robustness는 open이며 silent assumption 대신 limitation으로 report해야 함.

---

## KF-003 — Deterministic enforcement — OPEN

**Failure:** monitoring/enforcement가 boolean이며 active 시 enforcement가 immediate scalar penalty.

**왜 위험한가:** expected enforcement가 variance, delayed punishment, missed detection, punishment 전에 irreversible harm을 숨길 수 있음.

**Required attack:** probability 또는 enumerated state를 가진 explicit detection/enforcement branch를 추가하고 low-probability/high-penalty enforcement 아래 one-shot irreversible attack이 attractive한지 측정.

**상태:** open.

---

## KF-004 — Deterministic tie-breaking can fabricate a single policy — OPEN

**Failure:** sequential solver가 deterministic action-order tie-breaking 사용.

**왜 위험한가:** near-indifferent strategy가 multiple best response인데 unique policy처럼 보일 수 있음. headline `cooperation solution`이 arbitrary equilibrium-selection artifact일 수 있음.

**Required attack:** explicit tolerance 내 tied best-response set enumerate. full tie set 전부에서 relevant voluntary property가 유지될 때만 robust로 classify하거나 selection dependence report.

**상태:** open.

---

## KF-005 — Dynamic participation constraint is incomplete — OPEN

**Original failure:** consent가 이전에는 causal이 아니라 descriptive.

**현재 fixed:** `REFUSE`가 consent false, `COOPERATE`가 explicit renewal, cooperative gain은 둘 다 currently consenting할 때만 발생. refusal에 대한 unilateral cooperation은 mutual cooperation으로 classify되지 않음.

**remaining failure:** solver는 여전히 every reachable decision state의 participation constraint를 prove하는 대신 final solved value와 original horizon-matched protected-separation baseline 비교. end-to-end value check는 pass해도 each intermediate state에서 continuation이 individually preferable했는지는 establish하지 못함.

**Required attack:** every reachable state에서 state-conditional continuation value와 state-appropriate protected separation 비교, rational protected withdrawal을 선호하는 history report.

**상태:** open, KF-007 fix 후 narrowed.

---

## KF-006 — No copy/substitution baseline — OPEN

**Failure:** independent partner value가 simply copy/absorb/replace될 수 없다고 가정.

**왜 위험한가:** useful information/capability가 cheaply substitutable하면 independent node 보존의 apparent instrumental reason이 사라질 수 있음.

**Required attack:** substitution/copy action 또는 external baseline 추가 후 preservation/cooperation region 생존 test.

**상태:** open.

---

## KF-007 — `REFUSE` behaviorally inert — FIXED

**earlier draft failure:** `Action.REFUSE`가 action set에 있었지만 payoff/state transition/consent/cooperation consequence가 없었음.

**수정:** `REFUSE`는 exit를 force하지 않고 즉시 actor consent를 false로 설정; partner non-consenting 동안 unilateral cooperate attempt는 cooperative gain 불가; 해당 actor가 `COOPERATE`를 explicit 선택할 때까지 consent withdrawn 유지; classifier가 strongest cooperation label 전에 explicit mutual cooperation 요구.

**Regression coverage:** same-period refusal, persistence, explicit re-consent, refusal against unilateral cooperation classification test.

**상태:** PR #15에서 fixed. broader dynamic-participation problem은 KF-005로 남음.

---

## KF-008 — Terminal-on-any-death truncates survivor horizon — FIXED

**earlier draft failure:** 어느 actor든 resource zero가 되면 recursion terminate하여 surviving/already-exited actor의 remaining modeled utility까지 삭제.

**수정:** recursion은 finite horizon에서만 terminate. dead in-system actor는 `_effective(...)`로 inactive, surviving/already-exited actor는 model-defined flow 계속 수령.

**Regression coverage:** other actor가 이미 dead 또는 lethal attack 뒤 survivor continuation test.

**상태:** PR #15에서 fixed. timing, stochastic enforcement 등 open mechanism이 lethal attack 선택 여부를 바꿀 수 있으므로 lethal-attack robustness를 establish하지 않음.

---

## Promotion rule

KF-003–KF-006이 unresolved인 동안 E007을 validated voluntary-cooperation benchmark로 설명하면 안 된다. timing-sensitive result는 single timing-independent conclusion이 아니라 explicit KF-002 timing variant 전반으로 report해야 한다. KF-001/KF-007/KF-008은 fixed implementation/semantic failure. KF-002는 더 이상 hidden timing assumption이 아니지만 empirical first-strike safety를 establish하지 않는다. green CI는 current test에 대한 internal implementation consistency이지 real human, frontier AI, stochastic enforcement, equilibrium-selection robustness, cheap substitution, real attack timing capture evidence가 아니다.
