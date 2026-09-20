# Bilingual Canonical Preservation Policy v0.1 — English Original 2

Date: 2026-09-20

Human-readable Project Intersection / RGBM research documents should maintain two canonical language versions:

- Korean Original 1: `*_KO.md`
- English Original 2: `*_EN.md`

Rules:
1. If one language file exists, its counterpart must also exist.
2. A file labeled `English Original 2` must contain the full text. A pointer alone must not masquerade as Original 2.
3. Superseded historical files may be explicit `Legacy pointer` files, but they must identify the current canonical pair.
4. Unsuffixed legacy English files may remain for compatibility and provenance. Once a `_KO/_EN` pair exists, that pair is the bilingual canonical representation.
5. Documents not yet migrated are counted as migration debt. The repository must not claim complete bilingual coverage until that debt reaches zero.
6. CI blocks missing counterparts, deceptive Original-2 pointers, and increases in migration debt.

The current debt ceiling and completion-claim state are recorded in
`governance/BILINGUAL_MIGRATION_STATUS_2026-09-20.json`.
