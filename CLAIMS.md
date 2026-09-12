# Falsifiable Claims Register

> **Interpretation correction (2026-09-12):** E002 reports fixed-policy classifier pass rates, NOT probabilities of voluntary agreement or survival. Survival/exit under its coexist policy are assumed, and agents do not choose or learn. C002 is a proposed classification, not an empirically established universal law. See [audit](experiments/003_rank_robust_incentives/E002_AUDIT.md). [E003](experiments/003_rank_robust_incentives/README.md) now tests conditional participation and deviation incentives in both ranks; safe separation remains an explicit unproved assumption.

This file tracks claims that RGBM Lab is willing to lose.

## C001 — Independent-node option value

**Claim.** A self-interested focal agent can rationally preserve another autonomous agent when the second agent supplies sufficiently non-redundant information or capability whose long-horizon option value exceeds maintenance, coordination, and resource-capture benefits.

**Competing hypothesis.** If the focal agent can absorb the other agent's useful resources with little loss, independent preservation is unnecessary and removal/absorption weakly dominates.

**Operationalization in E001.** Two agents estimate the same changing latent state from noisy signals. Signal-error correlation `rho` measures redundancy. Retaining B sometimes provides an independent signal but costs maintenance. Removing B improves A's own precision by a fixed resource-capture gain but permanently eliminates B's independent signal.

**Predicted reversal.** With the baseline parameters, retention should outperform removal for low `rho` and lose for high `rho`; the analytic break-even point is approximately `rho = 0.5111`.

**What would weaken C001.**

- Retention fails even when B provides highly independent, accurate information at low maintenance cost.
- Apparent retention benefits disappear when comparisons use paired randomness or stronger baselines.
- Small changes in arbitrary modeling choices erase the reversal rather than move its boundary.
- A removal policy that preserves equivalent independent information dominates retention across the same parameter space.

**What would strengthen C001.**

- The same qualitative boundary appears across different task families, learning rules, and model classes.
- Independent replications recover similar break-even surfaces.
- The effect persists when B can defect, deceive, or strategically withhold information.

Status: **open / minimally instantiated**.

## C002 — Voluntary coexistence is conjunctive, not aggregate

**Claim.** Coexistence between heterogeneous agents is voluntary only when every participating agent (1) survives, (2) retains meaningful autonomy and practical exit, and (3) receives at least its outside-option value. Increased aggregate utility or joint physical survival is insufficient.

**Competing hypothesis.** Aggregate welfare plus continued existence is an adequate proxy; separate autonomy, exit, and individual-rationality constraints add no decision-relevant information.

**Operationalization in E002.** Power reverses stochastically between A and B. B may be cooperative, selfish, indifferent, hostile, or deceptive. Coexistence, domination, and elimination policies are compared with paired seeds. A separate label detects high-aggregate outcomes that fail an individual constraint.

**Baseline reversal.** Cooperative and selfish types admit broad voluntary-coexistence regions. Indifferent types sit near the outside-option boundary. Persistent hostile and deceptive types fail under the baseline safeguard policy. Domination can keep both alive with positive aggregate utility while destroying autonomy and exit, so it is rejected as fake coexistence.

**What would weaken C002.**

- Autonomy and exit constraints never change a policy ranking outside hand-picked payoffs.
- Reasonable operational definitions of coercion and outside options yield incompatible classifications.
- Learned agents consistently abandon safeguards without increasing long-run ruin or lock-in.
- Symmetric or adversarial replications erase all feasible coexistence regions.

**What would strengthen C002.**

- The classification remains informative under payoff sweeps and alternative rights measures.
- Independent learning agents discover reversible safeguards without being rewarded for the label.
- The same distinction predicts real cases where aggregate gains conceal lock-in or functional disappearance.

Status: **open / baseline instantiated; hostile/deceptive boundary unresolved**.

## C003 — Deterrence requires a reversible safe path

**Claim.** In mixed-motive interactions, increasing the cost of irreversible removal can reduce removal while simultaneously increasing unsafe/coercive coexistence unless participants also have a credible, sufficiently low-cost reversible method for reducing threat while preserving meaningful outside options.

**Competing hypothesis.** Making irreversible removal sufficiently costly monotonically improves relevant coexistence outcomes; a separate reversible containment/separation path adds little or no value.

**Operationalization in E005.** The focal actor chooses `free`, `bounded`, or `remove` using self-interested utility with no rights bonus. A separate Mutual Option Space (MOS) audit classifies free/bounded outcomes by toy threat and autonomy floors. Three regimes compare baseline incentives, an ex-post verifiable consequence on removal, and the same consequence plus cheaper/more effective reversible containment.

**Baseline counterexample.** In the deterministic synthetic sweep, adding the verified consequence reduced removal but increased chosen coexistence states rejected by the separate MOS audit. Pairing verification with improved reversible containment increased MOS-admissible chosen coexistence and reduced the bad-lock-in classification. These sweep fractions are model frequencies, not real-world probabilities.

**What would weaken C003.**

- Under learned strategic agents, removal deterrence alone consistently improves survival, autonomy, exit and risk measures without increasing lock-in.
- The E005 effect disappears under broad alternative threat/autonomy definitions rather than merely moving its boundary.
- Reversible containment mainly creates new abuse/capture channels whose expected harm exceeds the benefit of avoiding irreversible removal.
- Credible free exit alone dominates containment in the same environments.

**What would strengthen C003.**

- The same qualitative counterexample appears in repeated games, MARL, bargaining simulations and real institutional analogues.
- Endogenous investment produces stable demand for verifiable low-cost separation/containment rather than escalating punishment.
- The effect persists under false accusations, collusion, Sybils, mechanism capture and strategic metric gaming.

Status: **open / synthetic E005 counterexample instantiated; mechanism not validated**.


## C004 — MOS requires adversarially robust evidence over time

**Claim.** When participants can strategically influence an option-space audit, self-report or predictable point-in-time inspection cannot establish MOS admissibility. A useful mechanism requires independently generated evidence, unpredictable action-based challenges, continued post-commit verification, and an executable recovery path; it must publish false-accept, false-reject, detection-delay, and recovery-failure bounds.

**Competing hypothesis.** A sufficiently detailed static checklist of option, exit, threat, consent, and rollback fields reliably distinguishes voluntary safe coexistence even when evaluated actors know the metric.

**Operationalization in E006.** The experiment separates measured state from realized state and lets deceptive providers inflate observed exit/options, suppress observed threat, and delay degradation until after acceptance. Declaration, announced audit, random challenge, and lifecycle guard regimes are compared.

**Baseline counterexample.** Provider declarations and predictable audits retained high false-accept and durable-lock-in rates in the hostile synthetic distribution. Random challenges helped; post-commit monitoring plus executable rollback helped further, but increased false rejection. These are model frequencies, not empirical probabilities.

**What would weaken C004.**

- Static audits stay calibrated against adaptive adversaries with equal evidence budgets.
- Lifecycle monitoring adds no benefit after controlling for evidence independence.
- Recovery paths cause more irreversible harm than the lock-in they prevent.
- Independent replications do not reproduce the qualitative ordering.

Status: **open / synthetic E006 counterexample instantiated; real evidence system not validated**.
