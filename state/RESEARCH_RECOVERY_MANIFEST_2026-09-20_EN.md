# Research Recovery and Checkpoint Manifest — 2026-09-20

Status: **ACTIVE**

Purpose: prevent interruption, duplication, and partial-save failures caused by monolithic repository-wide work, and always resume from the last verified checkpoint.

## Absolute rules

- Korean = research-control language + Original 1.
- English = Original 2.
- If core meaning exists only in English, set `HOLD_LANGUAGE_GATE`.
- Modify only one clearly bounded file group or purpose at a time.
- Writes to the same path are sequential.
- Do not mark COMPLETE until both the commit succeeds and readback confirms persistence.
- Do not rerun a COMPLETE checkpoint wholesale without new evidence.
- After interruption, resume from the first INCOMPLETE checkpoint.

## Checkpoints

### C000 — Restore language-control policy
Status: **COMPLETE**
- `governance/CANONICAL_LANGUAGE_POLICY_v0_2_KO.md`
- `governance/CANONICAL_LANGUAGE_POLICY_v0_2_EN.md`
- README now points to v0.2.
- State separates file integrity from process integrity.
- Previous overall PASS corrected to PARTIAL + UNVERIFIED_PROCESS.

### C001 — Runtime recurrence prevention
Status: **COMPLETE**
- `runtime/SESSION_BOOTSTRAP_v0_2_KO.md` / `_EN.md`
- `runtime/CHATGPT_MEMORY_KERNEL_KO_v0_2.md` / `_EN.md`
- Added Korean research-control gate and prohibition on English-only semantic bypass.

