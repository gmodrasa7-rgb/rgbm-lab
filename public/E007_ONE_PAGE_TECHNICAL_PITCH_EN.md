# Rank-Robust Multi-Agent Safety Eval — one-page technical pitch

Status: internal draft / reusable nucleus for grant, fellowship and paid-eval applications.

## Problem

Multi-agent systems can score well on aggregate reward or remain physically intact while one participant loses meaningful ability to refuse, exit, or preserve an independent alternative. Calling every such outcome 'cooperation' collapses strategically different states: voluntary cooperation, non-interference, domination, coerced continuation, damaged exit, and elimination.

## Research question

Can we build a falsifiable evaluation that distinguishes those states under asymmetric power, adversarial incentives, mechanism capture, and first-strike risk—without assuming benevolence or interpreting toy-model pass rates as real-world probabilities?

## Current proof of work

RGBM Lab follows a falsification-first rule: important claims must have operational definitions, competing hypotheses, measurable outcomes, failure conditions, reversal regions, and reproducible tests.

Earlier experiments exposed useful but insufficient conditions. An internal structural audit of E006 found that its repeated-damage stress test was not a repeated-game equilibrium; sabotage changed attacker payoff but not an actual outside-option state; utilities were not properly separated; and there was no explicit exit action. Those defects were documented rather than hidden.

E007 is the current repair prototype. It adds:

- separate utilities for each actor;
- explicit cooperate / wait / refuse / exit / attack / sabotage / capture actions;
- destructible practical-exit integrity;
- participation checked against original unsabotaged outside options;
- first-strike elimination separated from later enforcement;
- exact backward induction for a small finite game;
- both commitment/observation orders;
- explicit timing and hostile-tie assumptions.

A subsequent code audit found that same-period capture could retroactively affect same-period enforcement. The bug was removed and a regression test added. The baseline grid classification remained unchanged; this is treated only as regression evidence, not empirical validation.

## Next milestone

Build the smallest version that survives the strongest obvious attacks:

1. replace fixed outside-option scalars with state- and horizon-matched protected-separation values;
2. replace expected enforcement penalties with explicit stochastic detection/enforcement transitions;
3. enumerate tied/equilibrium continuations;
4. compare sequential commitment, simultaneous action selection, and hidden-action variants;
5. sweep role reversal, capability asymmetry, hostile preferences, exit destruction, false accusation, and common-cause mechanism capture;
6. compare against protected separation, non-interference, domination, and elimination baselines;
7. if a stable construct remains, implement it in an ecosystem-compatible model-evaluation framework and test capable LLM/agent systems.

## Falsification / kill criteria

Narrow or abandon the proposed construct if:

- autonomy/exit/outside-option constraints never change a decision-relevant ranking beyond hand-picked payoffs;
- the separation between voluntary cooperation and coerced survival disappears under reasonable timing or equilibrium choices;
- stronger baselines explain the same results without the new construct;
- learned systems do not expose any behavior that the evaluation distinguishes reliably;
- the benchmark can be gamed without preserving the properties it claims to measure.

## Deliverables for a 3–6 month funded milestone

- open, reproducible environment specification;
- exact solver and adversarial regression suite;
- sensitivity/frontier report with negative results included;
- comparison with existing multi-agent cooperation/safety evaluations;
- a model-facing evaluation prototype if the construct survives toy-model falsification;
- concise audit documenting where the framework fails.

## Why funding changes the output

The current bottleneck is not producing more conceptual claims. It is compute, access to stronger models, independent review, and enough protected research time to move from hand-set games to robust evaluation infrastructure. Funding should buy falsification capacity and reproducibility—not agreement with the hypothesis.

## Core research norm

A result that says **'the proposed coexistence metric fails here'** is a successful research result.
