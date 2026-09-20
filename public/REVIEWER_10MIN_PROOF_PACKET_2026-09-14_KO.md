# Project Intersection — 10분 Reviewer Proof Packet

상태: reviewer/funder/recruiter-facing draft. falsification-first. validated real-world coexistence claim 없음.

## 0. 이 project가 무엇인가

Project Intersection은 좁은 strategic question을 묻는다.

> power asymmetry와 self-interested incentive 아래에서도 meaningful exit를 가진 independent agent 보존이 capture, elimination, permanent control보다 strategically preferable한 조건은 무엇인가?

project는 negative answer도 가치 있게 취급한다. realistic regime 전반에서 domination이 best response로 남는다면 benchmark는 thesis를 보호하지 말고 그것을 expose해야 한다.

## 1. 실제로 build된 것

### E007 — Explicit Exit / Consent finite-horizon game

executable deterministic sequential game:

- A/B separate utility;
- cooperate / wait / refuse / exit / attack / protect;
- current outside-option integrity 및 separate practical exit-destination integrity;
- sabotage, protection, monitoring, enforcement, capture state;
- explicit refusal 및 re-consent semantics;
- survivor remaining horizon을 truncate하지 않는 lethal attack;
- A-leading / B-leading role order;
- leader ATTACK이 same-period response 전에 execute하는 alternative timing;
- explicit surprise-attack stress-state constructor;
- regression test 및 versioned failure ledger.

Repository paths:
- `experiments/007_explicit_exit_consent_game/`
- E007 issue / promotion criteria: https://github.com/gmodrasa7-rgb/rgbm-lab/issues/8

## 2. Strongest evidence of research behavior: self-correction

useful result는 model이 “cooperation을 prove”했다는 것이 아니다. own favorable result가 artifact일 수 있는 이유를 반복적으로 찾았다는 점이다.

### Fixed semantic/model failure

- **KF-001:** in-system vs protected-separation value의 horizon denominator mismatch.
- **KF-007:** `REFUSE`가 존재했지만 behaviorally inert.
- **KF-008:** 한 actor resource가 zero가 되면 survivor remaining modeled utility까지 잘못 삭제.

각 correction은 history에서 사라지지 않고 regression coverage가 됐다.

### KF-002 timing re-audit

첫 timing sweep에도 role-reversal bug가 있었다. B-leading case에서 target A exit coordinate가 아니라 B exit coordinate를 변화시켰다.

bug를 fix하고 regression-test. corrected 72-case audit(`kf002-v2-target-symmetric`) 결과:

- **31/72 (43.1%)**: exit-priority vs execute-first timing 사이 history 및/또는 classification 변화;
- **17/72 (23.6%)**: outcome classification 변화;
- A-leading: 13/36 timing-sensitive, 8/36 classification-sensitive;
- B-leading: 18/36 timing-sensitive, 9/36 classification-sensitive.

이는 synthetic-model sensitivity count이며 **empirical probability가 아니다**.

corrected timing audit은 이제 CI gate. merged re-audit PR:
- https://github.com/gmodrasa7-rgb/rgbm-lab/pull/28

corrected code의 current CI는 **214 regression tests** + timing-sensitivity gate + existing governance/evaluation smoke check를 pass.

## 3. 아직 open인 promotion blocker

다음이 unresolved인 동안 E007을 validated voluntary-cooperation benchmark로 설명하면 안 된다.

- **KF-003 — stochastic detection / delayed enforcement:** boolean/scalar penalty가 punishment 전 variance/irreversible harm을 숨길 수 있음.
- **KF-004 — tie-set / equilibrium-selection robustness:** deterministic action-order tie-breaking이 single apparent policy를 fabricate할 수 있음.
- **KF-005 — dynamic participation:** current end-to-end value check는 continuation이 every reachable state에서 individually preferable함을 prove하지 않음.
- **KF-006 — copy/substitution baseline:** independent partner를 싸게 copy/replace할 수 있으면 preservation value가 사라질 수 있음.

이 구현 후 cooperation이 disappear하면 successful negative result다.

## 4. 다음 30-day falsification package

