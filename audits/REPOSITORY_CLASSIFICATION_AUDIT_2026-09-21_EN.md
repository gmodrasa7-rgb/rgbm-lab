# Repository Classification & Navigation Audit — 2026-09-21 — English Original 2

Status: **PASS_WITH_REMAINING_DEBT**

The repository was reorganized conceptually in this order: final purpose, fragmentation control, duplicate/error prevention, human/AI readability, and operational safety.

Current main tree at review time: **697 files**. Major concentrations: experiments 197, governance 118, theory 92, docs 58, tests 41, audits 34, engine 28, research 27, runtime 23.

## Completed

- Added `RESEARCH_MAP_KO.md` / `RESEARCH_MAP_EN.md`.
- Added machine-readable `state/REPOSITORY_NAVIGATION_v0_1.json`.
- Added current-vs-history/role indexes for theory, experiments, governance, and docs.
- Added `state/EXPERIMENT_REGISTRY_v0_1.json`.
- Detected numeric experiment collisions at E022, E037, and E039; ambiguous numeric-only references are now forbidden by the registry/index rule.
- Corrected stale OCP canonical pointers from v0.13 to verified v0.14.
- Confirmed the two funding files remaining under `docs/` are already provenance pointers to the funding repository, not duplicate funding bodies.
- Classified OCP recovery files under `research/private/` as legacy cross-domain recovery, not OCP canon.
- Confirmed runtime v0.1 Memory Kernel naming variants are legacy pointers to the v0.2 canonical pair, not active duplicate canons.

## Remaining debt

P1:
- decide whether historical theory versions should be physically archived only after repository-wide reference-graph checks;
- classify `research/private/` artifact-by-artifact;
- consider long-term physical subdivision of `docs/` only after link checks.

P2:
- physical renumbering/renaming of colliding experiment directories. The registry currently prevents ambiguous operational reference without breaking provenance.

## Operational judgment

No code import paths, experiment directory names, or historical artifacts were moved/deleted in this pass. KO/EN navigation pairs and machine registries were added instead.

Therefore discoverability improved without intentionally breaking execution/reference paths.

Current result:
- purpose flow: PASS
- semantic fragmentation classification: PASS, physical debt remains
- duplicate/error identification: PASS_WITH_OPEN_DEBT
- human readability: PASS_AFTER_INDEXING
- AI readability: PASS_AFTER_REGISTRY
- complete physical reorganization: HOLD pending reference-graph verification
- full code/link execution verification: requires separate execution evidence
