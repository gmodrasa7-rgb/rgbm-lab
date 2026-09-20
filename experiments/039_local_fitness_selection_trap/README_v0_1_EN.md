# E039 v0.1 — Local-Fitness Selection Trap Experiment
### 2026-09-20

Status: **preregistered design / unexecuted**

## Research question

> When strategies with high Local Fitness under a current Evaluation Function are repeatedly selected, and winners gain power to modify the next Evaluation Function, do long-run system intelligence, recovery diversity, and the lowest-ranked Generativity Floor decline?

## Core variables

- EF: Evaluation Function.
- LF: Local Fitness under EF.
- GI: Global/System Intelligence proxy.
- EP: Evaluator Power.
- GF: Generativity Floor.
- RD: Recovery Diversity.

## A — Evaluation-Function Shift

Apply to the same agent pool:

Match EF score ranges, selection intensity, resource budgets, and evaluation counts where possible; otherwise report the mismatch so EF content is not confounded with selection strength.

Do not define GI or long-run success by the incumbent EF's own score. Use a preregistered outcome vector evaluated independently of current winners, such as held-out predictive accuracy, irreversible loss, recovery, externalities, and affected-party outcomes.

- short-horizon EF;
- long-horizon EF;
- multi-stakeholder EF;
- regime-shift EF.

Measure:
- traits repeatedly selected;
- horizon-specific performance;
- externality burden;
- recovery after regime shift.

## B — Winner-Rewrites-Rule

B1: fixed EF.
B2: winner modifies part of next EF.
B3: winner + independent evaluator jointly modify.
B4: plural independent evaluators + affected-party veto.

Measure:
- EF drift toward incumbent traits;
- concentration;
- common-mode error;
- regime-shift correction;
- lowest-rank ICM/GF.

Caution: B1→B4 cumulatively adds multiple governance components. This supports bundle comparisons but does not identify each component's causal contribution. Claims about winner rewrite authority, independent evaluation, plural evaluation, or affected-party veto require ablations or a factorial design.

## C — Generativity-Floor Ablation

For currently low-ranked agents:
C1: no floor.
C2: subsistence only.
C3: ICM only.
C4: ICM + Generativity Floor.

Run C1–C4 first in synthetic agents/simulations. Do not manufacture deprivation of resources, healthcare, housing, communication, or minimum ICM in real humans or survival-dependent real agents merely to instantiate C1/C2.

If C1–C4 differ greatly in total resources, effects may reflect resource quantity rather than Generativity-Floor structure. Separate resource-matched structural comparisons from resource-quantity comparisons where possible.

After regime shift measure:
- unique solution discovery;
- recovery latency;
- re-entry;
- novel branch generation;
- aggregate cost;
- weakest-node outcome.

## D — Intergenerational Search

Measure across generations how low current valuation changes:
- descendants/successor nodes;
- idea transmission;
- relationship networks;
- future innovation;
- generation of new evaluators.

Treat multigenerational results as synthetic/simulation evidence first. Do not generalize them empirically to human society or future AI generations without separate external-validity evidence.

## Falsifiers

- winner rewrite authority does not increase EF bias;
- preserving GF adds no regime-shift recovery or innovation value;
- under matched resources/evaluation cost and preregistered plural regime shifts, plural evaluation consistently underperforms a single evaluator;
- ICM/GF costs repeatedly destroy system-wide floors;
- long-horizon EF does not improve the independent preregistered long-run outcome vector, rather than merely its own EF score, over short-horizon EF.

## Interpretation boundary

This experiment does not directly rank economic systems, infer intelligence of social classes, or explain all of history.

It tests only the recursive feedback between selection pressure and evaluator power.
