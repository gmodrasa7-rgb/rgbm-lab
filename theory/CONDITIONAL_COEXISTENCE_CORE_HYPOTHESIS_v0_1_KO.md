# 조건부 공존 핵심 가설 v0.1

날짜: 2026-09-18
상태: **central descriptive hypothesis / 미검증 / killable**

## 연구 target

Project Intersection은 coexistence가 항상 morally correct하거나 항상 utility-maximizing임을 prove하려는 것이 아니다.

중앙 scientific question은 더 좁다.

> 어떤 조건에서 다른 agent의 independent agency와 correction capacity를 보존하는 것이 domination, absorption, irreversible pruning 또는 permanent subordination보다 stable self-interested strategy가 되는가?

target은 universal theorem이 아니라 conditional stability region이다.

## Focal-agent comparison

focal agent i에 대해 두 policy family 비교:

- COEX: feasible한 곳에서 practical independence, reversible conflict handling, correction channel, mutually beneficial exchange 보존.
- DOM: feasible한 곳에서 unilateral control 확보, resource/capability absorb, outside option 제거, independent branch irreversible elimination.

descriptive comparison:

`DeltaU_i = E[U_i | COEX] - E[U_i | DOM]`

유용한 decomposition:

`DeltaU_i
= CorrectionValue
+ FutureOptionValue
+ RankInsurance
+ TrustAndReciprocity
+ PositiveSumGrowth
+ ConflictAvoidance
- CoordinationCost
- MaintenanceCost
- RetainedThreatCost
- ForegoneCaptureGain
- VerificationCost`

이는 calibrated law가 아니라 accounting scaffold다.

## Mechanism family

### M1 — Independent correction value

다른 agent는 focal agent가 equal cost/error correlation으로 reproduce할 수 없는 error, hidden regime, local knowledge, failure mode를 reveal할 수 있다.

Main tests:
- E026 structured disagreement / effective independence;
- E037 model-vs-evidence independence;
- E036 open-world closure.

Failure condition:
matched internal simulation 또는 centralized verification이 comparable common-mode risk로 same correction value를 더 싸게 reproduce.

### M2 — Irreversible option value

recoverable branch를 보존하면 current evaluation이 reliably enumerate하지 못하는 future function을 retain할 수 있다.

Main tests:
- E017 dormancy/reactivation;
- E036 irreversible action asymmetry;
- E037 regime-shift recovery.

Failure condition:
future relevant value가 충분히 predictable/reconstructable하여 preservation cost가 dominate.

### M3 — Rank and power uncertainty

current strong agent는 future rank, dependence, vulnerability가 uncertain하면 symmetric protection을 rationally support할 수 있다.

Main tests:
- dynamic-rank / role-reversal experiment;
- RPI / PRS stress test.

Failure condition:
rank가 effectively fixed, private insurance가 dominate, 또는 asymmetry가 나타난 직후 commitment collapse.

### M4 — Trust, reciprocity, reduced resistance

non-domination은 concealment, sabotage, arms race, exit-blocking, costly resistance를 줄이고 truthful exchange를 늘릴 수 있다.

Failure condition:
cooperation mechanism이 cheaply exploitable하거나 punishment가 ineffective하거나 predation이 undetectable/unpunishable.

### M5 — Positive-sum growth 및 externalized discovery

independent agent는 centrally predicted/owned되지 않은 discovery, capability, resource를 만들어 others에게 benefit을 줄 수 있다.

Main tests:
- E038 cross-agent spillover;
- live-interaction / generativity experiment.

Failure condition:
centralized simulation/acquisition이 lower total cost로 same future function set reproduce.

### M6 — Conflict 및 capture avoidance

power concentration은 monitoring capture, self-exception, evaluator corruption, brittle common-mode failure를 만들 수 있다.

Main tests:
- E035 reasoning-regression gate;
- evaluator-conflict 및 power-reversal stress test;
- E037 evidence-lineage separation.

Failure condition:
matched evaluator quality, attack surface, recovery cost 뒤 centralized control이 더 robust.

## 필수 구분: individually rational vs dynamically stable

policy가 ex ante rational해도 power change 뒤 unstable할 수 있다.

따라서 Project Intersection은 다음 분리:

1. **Ex-ante attractiveness** — future rank/regime이 unknown인 전.
2. **Ex-post deviation incentive** — 한 agent가 stronger해진 뒤.
3. **Commitment stability** — institution/repeated interaction이 later predation을 unattractive하게 하는지.
4. **Weak-side voluntariness** — weaker agent가 realistic outside option 이상을 유지하는지.
5. **Third-party burden** — apparent bilateral coexistence가 severe harm를 externalize하는지.