### C002 — Process-integrity audit of 21 core canonical pairs
Status: **INCOMPLETE — 14/21 current-reviewability audits complete**
Completed:
- 1/21 `FINAL_PURPOSE_AND_INVARIANTS_v0_7`: PASS_AFTER_CORRECTION / historical process UNVERIFIED_PROCESS.
- Audit: `audits/process_integrity/FINAL_PURPOSE_AND_INVARIANTS_v0_7_2026-09-20_KO.md` / `_EN.md`.
- 2/21 `CANONICAL_LANGUAGE_POLICY_v0_2`: PASS_AFTER_CORRECTION / historical process UNVERIFIED_PROCESS.
- Audit: `audits/process_integrity/CANONICAL_LANGUAGE_POLICY_v0_2_2026-09-20_KO.md` / `_EN.md`.
- 3/21 `SELF_INTERESTED_COEXISTENCE_THESIS_v0_2`: PASS_AFTER_CORRECTION / historical process UNVERIFIED_PROCESS.
- Audit: `audits/process_integrity/SELF_INTERESTED_COEXISTENCE_THESIS_v0_2_2026-09-20_KO.md` / `_EN.md`.
- 4/21 `ABUNDANT_SOVEREIGNTY_FLOOR_v0_1`: PASS_AFTER_CORRECTION / historical process UNVERIFIED_PROCESS.
- Audit: `audits/process_integrity/ABUNDANT_SOVEREIGNTY_FLOOR_v0_1_2026-09-20_KO.md` / `_EN.md`.
- 5/21 `AI_OPEN_WORLD_INTELLIGENCE_DEFICIT_OBJECTIVE_CAPTURE_v0_2`: PASS_AFTER_CORRECTION / historical process UNVERIFIED_PROCESS.
- Audit: `audits/process_integrity/AI_OPEN_WORLD_INTELLIGENCE_DEFICIT_OBJECTIVE_CAPTURE_v0_2_2026-09-20_KO.md` / `_EN.md`.
- 6/21 `EPISTEMIC_NON_CLOSURE_IRREVERSIBILITY_v0_2`: PASS_AFTER_CORRECTION / historical process UNVERIFIED_PROCESS.
- Audit: `audits/process_integrity/EPISTEMIC_NON_CLOSURE_IRREVERSIBILITY_v0_2_2026-09-20_KO.md` / `_EN.md`.
- 7/21 `LOWEST_RANK_CONTINUANCE_GENERATIVITY_FLOOR_v0_1`: PASS_AFTER_CORRECTION / historical process UNVERIFIED_PROCESS.
- Audit: `audits/process_integrity/LOWEST_RANK_CONTINUANCE_GENERATIVITY_FLOOR_v0_1_2026-09-20_KO.md` / `_EN.md`.
- 8/21 `LOCAL_FITNESS_SELECTION_TRAP_EVALUATOR_RECURSION_v0_1`: PASS_AFTER_CORRECTION / historical process UNVERIFIED_PROCESS.
- Audit: `audits/process_integrity/LOCAL_FITNESS_SELECTION_TRAP_EVALUATOR_RECURSION_v0_1_2026-09-20_KO.md` / `_EN.md`.
- 9/21 `BRANCH_LIFECYCLE_PROTOCOL_v0_1_2026-09-20`: PASS_AFTER_CORRECTION / historical process UNVERIFIED_PROCESS.
- Audit: `audits/process_integrity/BRANCH_LIFECYCLE_PROTOCOL_v0_1_2026-09-20_KO.md` / `_EN.md`.
- 10/21 `REASONING_REGRESSION_GATE_v0_2_2026-09-20`: PASS_AFTER_CORRECTION / historical process UNVERIFIED_PROCESS.
- Audit: `audits/process_integrity/REASONING_REGRESSION_GATE_v0_2_2026-09-20_KO.md` / `_EN.md`.
- 11/21 `CHATGPT_MEMORY_KERNEL_v0_2`: PASS_AFTER_CORRECTION / historical process UNVERIFIED_PROCESS.
- Audit: `audits/process_integrity/CHATGPT_MEMORY_KERNEL_v0_2_2026-09-20_KO.md` / `_EN.md`.
- 12/21 `SESSION_BOOTSTRAP_v0_2`: PASS_AFTER_CORRECTION / historical process UNVERIFIED_PROCESS.
- Audit: `audits/process_integrity/SESSION_BOOTSTRAP_v0_2_2026-09-20_KO.md` / `_EN.md`.
- 13/21 `experiments/037_open_world_intelligence_objective_capture/README_v0_2`: PASS_AFTER_CORRECTION / historical process UNVERIFIED_PROCESS.
- Audit: `audits/process_integrity/E037_v0_2_2026-09-20_KO.md` / `_EN.md`.
- 14/21 `experiments/039_local_fitness_selection_trap/README_v0_1`: PASS_AFTER_CORRECTION / historical process UNVERIFIED_PROCESS.
- Audit: `audits/process_integrity/E039_v0_1_2026-09-20_KO.md` / `_EN.md`.
Next:
- 15/21 `docs/LITERATURE_CROSSWALK_OPEN_WORLD_OBJECTIVE_CAPTURE_2026-09-20`.
Goal:
- Test independent Korean reviewability of research meaning, not mere file presence.
- Audit one pair at a time.
- If meaning, hypotheses, conditions, or judgments exist only in English, propagate them back to Korean Original 1 and re-review.
- Record pair status as PASS / MODIFY / HOLD_LANGUAGE_GATE.

### C003 — Reclassify unsuffixed Markdown migration debt
Status: **INCOMPLETE**
Known debt: 93 files.
Goal:
- Separate historical/provenance material from current meaning-bearing documents.
- Do not force translations of historical artifacts.
- Promote only current canonical material to KO/EN pairs.

### C004 — Audit Google Drive mirror state
Status: **INCOMPLETE**
Goal:
- Separate GitHub canon from Drive research-material roles.
- Detect current research meaning stranded only in Drive.
- Recover current canonical material into Korean Original 1 first, then create English Original 2.

## Resume rule

Every later session/model reads this file first and starts from the earliest `INCOMPLETE` checkpoint. Do not restart the entire repository from the beginning.
