# Hyundai Migration Queue — 2026-09-18

Destination: `gmodrasa7-rgb/Hyundai-`

Current gate:
- destination visibility: **public** (must become private before sensitive portfolio/credit material is copied)
- GitHub App write access: **not granted** (write attempt returned HTTP 403)
- source of truth until gate clears: `rgbm-lab` branch `funding`

## Ready to migrate

### Analysis / decision documents
- `investment/HYUNDAI_DECISION_ENGINE_2026-09-14.md`
- `investment/HYUNDAI_FACTOR_ENGINE_v0_2_2026-09-17.md`
- `investment/DELEVERAGING_PLAN_2026-09-14.md`
- `investment/MARKET_REWARD_ENGINE_2026-09-14.md`
- `investment/MARKET_REWARD_UPDATE_2026-09-14_1300.md`
- `investment/PUBLIC_INFORMATION_ASYMMETRY_SCAN_2026-09-14.md`

### Sensitive portfolio context — migrate only after destination is private
- `investment/PORTFOLIO_SNAPSHOT_2026-09-14.md`

### Engine / tests
- `investment/engine/hyundai_factor_state.py`
- `investment/engine/hyundai_forecast_ledger.py`
- `investment/tests/test_hyundai_factor_state.py`
- `investment/tests/test_hyundai_forecast_ledger.py`

### Provenance
- historical Hyundai commits remain preserved in `rgbm-lab`
- legacy source branch: `split/hyundai-analysis`
- pre-domain-split archive: `archive/pre-domain-split-2026-09-18`

## Migration policy

1. Confirm destination private.
2. Confirm GitHub App write access.
3. Copy all listed files to `Hyundai-`.
4. Verify destination copies byte-for-byte where applicable.
5. Only after successful verification, remove active Hyundai copies from `rgbm-lab/funding` and replace them with a pointer to the dedicated repository.
6. Preserve legacy branches/commits as provenance; do not rewrite history.
