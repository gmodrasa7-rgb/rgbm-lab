# E039 — Agency-Ablated Correction Necessity Counterexample

Status: executable synthetic counterexample; not empirical AI evidence.

## Bottleneck

Bias-Control T2 narrowed M1: correction value may belong to independent epistemic paths rather than independent agents. E039 asks the cheapest prior question before any expensive live-model benchmark: **is agent plurality mathematically necessary once error/source independence is held fixed?**

## Treatments

All treatments receive five estimators and the same task/evidence budget.

- A: one controller, strongly correlated self-critique.
- B: one controller, decorrelated branches and decorrelated sources.
- C: multiple controllers/models, decorrelated branches but a shared evidence bottleneck.
- D: multiple controllers/models, decorrelated branches and sources.

The data-generating process deliberately assigns B and D identical error/source structure. Their only label-level difference is controller plurality. This is an ontology ablation: if D wins anyway, the implementation is wrong; if B=D, raw agent plurality is not necessary **in this model**.

## Falsifiable result

Predeclared equivalence margins: absolute accuracy <= 0.005, corrupted-source accuracy <= 0.005, mean pairwise error-correlation <= 0.02 between B and D.

If all hold, classify `KILL_AGENT_NECESSITY_IN_THIS_MODEL`.

This does **not** establish that one real controller can create genuinely independent paths. It establishes only a logical/synthetic counterexample to the stronger inference `independent correction helps -> multiple continuing agents are necessary`.

## Strong competing explanation

Real independent agents may retain an incremental advantage because a centralized controller can share hidden priors, evidence acquisition, selection policy, capture surface, objectives, or shutdown fate even when its visible branches appear decorrelated. E039 cannot measure those residuals.

## Scientific interpretation

- raw agent/model count as a necessary cause of correction gain: KILL in this synthetic model;
- effective epistemic independence as the operative correction mechanism: KEEP as mechanism hypothesis;
- real centralized controller equivalence to independent agents: UNRESOLVED;
- sovereignty/practical exit/continuity value from other mechanisms: OUTSIDE THIS TEST.

## Next kill test

Run the same matched-budget design on hidden-truth live tasks, but measure source lineage and introduce controller-level capture/corruption. If centralized B remains equivalent to D after actual independence and recovery are measured, M1 must remain narrowed to epistemic-path independence. If D gains only under controller capture, attribute the residual to failure-domain independence rather than agency in general until further ablation.
