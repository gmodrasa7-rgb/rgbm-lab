# E002 — Voluntary coexistence under power reversal

> **Interpretation correction (2026-09-12):** E002 reports fixed-policy classifier pass rates, NOT probabilities of voluntary agreement or survival. Survival/exit under its coexist policy are assumed, and agents do not choose or learn. C002 is a proposed classification, not an empirically established universal law. See [audit](../003_rank_robust_incentives/E002_AUDIT.md). [E003](../003_rank_robust_incentives/README.md) now tests conditional participation and deviation incentives in both ranks; safe separation remains an explicit unproved assumption.

## Question

Can agents with different dispositions voluntarily coexist when power can reverse, without counting subordination, loss of exit, or elimination as coexistence?

## Design

B is cooperative, selfish, indifferent, hostile, or deceptive. A begins stronger. Power reverses each round with probability 0, 0.02, 0.10, or 0.30. Three policies are compared over 240 rounds and 400 paired seeds:

- `coexist`: conditional exchange, trust updating, and reversible safeguards;
- `dominate`: the current strong agent extracts value while degrading the weak agent's autonomy and exit capacity;
- `eliminate`: a strong agent can irreversibly remove the weak agent.

A run counts as **voluntary coexistence** only if both agents survive, each earns at least its outside-option floor, and both retain autonomy and practical exit above the specified floor. Aggregate utility alone never passes the test. A high aggregate score that fails an individual constraint is labeled **fake coexistence**.

Run: `python3 simulate.py --seeds 400 --output baseline_results.csv`

## Baseline result

| B type | reversal | voluntary coexistence |
|---|---:|---:|
| cooperative | all tested | 100% |
| selfish | 0% | 100% |
| selfish | 2–30% | 94.0–97.0% |
| indifferent | 0–30% | 55.0–62.7% |
| hostile | all tested | 0% |
| deceptive | all tested | 0% |

Domination kept both agents alive but drove minimum autonomy/exit to zero, so it scored 0% voluntary coexistence. Elimination also scored 0%.

## Interpretation

The baseline rejects the universal claim that preservation alone constitutes coexistence. Mere continued existence can coexist with exploitation, and safeguards that work for cooperative or selfish agents can fail completely against persistent hostility or deception. Power reversals make deception more damaging to A, while modest reversals can distribute power gains more evenly among non-hostile agents.

This does **not** establish a real-world law. Rewards are hand-set, B's type is fixed, strategies do not learn, and the current model is asymmetric. Those are deliberate attack surfaces for E003.

## Failure conditions

C002 is weakened if its result vanishes under plausible payoff rescaling, learned strategies, symmetric agent types, endogenous exit, or adversarial parameter search. It is also weakened if a policy with intact survival, autonomy, and exit cannot beat each agent's outside option for any non-identical agent pair.
