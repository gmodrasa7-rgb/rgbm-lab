# Repository Architecture — English Original 2

Canonical domains are physically separated:

- **Project Intersection / RGBM core research** — this repository, `gmodrasa7-rgb/rgbm-lab`
- **OCP organic-body research** — `gmodrasa7-rgb/rgbm-lab-improvements` (temporary physical name; rename target: `organic-continuity-platform`)
- **Funding operations** — `gmodrasa7-rgb/funding`
- **Stocks / Hyundai / portfolio analysis** — `gmodrasa7-rgb/Hyundai-`

Inactive:
- `gmodrasa7-rgb/-` — accidental placeholder; do not use.

## Placement rule

Put each new artifact in exactly one canonical domain.

- Coexistence logic, sovereignty, ICM theory, falsification, governance experiments → `rgbm-lab`
- Organic-body design, transition, human/AI adoption, OCP versions → OCP repository
- Grants, sponsorship, applications, funding state, payout/compliance operations → `funding`
- Real-world stocks, Hyundai, portfolio, credit, forecasts, market data → `Hyundai-`

Cross-domain links are allowed. Duplicate canonical copies are not.

## Research main

`main` contains claims, experiments, governance research, falsification tooling, reproducibility, negative results, and reviewer-safe research artifacts for Project Intersection / RGBM core research.

OCP is a separate research project and must not be added to `rgbm-lab/main` as a canonical copy.

## Current GitHub role — storage-only mode

As of 2026-09-20, GitHub Actions compute cannot be used as a normal verification mechanism.

GitHub is therefore currently used for:
- canonical storage
- version control and provenance
- preservation of KO Original 1 / EN Original 2
- experiment preregistration and storage of results/negative results
- preservation of code and reproduction procedures

GitHub Actions status is not used to approve current canon or decide research validity.
Actual computation and execution verification occur in an executable environment outside GitHub, and the resulting evidence is written back into the repository.

Detailed rule:
- `governance/GITHUB_STORAGE_ONLY_OPERATION_v0_1_2026-09-20_KO.md`
- `governance/GITHUB_STORAGE_ONLY_OPERATION_v0_1_2026-09-20_EN.md`

## Dormant validation specifications

The two workflows are retained as future-recovery validation specifications rather than deleted:
- `domain-boundary-ci`
- `research-ci`

Automatic push/PR triggers are removed and they are `workflow_dispatch` only.
They must not be automatically re-enabled until runner/compute recovery is independently confirmed.

Legacy non-research branches are provenance only. See `docs/LEGACY_BRANCH_POLICY_2026-09-18.md`.
