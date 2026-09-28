# Experiments Index — English Original 2
### 2026-09-21

Status: **ACTIVE NAVIGATION INDEX**

This index does not validate experiment conclusions. Its purpose is to prevent experiment-identity collisions and ambiguous references.

Machine-readable canon:
- `state/EXPERIMENT_REGISTRY_v0_1.json`

## Identity rules

1. Physical paths are not renamed yet because they preserve provenance.
2. A unique numeric ID may be cited as `E###` or by full UID.
3. When a numeric ID collides, the numeric ID alone is forbidden; use the full UID or full path.
4. Registry membership is not evidence of execution, validation, or replication.
5. Read each experiment's README/RESULT/RUN_RECORD for execution state and interpretation limits.

## Current numeric collisions

| Ambiguous numeric label | Unique UID |
|---|---|
| `E022` | `E022:dynamic_reciprocal_continuity_insurance` |
| `E022` | `E022:uncertain_node_continuity` |
| `E037` | `E037:adaptive_information_reserve` |
| `E037` | `E037:open_world_intelligence_objective_capture` |
| `E039` | `E039:agency_ablated_correction` |
| `E039` | `E039:local_fitness_selection_trap` |

Do not use `E022`, `E037`, or `E039` alone in new documents, code, or audits.

## Supporting files

- `experiments/e037_factorial_metrics.py` is referenced by `E037:adaptive_information_reserve` as a factorial independence-decomposition helper.
- `experiments/vis_acs/` is a separate lineage outside the numbered E-series.

## Position in the research flow

Experiments are R2 in `RESEARCH_MAP_EN.md`:

`R0 purpose/invariants → R1 definitions/mechanisms → R2 falsification/experiments → R4 review/evidence state`

Experiments do not automatically validate R0/R1. Failed and negative results remain evidence for theory revision.

- `E036:open_world_absence_false` — v2 formalizes the four-state boundary among TRUE_SUPPORTED / FALSE_SUPPORTED / UNRESOLVED / OUTSIDE_MODEL_SUPPORT and executes a 17-case deterministic synthetic sanity test spanning self-certified completeness, permanent over-HOLD, role reversal, and irreversibility. Real-model generalization remains HOLD.

- `E043:recursive_extractive_future_dynamics` — RECA future-branch, generative-reservoir and dual-acceleration synthetic stress test

- `E044:ivs0r_exogenous_influence_separation` — designed benchmark separating effects of external authority, reward, role, framing, and acquisition path on IVS-0R first choices; not yet executed.
