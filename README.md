# Funding & Investment Operations

This `funding` branch is the canonical operational workspace separated from the RGBM research `main` branch.

## Layout

- `funding/` — grants, sponsorship, applications, submission packs, payout/KYC state, supporter operations, funding execution.
- `investment/` — portfolio state, Hyundai and other public-equity analysis, deleveraging, market-reward/forecast engines, investment-specific code and tests.
- `issues/` — archived operational issue history and migration notes.

## Boundary

This branch is **not research evidence**. Funding success, investment returns, application outcomes, or portfolio performance do not validate Project Intersection / RGBM scientific claims.

Sensitive material such as bank credentials, account identifiers, tax identifiers, ID images, passwords, payment tokens, or raw KYC data must never be committed.

## Canonical rule

New operational funding or investment artifacts go here. Do not reintroduce them into `main`.

Legacy branches:
- `split/funding-ops` — funding migration source archive.
- `split/hyundai-analysis` — investment migration source archive.

They are provenance only; this `funding` branch supersedes them as the active operational location.
