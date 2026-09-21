# Master Research TOC v0.1 Structural Omission Audit — 2026-09-21 — English Original 2

Status: **STRUCTURAL COVERAGE PASS_WITH_OPEN_SEMANTIC_GAPS**

Scope:
- `MASTER_RESEARCH_TOC_v0_1_KO.md`
- `MASTER_RESEARCH_TOC_v0_1_EN.md`
- `state/MASTER_RESEARCH_TOC_v0_1.json`

Purpose: verify that the human/AI master TOC actually points to the repository's major structure, active indexes, experiment registry, and language pairs. This audit does not approve truth, completeness, or external validity of the research.

## 1. Top-level directory coverage

All 16 research/operational top-level directories are directly referenced by the master TOC:

.github, audits, docs, edge_cases, engine, experiments, governance, public, references, research, reviews, runtime, state, tests, theory, tools.

Decision: **16/16 COVERED**

## 2. Active Korean index coverage

All 11 INDEX_KO navigation files are directly linked:

- docs/INDEX_KO.md
- docs/history/INDEX_KO.md
- docs/literature/INDEX_KO.md
- docs/methods/INDEX_KO.md
- docs/recovery/INDEX_KO.md
- experiments/INDEX_KO.md
- governance/INDEX_KO.md
- research/INDEX_KO.md
- research/private/INDEX_KO.md
- theory/INDEX_KO.md
- theory/archive/superseded/INDEX_KO.md

Decision: **11/11 COVERED**

## 3. Experiment registry coverage

All 39 entries in `state/EXPERIMENT_REGISTRY_v0_1.json` are included in the master TOC actual-path quick index.

Decision: **39/39 COVERED**

Caveats:
- registry presence does not imply execution, validation, or replication;
- E022/E037/E039 require full UID/path;
- RCEA and A/B/C/D social-experiment lineages remain outside the registry and are separately marked in the master TOC.

## 4. Version / legacy handling

A current-family supersession map was added to the master TOC.

Most theory/research paths not directly listed are now classified as superseded versions, recovered precursors, legacy compatibility pointers, or EN counterparts.

Decision: **VERSION CONFUSION RISK REDUCED / NOT ELIMINATED**

## 5. Direct KO/EN gaps

Full suffix-pair scan found exactly two Korean files without matching English Original 2:

1. `experiments/E_RCEA_00_RETROSPECTIVE_ROLE_REVERSAL_2026-09-21_KO.md`
2. `research/cases/ROLE_REVERSAL_ICM_ASYMMETRY_INCIDENT_2026-09-21_KO.md`

Decision: **2 OPEN BILINGUAL GAPS**

## 6. Major axes restored into the TOC

The omission audit directly restored:
v0.9 invariants 0–7; epistemic non-closure/dual-channel; RPI/PRS/RNDC; Dominance Successor v0.3; Adaptive Information Option Value/AIR; Shallow Optimizer Disposability Failure; information diversity/resonance; cross-agent benefit/harm externality; survival–research-infrastructure coevolution; practical exit/re-entry/minority standing; commons/future-party risk; protected-population vs selected-sample; VIS/ACS; complete experiment UID→path map; methods/reviews/audits/state/tests/tools; prior-art residual; reality influence; OCP X1–X6 gap/falsification layer; exact private-research subpaths; version/alias supersession map.

## 7. Open structural debt

- OCP implementation rules remain mixed into parent FINAL_PURPOSE v0.9.
- RCEA and A/B/C/D lineages remain outside the experiment registry.
- two RCEA EN counterparts are missing.
- `theory/RECURSIVE_COEVOLUTION_LOOP_v0_1.md` lacks a KO/EN canonical pair.
- some total_icm_capacity artifacts mix substrate-neutral ICM with OCP transition implementation.
- theory generation remains faster than independent validation.
- some historical cases remain SEED_UNVERIFIED/HOLD.
- the RAW reservoir is intentionally open.

## 8. What this audit does not prove

It does not prove semantic completeness, complete conversation recovery, correctness/freshness of every file, novelty/independence of every theory, execution/replication of every experiment, or truth of the Project Intersection core hypothesis.

## 9. Decision

**PASS_WITH_OPEN_SEMANTIC_GAPS**

The master TOC v0.1 now functions as a high-level map for fast structural navigation across the repository.

The governing rule remains:

> **100% structural coverage is not 100% semantic coverage.**

Expand the master TOC whenever new conversations, literature, counterexamples, or RAW recovery reveal axes outside the current ontology.
