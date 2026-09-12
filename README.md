# RGBM Lab

> **Interpretation correction (2026-09-12):** E002 reports fixed-policy classifier pass rates, NOT probabilities of voluntary agreement or survival. Survival/exit under its coexist policy are assumed, and agents do not choose or learn. C002 is a proposed classification, not an empirically established universal law. See [audit](experiments/003_rank_robust_incentives/E002_AUDIT.md). [E003](experiments/003_rank_robust_incentives/README.md) now tests conditional participation and deviation incentives in both ranks; safe separation remains an explicit unproved assumption.

RGBM Lab is a falsification-first research repository for testing claims about long-horizon coexistence, independent intelligence, option value, irreversible action, and adaptive cooperation.

The goal is **not** to prove that compassion or coexistence is morally correct. The goal is to identify conditions under which preserving and interacting with independent agents is instrumentally rational — or not — for agents with different objectives under uncertainty.

The current formal direction is summarized in [THEORY.md](THEORY.md): treat existence/continuity, operational power, practical option space, exit, individual utility, threat, and independent resources as separate variables rather than compressing them into a single “coexistence” score.

## Core rule

Every important claim should be paired with:

1. an operational definition,
2. a competing hypothesis,
3. measurable outcomes,
4. explicit failure conditions,
5. parameter ranges where the claim reverses,
6. enough detail for another model or person to reproduce the test.

A result that says **“RGBM fails here” is useful data**.

## Success criterion

RGBM does not count aggregate welfare, physical survival, or preservation by confinement as coexistence. A candidate intersection must preserve each affected agent's survival, meaningful autonomy, practical exit, and individual incentive to participate. Silence and inability to leave are not consent.

## Research tracks

- **Independent-node option value** — when does another autonomous agent create future value that exceeds the value of absorbing its resources?
- **Power reversal and voluntary coexistence** — can strong, weak, selfish, indifferent, hostile, and deceptive agents retain a voluntary intersection when power changes hands?
- **Irreversibility under uncertainty** — when is delaying an irreversible action rational because information or capabilities may arrive later?
- **Mutual option space** — separate each participant's practical future options from raw operational power; test safe reversible restriction without mislabeling domination as coexistence.
- **Diversity vs convergence** — distinguish useful non-redundancy from diversity that only adds noise, conflict, or danger.
- **Depth vs short-term reward** — test when shallow reward optimization increases long-horizon regret or ruin risk.
- **Data fixation** — test whether closed or highly correlated systems lose adaptive performance because their search trajectories become redundant.
- **Substrate convergence** — long-horizon speculative work on biological/synthetic embodiment, kept separate from claims that can currently be tested.

## Experiments

### E001 — Independent-node option value

Can a purely self-interested focal agent rationally retain an independent node because the node provides option value under uncertainty?

At baseline, `ΔU = U(retain) - U(remove) = 0.23 - 0.45ρ`, giving a predicted break-even correlation near `ρ = 0.5111`.

### E002 — Voluntary coexistence under power reversal

Can heterogeneous agents coexist when power changes hands, without mislabeling subordination, lost exit, or elimination as coexistence?

The baseline separates voluntary coexistence from aggregate utility and exposes current failure regions for persistent hostile and deceptive agents.

### E003 — Rank-robust incentive compatibility

A minimal exact repeated-game calculation tests participation and one-step deviation incentives for both strong and weak ranks. It explicitly does **not** prove physical survival or arbitrary-rank safety. With no monitoring, short horizons, zero surplus, or very large deviation gains, the mechanism fails as expected.

### E004 — Execution and survival audit

Adds execution-path realism to E003: detection, evasion, execution, confirmation, delay, first-event loss, independent exit resources, outside-option damage, false-report harm, and continuity checks. It demonstrates cases where E003-style incentive conditions pass while the new survival/exit audit rejects the configuration.

### E005 — Mutual Option Space and reversible containment

Separates the focal actor's self-interested action choice from a distinct coexistence/admissibility audit. In the synthetic sweep, penalizing irreversible removal alone reduced removal but increased unsafe/nonvoluntary lock-in classifications. Pairing verified consequences with cheaper/more effective reversible threat management produced substantially more MOS-admissible chosen coexistence in the toy model.

This is the basis for candidate claim C003: **deterrence needs a credible reversible safe path**. It remains an open hypothesis, not a real-world probability estimate or universal theorem.

These are model tests, not claims that real AI systems or humans will behave identically. Their purpose is to expose boundary conditions for stronger adversarial experiments.

See [CLAIMS.md](CLAIMS.md) for the claims register and [THEORY.md](THEORY.md) for the current formal draft and adversarial roadmap.


### E006 — Goodhart attacks on MOS

Separates reported/audited option-space variables from realized post-commit conditions. In a deliberately hostile synthetic distribution, self-report and predictable audits were heavily gameable. Unannounced action challenges reduced false acceptance; lifecycle monitoring plus executable rollback reduced durable lock-in further while increasing false rejection. This motivates candidate C004: MOS must be a calibrated, time-indexed evidence process rather than a static Boolean certificate.
