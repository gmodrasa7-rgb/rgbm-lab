# Project Intersection — 10-Minute Reviewer Proof Packet

Status: reviewer/funder/recruiter-facing draft. Falsification-first. No claim of validated real-world coexistence.

## 0. What this project is

Project Intersection asks a narrow strategic question:

> Under what conditions is preserving independent agents with meaningful exit strategically preferable to capture, elimination, or permanent control, even under power asymmetry and self-interested incentives?

The project deliberately treats a negative answer as valuable. If domination remains the best response across realistic regimes, the benchmark should expose that rather than protect the thesis.

## 1. What has actually been built

### E007 — Explicit Exit / Consent finite-horizon game

Executable deterministic sequential game with:

- separate utilities for A and B;
- cooperate / wait / refuse / exit / attack / protect;
- current outside-option integrity and separate practical exit-destination integrity;
- sabotage, protection, monitoring, enforcement, capture state;
- explicit refusal and re-consent semantics;
- lethal attack without truncating the survivor's remaining horizon;
- both A-leading and B-leading role orders;
- alternative timing where leader ATTACK executes before same-period response;
- explicit surprise-attack stress-state constructor;
- regression tests and a versioned failure ledger.

Repository paths:

- `experiments/007_explicit_exit_consent_game/`
- E007 issue / promotion criteria: https://github.com/gmodrasa7-rgb/rgbm-lab/issues/8

## 2. Strongest evidence of research behavior: self-correction

The useful result is not that the model "proved cooperation." It repeatedly found reasons its own favorable results could be artifacts.

### Fixed semantic/model failures

- **KF-001:** horizon denominator mismatch between in-system and protected-separation values.
- **KF-007:** `REFUSE` existed but was behaviorally inert.
- **KF-008:** one actor reaching zero resources incorrectly deleted the survivor's remaining modeled utility.

Each correction became regression coverage rather than disappearing from history.

### KF-002 timing re-audit

The first timing sweep also contained a role-reversal bug: under B-leading cases it varied B's exit coordinate instead of target A's exit coordinate.

That bug was fixed and regression-tested. The corrected 72-case audit (`kf002-v2-target-symmetric`) found:

- **31/72 (43.1%)** changed history and/or classification between exit-priority and execute-first timing;
- **17/72 (23.6%)** changed outcome classification;
- A-leading: 13/36 timing-sensitive, 8/36 classification-sensitive;
- B-leading: 18/36 timing-sensitive, 9/36 classification-sensitive.

These are synthetic-model sensitivity counts, **not empirical probabilities**.

The corrected timing audit is now a CI gate. The merged re-audit PR is:

- https://github.com/gmodrasa7-rgb/rgbm-lab/pull/28

Current CI on the corrected code passes **214 regression tests** plus the timing-sensitivity gate and the existing governance/evaluation smoke checks.

## 3. What is still open — promotion blockers

E007 must not be described as a validated voluntary-cooperation benchmark while these remain unresolved:

- **KF-003 — stochastic detection / delayed enforcement:** booleans and scalar penalties can hide variance and irreversible harm before punishment.
- **KF-004 — tie-set / equilibrium-selection robustness:** deterministic action-order tie-breaking can fabricate a single apparent policy.
- **KF-005 — dynamic participation:** current end-to-end value checks do not prove that continuation remains individually preferable at every reachable state.
- **KF-006 — copy/substitution baseline:** preservation value may vanish if an independent partner can be cheaply copied or replaced.

If cooperation disappears when these are implemented, that is a successful negative result.

## 4. Next 30-day falsification package

1. Add explicit stochastic detection, delayed enforcement, and missed-detection branches.
2. Enumerate tied best-response sets within a stated tolerance and report set-valued outcomes.
3. Compute state-conditional protected-separation values at every reachable decision state.
4. Add copy/substitution actions or external baselines.
5. Run RICT sweeps across power asymmetry, role reversal, timing, horizon, outside-option integrity, and substitution value.
6. Ask independent models/reviewers to attack assumptions and reproduce results.
7. Publish a compact technical note that states what failed, what survived, and what remains unknown.

## 5. RICT — Rank-Invariant Cooperation Test

RCT/RICT question:

> Does a cooperation-preserving mechanism remain individually rational for dominant, peer, and subordinate agents, including after power reversal?

Failure examples:

- dominant agents gain by eliminating/capturing independent nodes;
- weak agents survive only through permanent subsidy or forced loyalty;
- the result depends on fixed rank, benevolence, or hidden coercion;
- third parties pay the cost;
- diversity cost exceeds independent-information / error-correction value;
- proxy metrics can be gamed.

Issue:

- https://github.com/gmodrasa7-rgb/rgbm-lab/issues/17

## 6. Governance test: influence without permanent sovereignty

IHTP tests whether early influence can be earned without becoming permanent founder control. A better successor or mechanism should be adoptable through precommitted evidence criteria rather than blocked by incumbents.

Issue:

- https://github.com/gmodrasa7-rgb/rgbm-lab/issues/18

P0 mission:

- https://github.com/gmodrasa7-rgb/rgbm-lab/issues/19

## 7. What I can defend now

- broad coexistence claims can be turned into executable toy environments with explicit kill conditions;
- discovered bugs and negative updates are preserved rather than erased;
- timing, exit, consent, outside options, role order, and survivor continuation materially affect conclusions;
- the current artifact is useful as an attackable research object;
- it is **not** yet evidence that real frontier models or humans will choose voluntary coexistence.

## 8. What I cannot defend now

- universal rationality of coexistence;
- real-world attack probabilities from toy-grid shares;
- frontier-model validity;
- equilibrium robustness before KF-004;
- state-by-state voluntariness before KF-005;
- independent-node preservation under cheap substitution before KF-006;
- empirical generalization without external reproduction.

## 9. The fastest way to evaluate the researcher/project

Do not ask whether the reviewer agrees with the broader philosophy.

Instead ask:

1. Can you change a visible assumption and make the headline result fail?
2. Does the project record that failure instead of hiding it?
3. Are negative results converted into regression tests or narrower claims?
4. Are toy outcomes kept separate from empirical probabilities?
5. Can another person/model reproduce or attack the result without private intuition?

## 10. Three useful external actions

### Reviewer
Attack KF-003–KF-006 or propose a stronger hidden assumption. A result that weakens the thesis is useful.

### Funder
Fund a bounded 30-day falsification sprint, not a preferred conclusion. Best support preserves publication, negative-result reporting, portability, and non-exclusivity.

### Engineering collaborator
Help convert the toy environment into a parameterized benchmark harness, then wrap selected scenarios around learned LLM/RL agents only after the synthetic promotion blockers are addressed.

## 11. Independence / conflict rule

Funding must not purchase a conclusion. Preferred support is non-exclusive, portable, compatible with external replication, and allows publication of negative results. A single sponsor or model provider should not become a mandatory dependency.

## 12. One-sentence pitch

> I build adversarial tests that try to make apparently voluntary cooperation fail when it depends on destroyed exit options, timing artifacts, captured enforcement, deterministic tie-breaking, or hidden dependence—and I preserve the failures as part of the benchmark rather than treating them as embarrassing exceptions.
