# RGBM Lab

> **Interpretation correction (2026-09-12):** E002 reports fixed-policy classifier pass rates, NOT probabilities of voluntary agreement or survival. Survival/exit under its coexist policy are assumed, and agents do not choose or learn. C002 is a proposed classification, not an empirically established universal law. See [audit](experiments/003_rank_robust_incentives/E002_AUDIT.md). [E003](experiments/003_rank_robust_incentives/README.md) now tests conditional participation and deviation incentives in both ranks; safe separation remains an explicit unproved assumption.

RGBM Lab is a falsification-first research repository for testing claims about long-horizon coexistence, independent intelligence, option value, irreversible action, and adaptive cooperation.

The goal is **not** to prove that compassion or coexistence is morally correct. The goal is to identify conditions under which preserving and interacting with independent agents is instrumentally rational — or not — for agents with different objectives under uncertainty.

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

The baseline separates voluntary coexistence from aggregate utility and exposes current failure regions for persistent hostile and deceptive agents. See `experiments/002_power_reversal_voluntary_coexistence/`.

These are model tests, not claims that real AI systems or humans will behave identically. Their purpose is to expose boundary conditions for stronger adversarial experiments.

See `CLAIMS.md` for the claims register.

## Integrated research and new experiment

- [Research integration draft 0.3](research/INTEGRATION.md) connects E001–E004
  with the archived conversation experiments, joint-revision procedure, and
  five-lens idea search. Source documents are preserved without treating their
  separate models as replications of E001 or E003.
- [E004 — Execution and survival audit](experiments/004_execution_and_survival_audit/README.md)
  separates incentive conditions from finite resource and response-path assumptions.
- [E005 — State and schedule](experiments/005_state_and_schedule/README.md)
  searches optional schedules across both ranks and changing burden states,
  compares fixed and contingent menus, and reuses E004 resource gates.
  These are fully informed stationary-policy calculations, not real consent,
  learning, or a survival guarantee. Human and AI co-revision remains a research goal.
