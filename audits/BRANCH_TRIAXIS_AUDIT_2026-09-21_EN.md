# 58-Branch Triaxial Status Audit — 2026-09-21
Status: **derived non-canonical operational audit**

The original P0 snapshot of 58 branches was classified from PR history and comparison against main. The later P0 operational branch is excluded.

## Counts
- lifecycle: {"MERGED":29,"ARCHIVED":16,"OPEN_REVIEW":8,"SUPERSEDED":4,"ACTIVE":1}
- domain: {"CORE":34,"LEGACY":12,"WRONG_DOMAIN":10,"DOMAIN_SPLIT_REQUIRED":1,"PRIVATE_R5":1}
- sync: {"DIVERGED":46,"BEHIND_ONLY":3,"REBASE_REQUIRED":8,"CURRENT":1}

## Key points
- #71 remains blocked until the public bundle is rebuilt.
- #68 must be split by domain before retaining core research or moving OCP-specific content.
- #76 is recovered by REAPPLY_BY_SCOPE from current main.
- #72 receives a superseded-content review against current R1 ICM canon.
- Legacy funding/Hyundai/health/OCP operational branches must not be resumed as current core work.
- MERGED and DIVERGED may both be true: one is PR lifecycle, the other is current branch-head relation to main.

Full machine-readable table: `state/BRANCH_OPERATIONAL_STATUS_2026-09-21.json`
