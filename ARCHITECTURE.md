# Repository Architecture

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

## Enforcement

Two CI layers exist:
- `domain-boundary-ci` — fast scope/credential guard on every main push/PR.
- `research-ci` — full research, falsification, provenance, and reproducibility regression suite.

Legacy non-research branches are provenance only. See `docs/LEGACY_BRANCH_POLICY_2026-09-18.md`.
