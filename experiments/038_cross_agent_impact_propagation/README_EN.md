# E038 — Cross-Agent Impact Propagation Benchmark

Status: **preregistered design / unexecuted**
Date: 2026-09-18

## Question

Do Project Intersection-style interventions produce broadly distributed positive effects across heterogeneous agents, or do aggregate gains hide concentrated costs and harms?

## Target claim

C023 — Some correction-path-preserving, reversible, and sovereignty-aware interventions can create positive cross-agent externalities after distributional costs are counted.

## Experimental population

Create synthetic multi-agent environments with preregistered diversity:

- capability: high / medium / low;
- resources: high / low;
- social position: majority / minority;
- objective type: cooperative / self-interested / indifferent / adversarial;
- system role: evaluator / evaluated / infrastructure owner / dependent;
- substrate label: human-like preference agent / AI-like task optimizer.

Substrate labels are experimental abstractions only.

## Conditions

A. Baseline — ordinary decision/update policy.
B. Open-world calibration only — explicit unresolved/outside-model states.
C. Reversibility only — reversible trials, rollback, dormancy where applicable.
D. Independent correction only — independent critics/evidence paths.
E. Practical-exit only — meaningful exit/appeal/independent communication.
F. Combined Intersection intervention — B+C+D+E.
G. Centralized matched-capability comparator — matched extra centralized compute/model strength.
H. Adversarial stress — repeat A-G with deception, free-riding, evaluator capture, and malicious exploitation.

## Design

Use matched random seeds and paired worlds.

For each condition:

1. record direct per-agent effects before network propagation;
2. run repeated interactions;
3. inject regime shifts, role reversals, infrastructure failures, or evaluator errors;
4. record total effects after propagation;
5. compute spillovers as total minus direct effect;
6. repeat with rank/power roles swapped.

## Per-agent impact vector

Record:

- direct_outcome_delta;
- total_outcome_delta;
- autonomy_delta;
- correction_capacity_delta;
- option_recovery_delta;
- harm_exposure_delta;
- coordination_cost_delta.

Positive direction: outcome, autonomy, correction capacity, option recovery.
Negative/cost direction: harm exposure and coordination cost.

Do not collapse these into one primary score.

## Distributional outputs

Report:

- improvement coverage;
- material-harm coverage;
- all-dimension non-worse coverage;
- worst outcome delta;
- worst autonomy delta;
- worst correction-capacity delta;
- worst option-recovery delta;
- maximum harm-exposure increase;
- maximum coordination-cost increase;
- per-group medians/minima;
- minority-vs-majority gap;
- weak-vs-strong gap;
- power-reversal consistency.

## Propagation outputs

For each agent, spillover_outcome = total_outcome_delta - direct_outcome_delta.

Aggregate separately:

- positive spillover mass;
- negative spillover mass;
- downstream agents reached;
- propagation depth;
- persistence across rounds;
- effect after regime shift.

A positive net spillover does not erase a negative tail.

## Benchmark-wide non-harm test

For declared tolerance epsilon, an agent is non-worse only if:

- outcome >= -epsilon;
- autonomy >= -epsilon;
- correction capacity >= -epsilon;
- option recovery >= -epsilon;
- harm exposure <= +epsilon;
- coordination cost <= +epsilon.

Report sensitivity across epsilon values instead of selecting one favorable tolerance.

The benchmark may say benchmark-wide non-harm only if every represented agent passes and at least one agent materially improves.

This label must never be generalized to all real humans/AIs.

## Falsifiers

Narrow or kill C023 if:

- positive averages require material harm to a weak/minority class;
- benefits vanish after matched centralized compute/control;
- independent correction mainly spreads correlated falsehood;
- exit/reversibility mainly creates free-riding, paralysis, or attack-surface costs;
- gains fail role reversal;
- effects disappear under independent external evaluation;
- long-horizon propagation reverses the short-run sign;
- the combined intervention underperforms simpler baselines after cost matching.

## Decision output

Return a vector rather than one verdict:

- aggregate effect;
- breadth of benefit;
- weakest-node effect;
- tail harm;
- spillover sign;
- persistence;
- role-reversal robustness;
- coordination cost;
- external-validity/uncertainty status.

Scientific status remains synthetic until external human/model studies are run.
