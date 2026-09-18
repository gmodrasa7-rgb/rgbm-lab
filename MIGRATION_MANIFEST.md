# Funding Operations Migration Manifest

Status: staged for physical repository split
Date: 2026-09-18
Source repository: `gmodrasa7-rgb/rgbm-lab`
Source branch: `split/funding-ops`
Pre-split whole-repository snapshot: `archive/pre-domain-split-2026-09-18`
Intended destination repository: `rgbm-funding-ops` (private)

## Domain

This branch owns live operational material only:

- grants and applications
- GitHub Sponsors / supporter rails
- payout, KYC, tax, banking and payment-rail checklists
- funding execution ledgers
- compensation/runway operations
- commercial/operational plans that are not research experiments
- archived operational issues removed from the RGBM research tracker

## Exclusions

Do not migrate RGBM claims, experiment implementations, falsification engine, theory, or research governance here except the minimum immutable evidence copy required to support an application. Prefer links/commit references to duplicated research state.

## Tracker archive

Operational issues removed from the research tracker are preserved in:

`issues/ARCHIVED_OPERATIONAL_ISSUES_2026-09-18.md`

## Migration invariant

When a dedicated repository can be created, preserve this branch byte-for-byte as the initial import, then continue operational work there. Do not merge this branch back into research `main`.
