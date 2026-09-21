# Master TOC Five-Pass Recovery Plan — 2026-09-21 — English Original 2

Status: ACTIVE / PASS3_CORRECTED / PASS4_REOPENED / FAIL-CLOSED

Purpose: reduce semantic omissions in the Master TOC while avoiding interruption, conflict, and premature promotion caused by large batch edits.

## Five passes
1. Read-only comparison of the current canon, facet index, coverage matrix, prior R1–R5 audits, and the repository tree. **Complete.**
2. First-pass filtering of candidates that cannot be reduced to existing GAP A–Z or Facet F0–F16. Do not promote them to new theory. **Complete.**
3. Reverse-check shortlisted candidates against actual artifacts and classify KEEP / MERGE / HOLD / KILL. **Complete (corrected).**
4. Apply only KEEP/MERGE results to the Master TOC, Facet Index, and Coverage Matrix with minimal edits; synchronize Korean Original 1 first, then English Original 2. **Complete against corrected PASS 3.**
5. Final reverse audit for duplication, links, versions, Korean-English meaning preservation, TOC-to-file reachability, and preservation of unpromoted RAW material. **Complete against the corrected dependency chain.**

## Stop rules per pass
- One pass per user instruction.
- Re-check actual GitHub state at the end of every pass.
- Do not convert unobserved into absent.
- More candidate names are not progress; merge or kill candidates reducible to existing axes.
- Pass 1 does not modify the canonical TOC itself.

## Pass 1 confirmation
- Repository: gmodrasa7-rgb/rgbm-lab, main.
- Verified Master TOC, Facet Index, Research Axis Coverage Matrix, and Research Map.
- Reverse-scanned 711 Markdown artifacts and the main research/theory/governance/reviews/audits paths.
- Confirmed that R5 already identified omissions caused by a single hierarchical index and introduced the orthogonal facet index.
- Existing GAP A–Z mix candidate theory, integration, measurement, boundary, and execution debt; pass 2 will attack novelty and reducibility before adding anything.

Decision: PASS 1/5 COMPLETE.

## Pass 2 result — reducibility attack against existing axes
Status: **PASS 2/5 COMPLETE / NO NEW TOP-LEVEL GAP PROMOTED**

Reviewed against GAP A–Z, facets F0–F16, latent concepts LC-001–LC-024, completed bottom-up omission dispositions, and the graph-isolation audit.

Findings:
1. **New top-level GAP promotions: 0.** No latent item currently shows enough non-redundant information gain to justify extending the GAP alphabet.
2. Most LC items reduce to existing sections, GAPs, facets, or experiment lineages and remain MERGE candidates with provenance preserved.
3. Six items remain as within-axis candidates for direct source verification in pass 3:
   - LC-005 Productive Affect Signal
   - LC-010 Declarative–Causal Coupling Failure
   - LC-015 Incumbent Release Threshold
   - LC-016 Predation Return Ratio
   - LC-017 Coexistence Basin
   - LC-023 Universal-policy vs Individualized-node Collision
4. LC-012 remains a subtype of LC-010. Other metric-like items such as LC-018 remain operational children of existing axes rather than new top-level gaps.
5. A navigation defect was confirmed: GAP A–H exist in v0.1 prose but are not heading nodes at the same level as GAP I–Z. v0.2 must expose A–Z uniformly.

Boundary: this pass does not decide truth. Reducibility means merge-with-provenance, not deletion. Pass 3 must inspect the six retained candidates against their source artifacts and issue KEEP / MERGE / HOLD / KILL dispositions.

Verdict: **PASS 2/5 COMPLETE.**


## PASS 2 correction and result
- Reconfirmed that active Master TOC is v0.2 and v0.1 is the detailed reference layer; corrected the PASS 1 version identification.
- First-pass reducibility filter applied to LC-001..024.
- PASS 3 residual shortlist: LC-002, LC-005, LC-017, LC-023.
- New GAP/FACET labels: 0; canonical TOC edits: 0.

Decision: PASS 2/5 COMPLETE.

## [STALE CONCURRENT RESULT — SUPERSEDED] Pass 3 result — direct source cross-check
Status: **STALE — inconsistent with the final PASS 2 shortlist**

Direct comparisons covered the historical hypothesis reservoir against VIS/ACS, the 2026-09-13 integrity audit against the current runtime contract, the recovered Resource Constitution against PRC/self-interested coexistence/ELC-GSC, and the 2026-09-16 audit against current measurement protocols.

Dispositions:
- **LC-005 → MERGE.** The historical source forbids inferring subjective experience, while VIS/ACS already operationalizes a staged proto-affect candidate from observable valence/salience/action-control signatures.
- **LC-010 → KEEP_SUBAXIS.** The integrity audit contains repeated concrete declarative-versus-causal failures, and the current runtime still explicitly separates repository presence from actual loading/execution. Keep as a recurrent F4/F10 failure mode.
- **LC-015 → MERGE_WITH_PRC / HOLD_METRIC.** PRC already captures survivable rank loss. IRT remains an unresolved threshold metric beneath PRC.
- **LC-016 → MERGE_WITH_SELF_INTERESTED_COEXISTENCE_AND_ELC / HOLD_METRIC.** The predation-versus-cooperation comparison is already represented by the self-interest decomposition and ELC/GSC; the recovered source explicitly says the exact formula was not recovered.
- **LC-017 → KEEP_SUBAXIS / HOLD_MODEL.** Existing canon lists competing attractors and conditions but does not model a state-space basin boundary or stability criterion. A non-redundant dynamic-model residue remains.
- **LC-023 → KEEP_SUBAXIS / HOLD_MEASUREMENT.** The source reports an observable policy-interaction pattern without claiming a hidden mechanism. VIS/ACS does not identify universal-policy override itself, so a dedicated measurement problem remains.

