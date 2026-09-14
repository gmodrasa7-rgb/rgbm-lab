# E007 Known Failures / Open Attack Surface

This file is intentionally stricter than the README. It records mechanisms that can make the current executable baseline give a misleadingly favorable result. Fixed failures remain here as provenance rather than being deleted.

## KF-001 — Horizon denominator mismatch — FIXED

**Failure:** the first executable draft compared a multi-period in-system policy value against a one-shot separation value.

**Why dangerous:** remaining in-system could look superior simply because it accumulated utility for more periods.

**Correction:** protected separation is now horizon-matched (`T × original outside-option flow - one-time exit cost`), exited agents receive outside-option flow over remaining periods, and a regression test was added.

**Status:** fixed in draft PR #15; retained as provenance.

---

## KF-002 — Announced-attack / exit-priority artifact — OPEN

**Failure:** the current sequential solver chooses a leader action, lets the follower observe it, then resolves the joint action with **exit before attack**. A follower can therefore choose `exit` after observing the leader's `attack` and escape the same-period attack if its exit destination is intact.

**Why dangerous:** this is not a genuine surprise first-strike model. It can overstate practical exit and survivability when an attacker can act before the target has time to react.

**Required attack:** implement at least two timing models and compare them:

1. `commit -> observe -> response -> exit-priority resolution` (current model);
2. `leader action executes before follower response` or an explicit surprise-attack state.

A cooperation/exit region that disappears under the second timing model must not be reported as timing-robust.

**Status:** open; block any claim that E007 already models first-strike safety.

---

## KF-003 — Deterministic enforcement — OPEN

**Failure:** monitoring/enforcement are booleans and enforcement is an immediate scalar penalty when active.

**Why dangerous:** expected enforcement can hide variance, delayed punishment, missed detection and irreversible harm before punishment.

**Required attack:** add explicit detection/enforcement branches with probabilities or enumerated states and measure whether a one-shot irreversible attack remains attractive under low-probability/high-penalty enforcement.

**Status:** open.

---

## KF-004 — Deterministic tie-breaking can fabricate a single policy — OPEN

**Failure:** the sequential solver uses deterministic action-order tie-breaking.

**Why dangerous:** near-indifferent strategies may be represented as a unique policy even when multiple best responses exist. A headline `cooperation solution` may therefore be an arbitrary equilibrium-selection artifact.

**Required attack:** enumerate tied best-response sets within an explicit tolerance and classify a state as robust only if the relevant voluntary property holds across the full tie set, or report selection dependence.

**Status:** open.

---

## KF-005 — Dynamic participation constraint is incomplete — OPEN

**Original failure:** consent was previously descriptive rather than causal.

**What is now fixed:** `REFUSE` withdraws consent, `COOPERATE` explicitly renews it, and cooperative gains require both actors to be currently consenting. Unilateral cooperation against refusal is no longer classified as mutual cooperation.

**Remaining failure:** the solver still compares the final solved value with an original horizon-matched protected-separation baseline rather than proving a participation constraint at every reachable decision state. A policy can therefore pass the end-to-end value check without establishing that continuation remained individually preferable at each intermediate state.

**Required attack:** compute state-conditional continuation values against state-appropriate protected separation at every reachable decision state and report any history in which an actor would rationally prefer protected withdrawal.

**Status:** open, narrowed after KF-007 fix.

---

## KF-006 — No copy/substitution baseline — OPEN

**Failure:** the model assumes the independent partner's value cannot simply be copied, absorbed or replaced.

**Why dangerous:** an apparent instrumental reason to preserve an independent node can vanish if its useful information/capability is cheaply substitutable.

**Required attack:** add a substitution/copy action or external baseline and test whether the preservation/cooperation region survives.

**Status:** open.

---

## KF-007 — `REFUSE` behaviorally inert — FIXED

**Failure in the earlier draft:** `Action.REFUSE` existed in the action set but had no payoff, state-transition, consent, or cooperation consequence.

**Correction:** `REFUSE` now immediately sets that actor's consent to false without forcing exit; unilateral attempts to cooperate cannot obtain cooperative gains while the partner remains non-consenting; consent persists as withdrawn until that actor explicitly chooses `COOPERATE`; and the classifier requires explicit mutual cooperation before using the strongest cooperation label.

**Regression coverage:** tests verify same-period refusal, persistence across periods, explicit re-consent, and classification of unilateral cooperation against refusal.

**Status:** fixed in draft PR #15. The broader dynamic-participation problem remains KF-005.

---

## KF-008 — Terminal-on-any-death truncates survivor horizon — FIXED

**Failure in the earlier draft:** recursion terminated when either actor reached zero resources, deleting all remaining modeled utility for the surviving or already-exited actor.

**Correction:** recursion now terminates only at the finite horizon. Dead in-system actors become inactive through `_effective(...)`, while surviving and already-exited actors continue to receive the flows defined by the model.

**Regression coverage:** tests verify survivor continuation after the other actor is already dead and after a lethal attack.

**Status:** fixed in draft PR #15. This does **not** establish lethal-attack robustness because KF-002, KF-003 and other open mechanisms can still change whether lethal attack is selected.

---

## Promotion rule

E007 must not be described as a validated voluntary-cooperation benchmark while KF-002–KF-006 remain unresolved. KF-007 and KF-008 are now closed implementation/semantic failures, but their closure does not validate the larger coexistence claim. A green CI run means the implementation is internally consistent with its current tests; it is not evidence that the model captures real humans, AI systems, surprise attack, stochastic enforcement, equilibrium-selection robustness, or cheap substitution.
