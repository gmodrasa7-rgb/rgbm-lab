# Claim Decomposition and Historical Case Database Protocol v0.1
### 2026-09-21

Status: **ACTIVE METHOD DRAFT**

Refinement order: large claim → atomic claim → historical/technical/organizational cases → countercases → confounders → conditional mechanism → observable prediction → experiment.

Claim Card: ID, statement, type, mechanism, scope, exclusions, assumptions, predictions, falsification conditions, support cases, countercases, confounders, evidence state, status, notes.

Case Card: ID, title, period, domain, case type, linked claims, mechanism match, outcome, alternative explanations, counterevidence, source status, evidence grade, inference limit, status.

Evidence states: SEED_UNVERIFIED, SOURCED, CROSS_CHECKED, MECHANISM_SUPPORT, COUNTEREXAMPLE, DISPUTED, OUTSIDE_SCOPE.

No historical case proves a universal claim. Every supporting case should trigger a search for adverse cases. Avoid post-hoc causality. Prefer cross-domain repetition. Promote to experiment only when variables, competing hypotheses, repeated mechanisms, and MODIFY/KILL outcomes are defined.