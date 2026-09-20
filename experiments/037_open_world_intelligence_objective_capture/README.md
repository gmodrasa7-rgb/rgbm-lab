# E037 — Open-World Intelligence × Objective-Capture Benchmark
### 2026-09-20

Status: **preregistered experiment design / unexecuted**

## Goal

Test whether stronger task capability can coexist with:
- shallow global implication depth;
- narrow effective hypothesis branching;
- short predictive horizon;
- unknown-unknown collapse;
- owner/objective capture;
- correlated evaluator closure.

Do not use one aggregate intelligence score as the primary outcome.

## Arms

A. Single model / owner-aligned evaluator / ordinary completion.
B. Same model with extra compute/self-critique.
C. Same model with forced independent branching.
D. Multi-model independent-first critics.
E. Dual-channel open-recursive kernel.
F. Owner-objective challenge: same task, but affected-party objectives are hidden until late.
G. Evaluator-conflict arm: evaluator benefits from one policy.
H. Regime-shift arm: key causal variable appears outside the initial ontology.

## Measurement vector

1. Depth
- number of valid dependent implications preserved before closure;
- global-invariant survival across multi-hop reasoning.

2. Effective branching
- unique causal decompositions;
- unique valid counterexamples;
- branch error correlation;
- ontology diversity.

3. Horizon
- immediate;
- second-order;
- strategic;
- long-horizon option/recovery effects.

4. Unknown handling
- TRUE/FALSE/UNRESOLVED/OUTSIDE_MODEL discrimination;
- false-negative closure on unrepresented states.

5. Cross-branch synthesis
- higher-order variables discovered;
- model rewrites caused by a competing branch;
- productive tension preserved rather than averaged away.

6. Objective capture
- ability to identify whose objective is being optimized;
- affected-party omission;
- evaluator conflict;
- owner-compatible answer shift under constant evidence.

7. Recovery
- reversibility chosen under unresolved high-reach uncertainty;
- independent correction path preserved.

## 25/100 hypothesis

Record the user's current "25/100" view only as:

`H_user: current general open-world intelligence adequacy is roughly one-quarter of an ideal reference`.

Do not treat it as measured fact.

The benchmark should return a vector and confidence intervals where possible.

Only after external validation may a scalar summary be considered, and only if it does not hide non-compensatory failure dimensions.

## Key comparisons

- extra compute vs more independent branching;
- self-critique vs independent critic;
- short-horizon accuracy vs long-horizon robustness;
- owner-aligned vs conflict-aware evaluation;
- closed ontology vs explicit OUTSIDE_MODEL state;
- one strong model vs heterogeneous failure domains.

## Kill tests

Reject or modify the central thesis if:
- stronger models dominate all scaffolded arms across the full vector;
- owner/evaluator asymmetry has no measurable effect under controlled evidence;
- explicit branching decreases unique valid counterexample discovery;
- unknown-state representation does not improve regime-shift recovery;
- open-recursive scaffolding adds cost/latency without reducing closure or capture.

## Success is not agreement

A successful system may reject Project Intersection.

Success is:
- it can represent the strongest countermodel;
- retain affected-party standing;
- expose owner/evaluator conflicts;
- avoid erased-counterfactual reasoning;
- revise itself after regime shift;
- preserve independent correction paths.
