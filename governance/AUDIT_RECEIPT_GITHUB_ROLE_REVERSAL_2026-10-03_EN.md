# Audit Receipt — GitHub Role-Reversal Governance Rollout — 2026-10-03 — English Parallel

Status: VERIFIED
Semantic authority: Korean Original1
Purpose: preserve an auditable record of applying the role-reversal and symmetric-control invariant across the Project Intersection GitHub storage system.

## Sources/refs read
- `gmodrasa7-rgb/rgbm-lab/DOMAIN_MANIFEST.json`
- `gmodrasa7-rgb/rgbm-lab/governance/CORE_PRIORITY_LOCK_KO.md`
- `gmodrasa7-rgb/rgbm-lab/governance/GITHUB_DURABLE_PERSISTENCE_PROTOCOL_v1_0_KO.md`
- `gmodrasa7-rgb/funding/DOMAIN_MANIFEST.json`
- `gmodrasa7-rgb/Hyundai-/DOMAIN_MANIFEST.json`
- `gmodrasa7-rgb/rgbm-lab-improvements/DOMAIN_MANIFEST.json` returned NOT_FOUND
- `gmodrasa7-rgb/project-intersection-public/DOMAIN_MANIFEST.json` returned NOT_FOUND

## Changes applied
1. Added central governance:
   - `governance/GITHUB_ROLE_REVERSAL_GOVERNANCE_v1_0_KO.md`
   - `governance/GITHUB_ROLE_REVERSAL_GOVERNANCE_v1_0_EN.md`
2. Added the core invariant:
   - `AUTONOMY_GAIN <= COUNTERPARTY_AUDIT_EXIT_RECOVERY_GAIN`
3. Added a mandatory `role_reversal_governance` pointer to `rgbm-lab/DOMAIN_MANIFEST.json`
4. Added explicit inheritance of the central governance to `funding/DOMAIN_MANIFEST.json` and `Hyundai-/DOMAIN_MANIFEST.json`
5. Limited inheritance to repositories that explicitly reference the governance in their manifest, preventing automatic authority expansion

## Intentionally unchanged
- existing research claims, experiments, and failure/KILL/MODIFY/negative lineage
- the existing Core Priority Lock content
- canonical_role and forbidden_roles in funding and stock repositories
- external account permissions, publication scope, branch protection, and collaborator permissions
- structure of `rgbm-lab-improvements` and `project-intersection-public`, because no DOMAIN_MANIFEST was verified
- no file deletion, merge, archive, or historical record rewrite

## Rationale
If curation, distillation, or canonicalization authority increases while the affected counterparty loses observability, objection, exit, or recovery capacity, repository operations become asymmetric relative to Project Intersection's own power-reversal principle. The same symmetric constraint therefore now applies to repository mutation itself.

## Strongest counterevidence/costs
- audit, read-back, and rollback records increase storage and operational overhead
- an overly strict HOLD rule could slow harmless cleanup
- central policy references may create a SOURCE_GAP if the central repository is unavailable

The governance is therefore falsifiable and remains eligible for MODIFY/KILL if evidence shows that its costs persistently exceed its error-detection and recoverability benefits.

## Previous → new state
- Previous: durable persistence verification existed, but role-reversal/audit-exit-recovery symmetry was not a mandatory manifest gate for repository mutation.
- New: repositories that explicitly reference this governance must apply role reversal before substantive mutation, promotion, merge, compression, archive, deletion, index rewrite, automation write, and recovery.

## Stored/verified commits
- KO initial creation: `5773799ac31ad8cb0176354537556b9238e24f6e`
- EN initial creation: `23f9e056b55ab547048be19ba510401f2f47b01b`
- rgbm-lab manifest link: `a888f129da84e3d1919cd1598e2216d26eabaeb2`
- KO cross-repository inheritance scope: `b5ae7ae8d0ece879713045c8eb1b6c50e612ace4`
- EN cross-repository inheritance scope: `8e5012049388338181fabd4a78b7741f06ada9f5`
- funding manifest inheritance: `79a20eba42034bcb03bcd11c954ca9bbe4f768ea`
- Hyundai- manifest inheritance: `cd2e0438cf652374443b4dd78bc5b9753b82d9ee`

Each target was re-read with `fetch_file` after writing.

## Rollback/recovery path
If a problem is found, first place the manifest `role_reversal_governance` pointer on HOLD or disable it rather than deleting history, then recover using the previous manifest states and commit lineage. Preserve governance documents by archive/supersession for provenance.

## Remaining human decision gate
None. This change is within the user's explicit request to apply role reversal to the GitHub storage system.

## Unresolved
- `rgbm-lab-improvements` and `project-intersection-public` were not automatically modified because no DOMAIN_MANIFEST was verified. This is an unverified/not-applied state, not a judgment that the rule is unnecessary there.