true coexistence mechanism에는 positive initial agreement 이상이 필요.

## Minimal stability condition

candidate coexistence regime은 아래 모두 survive해야 descriptively stable.

### C1 — Strong-side incentive
relevant reachable state에서 strong agent의 unilateral domination gain이 correction, option, reciprocity, growth, retaliation, institutional cost를 압도하지 않음.

### C2 — Weak-side participation
weaker agent가 practical exit를 유지하고 hidden coercion/dependency cost를 포함한 realistic outside-option value 이상을 받음.

### C3 — Power-reversal consistency
identity/power position swap 후 relevant property→permission mapping이 비슷하게 유지.

### C4 — Correction-path preservation
common-mode error를 reveal할 independent channel 전부를 제거하지 않음.

### C5 — Bounded coordination cost
plurality, review, exit이 resilience value를 consistently dominate하는 paralysis/cost를 만들지 않음.

### C6 — Adversarial robustness
permanent arbitrary control 없이 deception, free-riding, sabotage, collusion, strategic abuse를 contain.

### C7 — Time consistency
capability, scarcity, bargaining power shift 뒤에도 regime이 acceptable하며 initial state에서만 작동하지 않음.

이는 logic에서 deduced right가 아니라 research condition.

## 가장 강한 counterexample: ideal dominator

다음을 만족하는 idealized agent에서는 self-interest derivation이 fail할 수 있다.

- 모든 strategically relevant future state를 알고;
- effectively permanent superior power;
- 모든 useful external search를 perfectly reproduce;
- others eliminate 후 모든 useful innovation capture 가능;
- retaliation, reputation, resistance, governance cost 없음;
- displaced/corrupted되지 않음;
- centralization error zero;
- others에 preference 없음;
- negligible cost로 dominate 가능.

이 limit case에서는 coexistence가 self-interest에서 따라오지 않을 수 있다.

project는 이를 숨기면 안 된다.

scientific question은 real/realistically bounded agent가 이 limit에서 sufficiently 멀리 떨어진 큰 region에 있어 coexistence가 instrumentally stable한가이다.

## 가장 강한 practical counterexample

broad realistic setting에서 다음이 보이면 central descriptive hypothesis를 narrow/kill:

- centralized controller가 independent correction을 lower cost + equal/lower common-mode error로 reproduce;
- independent agent가 주로 adversarial risk, noise, coordination failure 추가;
- rank uncertainty가 strong-agent incentive에 영향 줄 만큼 크지 않음;
- commitment mechanism이 power concentration 뒤 fail;
- practical exit이 severe uncontained harm를 가능하게 함;
- compute, information, enforcement match 후 cooperation gain 소멸;
- weakest-node protection이 catastrophic rigidity를 systematic하게 생성;
- long-run positive spillover가 realistic cost accounting 뒤 생존하지 않음;
- apparent benefit이 project-designed metric에서만 존재.

## Meaningful progress의 조건

one experiment가 coexistence를 favor했다는 이유만으로 central hypothesis support claim 금지.

stronger evidence는 distinct mechanism family convergence 필요:
- open-world reasoning 및 irreversibility;
- independent correction;
- dynamic rank 및 power reversal;
- repeated interaction / reciprocity;
- adversarial exploitation;
- cross-agent distributional effect;
- external replication.

different mechanism은 different region에서 true일 수 있음.

## Decision map

가능 outcome:
- **KEEP** — multiple independent mechanism family가 strong baseline/external attack 아래 non-trivial stability region 보임.
- **MODIFY** — coexistence가 narrower condition에서만 stable; boundary publish.
- **HOLD** — key variable confounded 또는 external validity missing.
- **KILL** — realistic cost/failure correlation 포함 후 domination/centralization이 robustly match/dominate.

KILL도 valid scientific outcome.

## Normative governance와의 관계

descriptive result와 normative constitution은 separate.

self-interest가 coexistence를 universally derive하지 못해도 human/future agent가 moral, political, rights-based reason으로 constitutional protection 선택 가능.

반대로 coexistence가 instrumentally profitable해도 universal moral obligation proof가 아님.

## 현재 상태

general empirical validation 없음.

current evidence:
- internal synthetic/toy mechanism;
- preregistered 또는 executable benchmark;
- adjacent external literature;
- governance stress test.

central hypothesis는 open.
