# Repository Architecture

Canonical domains are physically separated:

- **Research** — this repository, `gmodrasa7-rgb/rgbm-lab`
- **Funding operations** — `gmodrasa7-rgb/funding`

## Research main

`main` contains claims, experiments, governance research, falsification tooling, reproducibility, negative results, and reviewer-safe research artifacts.

## Enforcement

Two CI layers exist:
- `domain-boundary-ci` — fast scope/credential guard on every main push/PR.
- `research-ci` — full research, falsification, provenance, and reproducibility regression suite.

Legacy non-research branches are provenance only. See `docs/LEGACY_BRANCH_POLICY_2026-09-18.md`.
