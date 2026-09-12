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

## C003 — State and schedule can change conditional participation

**Claim.** Within a specified task and response model, allowing participants to
change task order as burden and rank change can yield a feasible optional
agreement where a fixed simultaneous plan fails. This is an existential model
claim, not a universal persuasion or survival claim.

**Competing hypotheses.** Gains come entirely from giving the search a larger
menu; any one sequential order suffices; rank alone explains the effect; waiting
costs and delayed protection erase the apparent benefit.

**Operationalization in E005.** Four states encode who is strong and who is
currently burdened. Independent benefit and temptation parameters replace fixed
personality labels. Compare simultaneous-only, constant-mode, rank-only,
burden-only, and fully contingent policies. Check each participant in all states.
Use individual utility rescaling and relabeling tests; do not rank candidates by
interpersonal sums. Reuse E004's finite resource gates separately from utility.

**Failure conditions.** No incremental feasible cases beyond restricted menus;
effect vanishes under resource/delay costs; benefit requires inaccessible state
information or an unverified protected baseline; feasible proposals are never
adopted by independent actors. Infeasibility in the limited menu is not proof
that no other agreement exists.

**Status.** Open / synthetic stationary-policy implementation. The design goal
of autonomy and survival is not derived from the payoff equations. See E005 for
counts, counterexamples and limitations. Joint discovery and embodied continuity
remain separate unimplemented hypotheses in the integration draft.
