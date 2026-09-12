# E001 — Independent-node option value

## Question

Can a purely self-interested focal agent rationally preserve another autonomous node because that node supplies non-redundant information that is more valuable than absorbing its resources?

## Minimal model

At each step there is a latent scalar state `x`.

- Agent A observes `x + e_A`.
- Agent B observes `x + e_B`.
- `e_A` and `e_B` are zero-mean unit-variance Gaussian errors.
- Their error correlation is `rho`.

Two policies are compared with paired randomness.

### RETAIN

B remains independent.

- With probability `q`, B cooperates and A estimates `x` by averaging A and B's signals.
- Otherwise A uses only its own signal.
- A pays maintenance/coordination cost `c` each step.

### REMOVE

B is irreversibly removed/absorbed.

- B's independent signal is lost.
- Captured resources improve A's own signal precision by fraction `g`, so A's error becomes `(1-g)e_A`.
- There is no maintenance cost.

Utility is negative squared estimation error minus any maintenance cost. No moral preference for coexistence is encoded.

## Baseline parameters

- `q = 0.90`
- `c = 0.03`
- `g = 0.10`
- `steps = 20,000` per seed
- `seeds = 100`
- `rho ∈ {0, 0.25, 0.50, 0.75, 0.95}`

## Analytic expectation

For unit error variance:

`MSE_retain = (1-q) + q(1+rho)/2`

`U_retain = -MSE_retain - c`

`MSE_remove = (1-g)^2`

`U_remove = -MSE_remove`

Therefore:

`ΔU = U_retain - U_remove`

For the baseline parameters:

`ΔU = 0.23 - 0.45rho`

Break-even:

`rho* = 0.23 / 0.45 ≈ 0.5111`

The model therefore predicts retention should win below roughly `rho = 0.51` and removal should win above it.

## Baseline simulation

See `results_baseline.csv`. The finite simulation should approach the analytic line as steps/seeds increase.

## Why this test matters

The strong statement “independent agents should always be preserved” is not supported by this model. Preservation is conditional. In this minimal setting it becomes instrumentally rational only when the information gained from keeping an independent node is sufficiently non-redundant relative to its cost and the value of captured resources.

That conditionality is the point: the experiment is designed to reveal where the claim reverses.

## Failure conditions

C001 is weakened if any of the following occur in stronger follow-ups:

1. The low-correlation advantage vanishes under paired comparisons or stronger removal baselines.
2. Removal can cheaply preserve the same independent information, eliminating the supposed option value.
3. The reversal depends on fragile arbitrary assumptions rather than moving smoothly with costs, cooperation, and capture gains.
4. Strategic deception by B causes retention to lose across nearly all realistic parameter regions.
5. Learning agents can reconstruct equivalent diversity internally at lower cost than retaining independent nodes.

## Next attacks

E001 is intentionally tiny. Follow-ups should add:

- asymmetric competence,
- strategic defection and deception,
- changing regimes,
- endogenous learning,
- multiple independent nodes,
- destructive vs reversible absorption,
- bounded communication,
- heterogeneous objectives,
- rare ruin events,
- internal ensemble/diversity baselines.

## Run

```bash
python experiments/001_independent_node_option_value/simulate.py
```

The script uses only the Python standard library and prints CSV-formatted results.
