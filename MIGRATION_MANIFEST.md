# Hyundai Analysis Migration Manifest

Status: staged for physical repository split
Date: 2026-09-18
Source repository: `gmodrasa7-rgb/rgbm-lab`
Source branch: `split/hyundai-analysis`
Pre-split whole-repository snapshot: `archive/pre-domain-split-2026-09-18`
Intended destination repository: `hyundai-analysis-lab` (private)

## Domain

This branch owns Hyundai/market-analysis material only:

- Hyundai factor/decision engines
- price/flow/short/lending/forecast ledgers
- portfolio and deleveraging notes
- deterministic forecast scoring
- market-data provenance and bitemporal evaluation
- Hyundai-specific tests and archived issues

## Exclusions

Do not migrate Project Intersection/RGBM coexistence claims, research governance, funding operations, or unrelated personal operations here.

## Tracker archive

The Hyundai issue removed from the RGBM research tracker is preserved in:

`issues/ARCHIVED_HYUNDAI_ISSUE_46.md`

## Migration invariant

When a dedicated repository can be created, preserve this branch byte-for-byte as the initial import, then continue Hyundai analysis there. Do not merge this branch back into research `main`.