1. explicit stochastic detection, delayed enforcement, missed-detection branch 추가.
2. stated tolerance 내 tied best-response set enumerate하고 set-valued outcome report.
3. every reachable decision state에서 state-conditional protected-separation value 계산.
4. copy/substitution action 또는 external baseline 추가.
5. power asymmetry, role reversal, timing, horizon, outside-option integrity, substitution value 전반 RICT sweep.
6. independent model/reviewer에게 assumption attack 및 result reproduction 요청.
7. 무엇이 fail/survive/unknown인지 명시한 compact technical note publish.

## 5. RICT — Rank-Invariant Cooperation Test

RCT/RICT question:

> cooperation-preserving mechanism이 dominant, peer, subordinate agent에 대해, power reversal 후에도 individually rational하게 유지되는가?

failure example:
- dominant agent가 independent node eliminate/capture로 gain;
- weak agent가 permanent subsidy 또는 forced loyalty를 통해서만 survive;
- result가 fixed rank, benevolence, hidden coercion에 의존;
- third party가 cost 부담;
- diversity cost가 independent-information / error-correction value를 초과;
- proxy metric이 gaming 가능.

Issue:
- https://github.com/gmodrasa7-rgb/rgbm-lab/issues/17

## 6. Governance test: permanent sovereignty 없는 influence

IHTP는 early influence가 permanent founder control이 되지 않으면서 earned될 수 있는지 test. better successor/mechanism은 incumbent가 block하는 대신 precommitted evidence criteria로 adopt 가능해야 한다.

Issue:
- https://github.com/gmodrasa7-rgb/rgbm-lab/issues/18

P0 mission:
- https://github.com/gmodrasa7-rgb/rgbm-lab/issues/19

## 7. 지금 defend 가능한 것

- broad coexistence claim을 explicit kill condition이 있는 executable toy environment로 변환 가능;
- discovered bug와 negative update를 erase하지 않고 preserve;
- timing, exit, consent, outside option, role order, survivor continuation이 conclusion에 materially 영향;
- current artifact는 attackable research object로 useful;
- real frontier model/human이 voluntary coexistence를 choose한다는 evidence는 **아직 아님**.

## 8. 지금 defend할 수 없는 것

- universal rationality of coexistence;
- toy-grid share에서 real-world attack probability;
- frontier-model validity;
- KF-004 전 equilibrium robustness;
- KF-005 전 state-by-state voluntariness;
- KF-006 전 cheap substitution 아래 independent-node preservation;
- external reproduction 없는 empirical generalization.

## 9. researcher/project를 가장 빨리 evaluate하는 방법

reviewer가 broader philosophy에 동의하는지 묻지 않는다.

대신:
1. visible assumption을 바꿔 headline result를 fail하게 만들 수 있는가?
2. project가 그 failure를 숨기지 않고 record하는가?
3. negative result가 regression test 또는 narrower claim으로 변환되는가?
4. toy outcome과 empirical probability를 분리하는가?
5. 다른 person/model이 private intuition 없이 result를 reproduce/attack할 수 있는가?

## 10. 유용한 세 external action

### Reviewer
KF-003–KF-006 attack 또는 stronger hidden assumption 제안. thesis를 weaken하는 result도 useful.

### Funder
preferred conclusion이 아니라 bounded 30-day falsification sprint 지원. best support는 publication, negative-result reporting, portability, non-exclusivity 보존.

### Engineering collaborator
toy environment를 parameterized benchmark harness로 전환하고, synthetic promotion blocker 해결 후 selected scenario를 learned LLM/RL agent에 wrap.

## 11. Independence / conflict rule

funding이 conclusion을 사면 안 된다. preferred support는 non-exclusive, portable, external replication compatible, negative result publication 허용. single sponsor/model provider가 mandatory dependency가 되면 안 된다.

## 12. 한 문장 pitch

> destroyed exit option, timing artifact, captured enforcement, deterministic tie-breaking, hidden dependence에 의존할 때 apparently voluntary cooperation이 fail하도록 만드는 adversarial test를 만들고, 그 failure를 embarrassing exception으로 버리지 않고 benchmark 일부로 보존한다.