Result: new top-level GAPs **0**; merges LC-005/015/016; retained within-axis candidates **LC-010/017/023**; externally validated promotions **0**.

Verdict: **PASS 3/5 COMPLETE.**


## [STALE — REVALIDATION REQUIRED] Pass 4 result — minimal integration
Status: **REOPENED — must be revalidated against corrected PASS 3**

- New top-level GAPs added: 0.
- LC-010 / LC-017 / LC-023 were linked only as within-axis candidates across Master TOC v0.2, Facet Index, and Coverage Matrix.
- Merge destinations for LC-005 / LC-015 / LC-016 were recorded to preserve provenance.
- Korean Original 1 was updated first, then English Original 2 was synchronized.
- Master TOC v0.1, the latent reservoir, and the bottom-up queue were preserved.

## [STALE — REVALIDATION REQUIRED] Pass 5 result — final reverse audit
Status: **REOPENED — rerun after PASS 4 revalidation**

Checks:
- Current path set: **976**
- Five-part queue: **254 / 234 / 225 / 117 / 146 = 976**
- Missing repository-local references from Master TOC v0.2: **0**
- LC-010/017/023 and merged LC-005/015/016 are reachable in Master KO/EN + Facet KO/EN + Coverage KO/EN.
- v0.1 KO/EN, latent reservoir KO/EN, and the bottom-up omission queue remain preserved.
- The relation graph v0.1 still reflects a 944-artifact baseline, so semantic-complete status is prohibited.

Final disposition:
- **Five-pass recovery: PASS**
- **Five-part structural coverage: COMPLETE at the current 976-path snapshot**
- **Full semantic mapping/relation graph: IN_PROGRESS**
- Do not promote v0.2 to semantic-coverage complete or project-complete.


## Corrected PASS 3 — authoritative dependency state
- Cause: concurrent commits advanced PASS 3–5 using an intermediate shortlist immediately after PASS 2.
- Correct final PASS 2 shortlist: LC-002 / LC-005 / LC-017 / LC-023.
- MERGE: LC-002, LC-005.
- KEEP_SUBAXIS + HOLD: LC-017, LC-023.
- New top-level GAP/FACET: 0.
- Prior concurrent PASS 4/5 completion claims are reopened.
- Detail: audits/MASTER_TOC_5_PASS_RECOVERY_PASS3_CORRECTED_2026-09-21_EN.md

Decision: PASS 3/5 CORRECTED COMPLETE. PASS 4 PENDING REVALIDATION.


## Corrected PASS 4 integration — authoritative state
- Input: corrected PASS 3 LC-002 / LC-005 / LC-017 / LC-023.
- MERGE: LC-002 → UFER + Information Diversity/Data Fixation; LC-005 → Interest/Boredom/Resonance + VIS/ACS/F14.
- KEEP_SUBAXIS + HOLD: LC-017, LC-023.
- Master TOC v0.2 / Facet Index / Coverage Matrix no longer count the prior concurrent LC-010/015/016 dispositions as corrected PASS 3 residuals.
- LC-010/015/016 records remain preserved as provenance.
- Korean Original 1 was updated first, then English Original 2.
- The directly observed tree at PASS 4 close is 980 paths; synchronization of the 976-path inventory/semantic queue is deferred to PASS 5.
- Detail: audits/MASTER_TOC_5_PASS_RECOVERY_PASS4_CORRECTED_2026-09-21_EN.md

Decision: PASS 4/5 COMPLETE. PASS 5 PENDING.


## Corrected PASS 5 final reverse audit — authoritative state
Status: **PASS 5/5 COMPLETE / STRUCTURAL RECOVERY CLOSED / SEMANTIC MAPPING OPEN**

Checks:
- Corrected PASS 3→4 dependency is consistent: LC-002/005 MERGE; LC-017/023 KEEP_SUBAXIS+HOLD.
- Explicit repository-local references in Master/Facet/Coverage resolve within the checked scope with zero missing paths.
- Korean Original 1 and English Original 2 preserve the same dispositions and interpretation boundaries for all four candidates.
- v0.1 KO/EN, latent-concept reservoir KO/EN, bottom-up omission queue, and corrected PASS 3/4 audit records remain preserved.
- Current structural path set: **980 = 254 / 234 / 229 / 117 / 146**.
- Part 3 regenerated as **229 paths = [R] 58 / [U] 171**.
- ARTIFACT_INVENTORY_v0_2 and SEMANTIC_MAPPING_QUEUE_v0_2 are resynchronized to this 980-path set.
- relation graph v0.1 remains a 944-artifact baseline; semantic-complete status is prohibited.

Final disposition:
- **Five-pass recovery: PASS**
- **Current path-set structural coverage: COMPLETE (980/980)**
- **Full semantic mapping / relation graph: IN_PROGRESS**
- New top-level GAP/FACET: 0
- External/real-world evidence promotions: 0

The recovery procedure closes; the research space does not.
