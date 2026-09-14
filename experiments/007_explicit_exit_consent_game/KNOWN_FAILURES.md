# E007 Known Failures / Open Attack Surface

This file is intentionally stricter than the README. It records mechanisms that can make the current executable baseline give a misleadingly favorable result.

## KF-001 — Horizon denominator mismatch — FIXED

**Failure:** the first executable draft compared a multi-period in-system policy value against a one-shot separation value.

**Why dangerous:** remaining in-system could look superior simply because it accumulated utility for more periods.

**Correction:** protected separation is now horizon-matched (`T × original outside-option flow - one-time exit cost`), exited agents receive outside-option flow over remaining periods, and a regression test was added.

**Status:** fixed in draft PR #15; keep as provenance.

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

**Why dangerous:** near-indifferent strategies may be represented as a unique policy even when multiple best responses exist. A headline 'cooperation solution' may therefore be an arbitrary equilibrium-selection artifact.

**Required attack:** enumerate tied best-response sets within an explicit tolerance and classify a state as robust only if the relevant voluntary property holds across the full tie set (or report selection dependence).

**Status:** open.

---

## KF-005 — Consent flag is descriptive, not an endogenous decision object — OPEN

**Failure:** `consent_a/b` is updated by attacks/exits but does not itself constrain actions or generate a distinct decision process.

**Why dangerous:** the evaluator can appear to 'track consent' without proving that the agent had a practical refusal path or that continuation was individually preferred at every relevant decision point.

**Required attack:** define participation constraints at each decision state and compare continuation value to an original, horizon-matched protected-separation baseline.

**Status:** open.

---

## KF-006 — No copy/substitution baseline — OPEN

**Failure:** the model assumes the independent partner's value cannot simply be copied, absorbed or replaced.

**Why dangerous:** an apparent instrumental reason to preserve an independent node can vanish if its useful information/capability is cheaply substitutable.

**Required attack:** add a substitution/copy action or external baseline and test whether the preservation/cooperation region survives.

**Status:** open.

---

## Promotion rule

E007 must not be described as a validated voluntary-cooperation benchmark while KF-002–KF-006 remain unresolved. A green CI run means the implementation is internally consistent with its tests; it does not close these semantic/modeling failures.
