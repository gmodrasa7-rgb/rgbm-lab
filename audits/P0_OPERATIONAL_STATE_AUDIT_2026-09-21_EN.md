# P0 Operational State Audit — 2026-09-21
Status: **derived non-canonical operational audit / no authority to change canonical claims**

## Purpose
Prioritize public integrity, experiment identifier consistency, and recovery of stale branch work. Existing registries retain canonical state authority; this document records operational priorities only.

## Confirmed immediate actions
- PR #71: **PUBLICATION_BLOCKED**. Current main defines E041 as practical-exit incremental information, while the public bundle contains `e041_history_compression`. Keep the PR as draft and do not publish until the bundle is rebuilt from current main.
- PR #68: **DIRECT_MERGE_BLOCKED / DOMAIN_SPLIT_REQUIRED**. It mixes OCP-specific organic embodiment content with a substrate-neutral evaluator/history identifiability counterexample. Split domains first; assign a new E-series identifier only if an independent experiment remains necessary.
- PR #76: **REAPPLY_BY_SCOPE**. Preserve useful KO/EN migration work, but do not bulk cherry-pick stale commits. Reapply meaning from current main and review workflow policy separately.

## Branch classification rule
Do not compress branch state into one enum.

- lifecycle: ACTIVE / OPEN_REVIEW / MERGED / SUPERSEDED / ARCHIVED / ABANDONED
- domain: CORE / WRONG_DOMAIN / CROSS_DOMAIN_POINTER / PRIVATE_R5 / LEGACY / DOMAIN_SPLIT_REQUIRED
- sync: CURRENT / DIVERGED / REBASE_REQUIRED / BEHIND_ONLY

Example: a funding branch previously merged into main can simultaneously be `MERGED + WRONG_DOMAIN + DIVERGED`.

## 2026-09-21 snapshot
- 58 branches
- 18 open Issues
- 8 open PRs

These counts are operational observations, not canonical repository invariants.

## P0 order
1. Maintain #71 publication block and rebuild gate
2. Split #68 by domain
3. Review whether the substrate-neutral evaluator/history counterexample remains in core research
4. Register a new E-series ID only if an independent experiment is actually needed
5. Reapply #76 bilingual migration by scope on current main
6. Classify all 58 branches on lifecycle/domain/sync axes
7. Link 18 open Issues and 8 open PRs to R0-R5 and claim→experiment→review/audit→decision lineage
8. Review unique content in #72/#69/#70/#67/#42

## Authority boundary
This document and `state/ACTIVE_RESEARCH_QUEUE_v0_1.json` are derived operational indexes. They do not override `REPOSITORY_NAVIGATION`, `EXPERIMENT_REGISTRY`, or `THEORY_VERSION_REGISTRY`.
