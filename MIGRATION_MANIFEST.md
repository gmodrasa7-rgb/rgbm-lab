# Funding Migration Manifest

Status: **COMPLETE**  
Date: 2026-09-18

Source repository: `gmodrasa7-rgb/rgbm-lab`  
Legacy source branch: `funding`  
Funding destination: `gmodrasa7-rgb/funding` (private)  
Stock/investment destination: `gmodrasa7-rgb/Hyundai-` (private)

## Verification

- 49 operational funding files were copied from this branch to `gmodrasa7-rgb/funding`.
- Every copied file was verified by exact Git blob SHA equality before source removal.
- The source branch now contains only this manifest and a migration pointer README.
- Stock/investment active material was separately migrated to `gmodrasa7-rgb/Hyundai-`.
- `rgbm-lab/main` contains no active funding or stock-operation material under the tested search terms.

## Provenance

Historical commits and legacy branches remain available for auditability:
- `archive/pre-domain-split-2026-09-18`
- `split/funding-ops`
- `split/hyundai-analysis`
- normal Git history

These are provenance only, not active sources of truth.

## Canonical boundary

Research → `rgbm-lab/main`  
Funding → `funding/main`  
Stocks / investment → `Hyundai-/main`

Do not merge this branch back into research `main`.
