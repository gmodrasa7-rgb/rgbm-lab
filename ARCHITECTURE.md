# Repository Architecture

Canonical domains are physically separated:

- **Research** — this repository, `gmodrasa7-rgb/rgbm-lab`
- **Funding operations** — `gmodrasa7-rgb/funding`
- **Stocks / portfolio / market analysis** — `gmodrasa7-rgb/Hyundai-`

## Research main

`main` contains claims, experiments, governance research, falsification tooling, reproducibility, negative results, and reviewer-safe research artifacts.

## Enforcement

Two CI layers exist:
- `domain-boundary-ci` — fast scope/credential guard on every main push/PR.
- `research-ci` — full research, falsification, provenance, and reproducibility regression suite.

Legacy funding/stock branches are provenance only. See `docs/LEGACY_BRANCH_POLICY_2026-09-18.md`.
