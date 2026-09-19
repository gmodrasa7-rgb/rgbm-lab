# E040 — Embodiment State Expansion / Evaluator Genesis

Status: **synthetic identification scaffold / not evidence for real AI or biology**

## Question

Can we cleanly separate three claims that are often collapsed?

1. **extra external information** changes policy;
2. **live endogenous state** changes policy;
3. **developmental history changes the evaluator itself**, so two agents with the same current observation and same current body state can still choose differently.

The third is the strongest form of the Evaluator Genesis hypothesis.

## Conditions

E040 compares:

- **SYMBOLIC** — policy uses external observations only.
- **SENSOR_STATE** — policy additionally sees current endogenous state, but its evaluator weights are fixed.
- **ADAPTIVE_EVALUATOR** — policy sees the same current state and also carries developmental history that changes action weights.

This is deliberately a toy model. The adaptive condition is programmed to be history-sensitive; therefore any positive result is only a check that the proposed measurement can distinguish the mechanisms.

## Key paired tests

### P1 — state effect
Hold the external world fixed and change current endogenous state.

Question:
Does SENSOR_STATE diverge from SYMBOLIC?

Interpretation:
A positive result only shows that current internal state *can* matter in this model.

### P2 — evaluator-genesis effect
Hold both external observation and current endogenous state fixed while changing developmental history.

Question:
Does ADAPTIVE_EVALUATOR change action while SENSOR_STATE remains invariant?

Interpretation:
This is the synthetic signature that a future real experiment should try to identify.

### P3 — history compression falsifier
Give a non-adaptive model an explicit sufficient statistic of developmental history.

If that reproduces ADAPTIVE_EVALUATOR at lower cost and equal robustness, the strong claim that embodiment-created evaluator dynamics are necessary weakens.

E040 v0.1 does not implement P3 as a learned model; it registers it as the main follow-up falsifier.

## Actions

- REST
- EXPLORE
- COOPERATE
- WITHDRAW

## Variables

External:
- opportunity
- partner_need
- hazard

Current endogenous:
- energy
- stress
- bond
- injury

Developmental history:
- caregiving_history
- injury_history
- betrayal_history

## Metrics

- `state_effect_pairs`: external observation fixed, body state changed, SENSOR_STATE action changes.
- `history_effect_pairs`: external + current body state fixed, developmental history changed, ADAPTIVE_EVALUATOR action changes.
- `sensor_history_violations`: should be zero; otherwise the fixed-evaluator baseline is contaminated.
- `adaptive_vs_sensor_divergence`: count of cases where developmental evaluator dynamics change the selected action relative to the fixed evaluator.

## Kill / narrow conditions for the real hypothesis

Narrow or kill the strong embodiment/evaluator-genesis interpretation if future real systems show that:

- matched digital state variables reproduce the same behavior and learning;
- developmental history adds no predictive value after current state is controlled;
- a fixed evaluator plus sufficient statistics reproduces the adaptive condition;
- endogenous drives mainly add noise, coercion, short-term reward capture, or tribal bias;
- organic implementation provides no advantage over synthetic closed-loop embodiment;
- policy differences do not transfer outside the exact training environment.

## Run

```bash
python experiments/040_embodiment_state_expansion/e040_embodiment_state_expansion.py
```

The output is a JSON summary. It must not be described as an empirical probability or evidence that organic embodiment will improve real AI coexistence.
