# Canonical Language and Paired-Document Policy v0.1
### 2026-09-20

## 1. Default rule

Every new canonical Project Intersection / RGBM document, and every major revision of an existing canonical document, should be maintained as a Korean/English pair.

- **Korean = Primary Canonical Original**
- **English = Secondary Canonical Original**

The English edition is not treated as a disposable auxiliary translation. It is a second canonical edition intended for independent reading, criticism, and replication by external researchers and AI systems.

If the two editions conflict semantically, the **Korean Primary Canonical Original governs**, and the English edition must be corrected to restore semantic equivalence.

## 2. File naming

Use the same basename and version, followed by a language suffix.

- `*_KO.md` — Primary Canonical Original
- `*_EN.md` — Secondary Canonical Original

Example:
- `AI_OPEN_WORLD_INTELLIGENCE_DEFICIT_OBJECTIVE_CAPTURE_v0_2_KO.md`
- `AI_OPEN_WORLD_INTELLIGENCE_DEFICIT_OBJECTIVE_CAPTURE_v0_2_EN.md`

Both files must carry the same version number.

## 3. Synchronization

For canonical changes:
1. Define the semantic change in the Korean primary original.
2. Synchronize the English secondary original in the same revision.
3. Verify that formulas, statuses, experiment conditions, and falsifiers match.
4. Preserve original technical terms where translation may introduce ambiguity.
5. The English edition may improve phrasing independently, but must not silently introduce a new norm or hypothesis absent from the Korean primary.

## 4. State files and runtime

JSON/runtime artifacts may remain language-neutral.

When they reference human-readable canonical documents, record both:
- `canonical_ko`
- `canonical_en`.

If runtime detects semantic conflict, Korean governs and the mismatch is logged as an error.

## 5. Legacy documents

Do not delete older unsuffixed files immediately.

On the next major revision:
- promote them to paired KO/EN canonical files;
- leave the old unsuffixed file as a legacy pointer to the new pair.

This preserves provenance.

## 6. Compact rule

> **Korean is the primary original; English is the secondary original. Both are canonical, but Korean governs semantic conflicts, and every important revision should maintain the KO/EN pair at the same version.**
