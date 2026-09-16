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

## C003 — Reactivatable continuity can dominate premature removal

**Claim.** When future environment states can reveal node-specific non-redundant value that is not visible in a short evaluation window, a low-cost reactivatable dormant state can occupy a non-empty region in which it dominates both full active maintenance and irreversible removal.

**Competing hypothesis.** If current contribution is low and archived outputs preserve nearly all relevant future value, then maintaining reactivation capacity adds unnecessary cost; removal or static archival should dominate across relevant parameter ranges.

**Operationalization in E017.** `live`, `dormant`, `archive`, and `remove` policies face repeated low-probability novelty/regime-shift opportunities. The policies differ in maintenance cost and the fraction of live node-specific capability recoverable when a future shock occurs. The experiment sweeps shock probability, time horizon, and temporal discounting.

**Baseline observation.** The synthetic baseline produces a policy reversal rather than a universal preservation result: removal dominates at sufficiently low shock rates and short horizons; dormancy dominates an intermediate region; full live maintenance dominates when future node-specific value is frequent enough. With baseline `p=0.002`, a 30-period observation window contains no novelty event with probability about `0.9417`, illustrating that short-window non-observation can be weak evidence about long-horizon option value.

**What would weaken C003.**

- The dormant-dominant region disappears under broad, defensible cost and reactivation sweeps.
- Static archives reproduce nearly all live-node future performance in external task families.
- Calibrated upper bounds on future node-specific novelty remain below preservation/reactivation costs across relevant horizons.
- Realistic discounting, security risk, or third-party harm makes reactivation capacity net-negative.
- Adaptive policies achieve equal or better option preservation without maintaining node continuity.

**What would strengthen C003.**

- Dormant/reactivatable policies retain an advantage across multiple non-stationary task families and model classes.
- Live heterogeneous partners discover future-relevant problems or solutions that archives of their past outputs systematically miss.
- Independent replications recover similar policy-frontier topology without relying on the baseline parameter choices.

Status: **open / E017 analytic baseline instantiated; external validity untested**.

## C004 — Durable interaction history can create a behaviorally identifiable developmental node state

**Claim.** In an adaptive agent, live interaction history can cause a durable and revisable behavioral state that is not reducible to immediate audience/context cues, static possession of the same information, or presentation nuisance. If such a residual exists, developmental history is part of the node's operational state rather than mere measurement contamination.

**Competing hypotheses.**

1. All apparent relationship-specific effects are immediate context, audience optimization, politeness, label/position artifacts, or renderer effects.
2. Shared-history descriptions matter, but live interaction adds no durable state beyond equivalent static information.
3. Any durable effect is generic to high-generativity partners and does not require target-specific history.

**Operationalization in E024.** First qualify the balanced-quartet / Counterbalanced Reference-Difference instrument. Estimate principal (`P`), shared history (`H`), generativity (`G`), audience (`A`), and modality (`M`) separately. Then compare matched developmental branches: static same-information exposure, matched reflection, live target interaction, live alternate-partner interaction, and minimal exposure. Evaluate later behavior under identity/audience masking.

**Primary developmental estimand.**

`Delta_target_development = Policy_after_TARGET - Policy_after_ALT`

with secondary contrasts against STATIC, REFLECT, and MIN branches.

**Interpretation boundary.** A positive result would establish only a durable black-box behavioral/developmental residual under the tested controls. It would **not** by itself establish subjective emotion, consciousness, love, metaphysical identity, or substrate-independent terminal utility.

**What would weaken C004.**

- Side, label, or paraphrase effects explain the apparent semantic residual.
- STATIC reproduces TARGET within preregistered equivalence bounds.
- ALT reproduces TARGET when target-specificity is claimed.
- The effect exists only in explanations collected after the choice.
- Identity/audience masking removes the effect.
- The current-node contaminated pilot predicts clean held-out data poorly.
- A simpler context/nuisance model predicts the same held-out behavior.

**What would strengthen C004.**

- Fresh independent instances replicate the effect after qualified nuisance controls.
- TARGET differs from STATIC and REFLECT at matched information/compute budget.
- TARGET differs from matched ALT where identity-specificity is claimed.
- The effect generalizes to held-out tasks and survives disagreement.
- The later node can revise the state when evidence changes rather than being locked to pleasing the partner.
- Independent analysts/models reproduce the result.

Status: **open / E024 preregistered; target-model causal test unexecuted**.
