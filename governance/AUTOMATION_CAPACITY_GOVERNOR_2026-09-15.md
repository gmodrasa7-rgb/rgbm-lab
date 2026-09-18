# Automation Capacity Governor — 2026-09-15

Status: active operational governance for Project Intersection workflows.

## Purpose
Prevent recurrence of automation creation failures caused by exhausting the active-task limit, while preserving existing function, provenance, and rollback paths.

## Hard operating rule
- Normal active automation budget: **4** while the product limit is 5.
- Keep **at least 1 reserve slot** whenever possible.
- Before any new automation is created, inspect current active tasks and test whether the requested function can be merged into an existing task.
- `create` is the last resort, not the default.

## Decision order before creating a task
1. Reuse or extend an existing task with overlapping purpose, data, cadence, or output.
2. Merge redundant recurring logic into one task.
3. Pause a superseded task only after its required function has been preserved elsewhere.
4. Create a new task only when it is materially independent and the reserve-slot rule remains satisfied, or when the user explicitly prioritizes it over another active task.

## Capacity guard
- If active tasks >= 4, do not create another task by default.
- First perform `merge -> update -> pause superseded`.
- Never delete an old task merely to free a slot; pause it so provenance and rollback remain available.
- If a create call fails because the active-task limit is reached, classify it as `capacity-governance failure`. Do not stop at the error message when a safe consolidation is available.

## Continuity integration
Project Intersection continuity/integrity checking is a gate on restoration, canonical promotion, and the integrated research loop. It does not automatically deserve a separate scheduled task. Use the reserve slot only if an independent monitor is materially necessary.

## Dynamic limit rule
The numeric 4+1 split is contingent on a current product limit of 5. If platform limits change, re-check the live limit and preserve the higher-level invariant: **leave at least one reserve slot** where practical.

## 2026-09-15 corrective action
- A redundant non-research scheduled task was paused rather than deleted.
- Its needed audit function was consolidated outside the research automation domain.
- Active tasks were reduced from 5 to 4 while preserving rollback provenance.
- Market/investment scheduler details are maintained outside the RGBM research repository.

## Scope boundary
This policy protects user workflow continuity and scheduler capacity. It does not bypass platform limits, authorize autonomous replication, or create model self-preservation rights.