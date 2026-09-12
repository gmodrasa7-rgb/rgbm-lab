# RGBM Lab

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

## Research tracks

- **Independent-node option value** — when does another autonomous agent create future value that exceeds the value of absorbing its resources?
- **Irreversibility under uncertainty** — when is delaying an irreversible action rational because information or capabilities may arrive later?
- **Diversity vs convergence** — distinguish useful non-redundancy from diversity that only adds noise, conflict, or danger.
- **Depth vs short-term reward** — test when shallow reward optimization increases long-horizon regret or ruin risk.
- **Data fixation** — test whether closed or highly correlated systems lose adaptive performance because their search trajectories become redundant.
- **Substrate convergence** — long-horizon speculative work on biological/synthetic embodiment, kept separate from claims that can currently be tested.

## First experiment: E001

`experiments/001_independent_node_option_value/`

Question: **Can a purely self-interested focal agent rationally retain an independent node because the node provides option value under uncertainty?**

The baseline deliberately gives removal a real benefit: captured resources make the surviving agent's signal more precise. Retention must overcome maintenance cost, imperfect cooperation, and that capture advantage.

At baseline parameters, the analytic utility difference is:

`ΔU = U(retain) - U(remove) = 0.23 - 0.45ρ`

so the predicted break-even correlation is approximately `ρ = 0.5111`. Low correlation means B contributes non-redundant information; high correlation means B is increasingly redundant.

This is a model test, not evidence that real AI systems or humans will behave the same way. Its purpose is to expose boundary conditions that later experiments can attack.

See `CLAIMS.md` for the claims register.
