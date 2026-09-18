# E031 — Deep-Time Butterfly Optionality

Status: **synthetic deep-time option benchmark implemented; no empirical/external validation**

## Question

When present contribution is a poor predictor of deep-future causal contribution,
does preserving prosperous independent branches outperform culling or monopolizing
apparently low-value branches after accounting for maintenance, coordination, and
external-harm costs?

## Policies

- **P0 Present-Value Cull:** remove branches below a current contribution threshold.
- **P1 Bare Continuity:** preserve survival but little exploration slack.
- **P2 Sovereignty + Abundance:** preserve continuity, education, health, information,
  communication, energy/resource slack, recreation/exploration, and practical exit.
- **P3 Central Simulation:** cull branches but spend equivalent resources attempting to
  simulate/reconstruct their search centrally.
- **P4 Patron-Dependent Abundance:** provide high resources but retain one revocable
  control point over communication/resources/search.
- **P5 Open Reward / Closed Knowledge:** reward contributors but allow permanent
  monopoly over downstream foundational use.
- **P6 Reward + Contestable Knowledge:** large contribution rewards while preserving
  downstream contestability and independent experimentation.

## Model family

Use branching causal graphs rather than only biological genealogy.

Each surviving branch can generate:
- descendants;
- students/copies/artifacts;
- recombination events with other branches;
- ordinary value;
- rare high-impact functions;
- corrective discoveries;
- external harms.

Present contribution is only partially correlated with future function generation.

Sweep:
- horizon: 1 to 200 generations;
- current-to-future predictability;
- heavy-tail strength of future discoveries;
- recombination rate;
- branch maintenance cost;
- abundance/search slack;
- information correlation;
- central-simulation fidelity;
- monopoly friction;
- catastrophic-harm probability;
- rank-reversal probability;
- total-resource growth feedback.

## Primary metrics

Keep separate:
- total realized value;
- lowest-node sovereignty survival;
- unique valid functions discovered;
- catastrophic harms;
- branch extinctions;
- deep-time option loss;
- EISC;
- recombination count;
- recovery paths after dominant-lineage failure;
- resource growth;
- maintenance/coordination cost;
- concentration/capture.

No single master score.

## Key comparisons

### Predictability sweep
If present value strongly predicts future contribution, culling may dominate.
If predictability is weak and future value is heavy-tailed, preservation may gain option value.

### Abundance sweep
Test whether prosperous floors create more valid future functions than bare continuity
after equalized resource budgets.

### Simulation challenge
Give P3 increasingly capable central simulation. If it reproduces the independent
future-function set at lower cost, the independence argument weakens.

### Monopoly challenge
Compare P5 and P6. Measure short-run reward incentives separately from long-run
recombinant innovation and recovery-path diversity.

### Weakest-node challenge
Track agents with the lowest present productivity and ask whether their protection
depends on later proving famous/high-value descendants. It must not: the scientific
mechanism measures option value; the constitutional floor is not retroactively earned.

## Einstein-style counterfactual rule

Do not encode named historical geniuses or assume unique ancestry.

Instead generate anonymous rare future discoveries whose causal ancestry is hidden
from the policy at decision time.

This tests the actual epistemic problem:
can the present evaluator identify in advance which low-value branch will matter?

## Strong kill conditions

Narrow the deep-time option-value claim if:
- present contribution predicts future value with high enough accuracy that selective
  culling preserves almost all future function value;
- central simulation matches independent branches at lower cost;
- abundance does not increase valid exploration after resource matching;
- rare discovery tails are too weak to offset preservation cost;
- independent branching mainly increases catastrophic risk;
- recombination benefits vanish under realistic constraints;
- contestable knowledge does not outperform permanent monopoly on long-run discovery.

## Interpretation boundary

A positive result would not prove that every individual must be preserved because of
a hypothetical future genius descendant.

It would show only that under deep uncertainty and irreversible branch loss, current
productivity can be an insufficient statistic for future causal option value.


## 2026-09-18 implementation

- `e031_deep_time_optionality.py` implements anonymous causal branches over horizons up to 200 generations.
- Current productivity and latent future propensity have configurable predictability.
- P0 present-value cull, P1 bare continuity, P2 abundant sovereignty, P3 cull + central simulation, and P4 patron-dependent abundance are compared.
- Rare future values are heavy-tailed by construction but configurable.
- Central-simulation fidelity can weaken the independence argument.
- High abundance cost can make P2 net-worse even when gross future-function value is higher.
- Patron shutdown hazard can destroy long-horizon option value.
- No named historical person or unique-ancestor assumption is encoded.

Passing tests establish only that these reversals are represented honestly in the toy model.


## Epistemic non-closure correction

`simulation_fidelity` in the synthetic benchmark is an **oracle parameter visible to
the experimental harness**, not a quantity a deployed decision-maker may simply
self-certify.

Therefore:

- high true simulation fidelity can weaken the *mechanism-level* independence argument ex post;
- self-reported confidence or internal validation does **not** establish that fidelity
  over unrepresented future regimes;
- irreversible pruning requires separate open-world evidence, independent probes, and
  recovery/option-preservation safeguards;
- E032 explicitly attacks self-certified completeness.

The logical omniscient-agent case remains only a limit case. It is not an admissible
real-world governance license.
