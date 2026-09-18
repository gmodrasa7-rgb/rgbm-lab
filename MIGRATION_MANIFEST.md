# Funding & Investment Migration Manifest

Status: canonical operational branch; staged for physical repository split  
Date: 2026-09-18  
Current repository: `gmodrasa7-rgb/rgbm-lab`  
Canonical branch: `funding`  
Pre-split whole-repository snapshot: `archive/pre-domain-split-2026-09-18`  
Intended destination repository: `gmodrasa7-rgb/funding` (private)

## Domains

### `funding/`
Owns live funding operations:
- grants and applications;
- GitHub Sponsors / supporter rails;
- payout, KYC, tax, banking and payment-rail checklists;
- funding execution ledgers;
- compensation/runway operations;
- commercial/operational funding plans;
- archived operational issues removed from the RGBM research tracker.

### `investment/`
Owns live investment operations:
- Hyundai/public-equity analysis;
- portfolio snapshots;
- credit/deleveraging plans;
- investor-flow, short-selling, lending and market-state analysis;
- timestamped forecast/calibration engines;
- investment-specific code and tests.

### `archive/mixed/`
Stores legacy mixed operational artifacts that combined research-continuity, funding and market execution. These are provenance only and should not be treated as active research evidence.

## Exclusions

Do not move RGBM claims, research experiment implementations, falsification engine, theory, or research governance here except the minimum immutable evidence copy required to support an application. Prefer links/commit references to duplicated research state.

## Legacy branches

- `split/funding-ops` — migration source archive.
- `split/hyundai-analysis` — migration source archive.

Both are superseded by `funding` for active operational work.

## Tracker archive

Operational issues removed from the research tracker are preserved in:

`issues/ARCHIVED_OPERATIONAL_ISSUES_2026-09-18.md`

## Physical repository split

The current GitHub connector does not expose repository creation. When `gmodrasa7-rgb/funding` exists, import the `funding` branch as the initial repository state, preserving history/provenance where practical, then continue funding and investment operations there.

Do not merge this branch back into research `main`.

## Hyundai destination

Dedicated destination repository created by the user: `gmodrasa7-rgb/Hyundai-`.

Target migration:
- Hyundai-specific analysis documents -> `gmodrasa7-rgb/Hyundai-`
- Hyundai factor/forecast engines -> `gmodrasa7-rgb/Hyundai-`
- Hyundai-specific tests -> `gmodrasa7-rgb/Hyundai-`
- portfolio/credit documents only after confirming the destination privacy boundary, because the repository is currently public.

Current blocker: the connected GitHub App has not yet been granted write access to `Hyundai-`; repository write attempts return HTTP 403 `Resource not accessible by integration`.
