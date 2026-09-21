# Conversation / Context Recovery Protocol v0.2 — Open-World Candidate Generation First
### 2026-09-21 — English Original 2

Status: **ACTIVE RESEARCH-MEMORY SAFEGUARD / supersedes the 2026-09-20 v0.1 default**

v0.1 required multiple passes but its query axes were still strongly conditioned by the current Project Intersection ontology. This can create a recovery self-sealing loop: current concepts generate queries, queries recover similar past material, and missing unnamed material never enters the candidate set.

v0.2 requires `CAPTURE FIRST → CLASSIFY LATER`.

Separate:
- G: candidate generation / what becomes retrievable;
- E: evaluation and classification;
- R: rendering and storage.

`not recovered` does not identify low value; distinguish G-suppression, E-rejection, and R-omission.

Major recovery passes must preserve raw candidates before canonical comparison and deduplication. Use time-sliced retrieval, correction moments, metaphors/thought experiments, operational failures, reverse/negative searches, forced-menu category bypass, candidate-generation audits, ontology ablation, source inversion, and cross-domain transfer.

Execution stop rules do not stop discovery. Raw ideas may continue to accumulate while experiment/canon tracks remain resource-bounded.

Deduplicate only after capture. Track SAME_MECHANISM, PARTIAL_OVERLAP, DISTINCT_CAUSAL_MECHANISM, COUNTEREXAMPLE, TRANSLATION_LOSS, SUPERSEDED, or UNCLEAR.

Maintain a coverage ledger. Unless a literal exhaustive audit exists, never claim that past conversations contain no further important ideas. Say only that a specific pass found no additional candidates.

Promotion remains strict: operational statement, rival hypothesis, strongest counterexample, kill/failure condition, provenance/evidence boundary, and Korean Original 1.

Target policy: `wide discovery + narrow promotion`.

Current raw reservoir: `docs/recovery/OPEN_WORLD_RAW_CONVERSATION_DISCOVERY_RESERVOIR_v0_1_KO.md` and machine ledger `state/RAW_DISCOVERY_RESERVOIR_v0_1.json`.