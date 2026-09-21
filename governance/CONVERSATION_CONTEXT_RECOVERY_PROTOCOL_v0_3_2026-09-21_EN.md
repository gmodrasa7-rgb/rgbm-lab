# Conversation / Context Recovery Protocol v0.3 — Local Search Saturation Is Not Completeness
### 2026-09-21 — English Original 2

Status: **ACTIVE RESEARCH-MEMORY SAFEGUARD / supersedes v0.2 as default**

v0.3 keeps v0.2's `CAPTURE FIRST → CLASSIFY LATER` and G/E/R separation, and adds a correction for premature termination after a finite set of recovered themes.

## Pipeline
`Generation G → Candidate Set K → Evaluation E → Planning/Selection S → Rendering/Storage R`.

A missing output may reflect G-suppression, K-construction omission, E-rejection, S-omission, or R-omission.
Therefore `not observed != evaluated low != nonexistent`.

## RAW first
Preserve significant recovered material in the RAW reservoir before canonical comparison or deduplication. Mark summary recovery when exact original wording is unavailable.

Current reservoir:
- `../docs/recovery/OPEN_WORLD_RAW_CONVERSATION_DISCOVERY_RESERVOIR_v0_1_EN.md`
- `../state/RAW_DISCOVERY_RESERVOIR_v0_1.json`

## Heterogeneous retrieval axes
Do not treat failure of one query family as a termination signal. Mix non-equivalent candidate generators where possible: time slices, user corrections, analogies, operational/tool failures, reverse conditions, forced-menu bypass, ontology ablation, source inversion, cross-domain transfer, and general language unrelated to current project terminology.

The goal is not maximum query count but candidate generators with different correlated failure modes.

## Local Search Saturation
A recovery task may pause when:
- heterogeneous search axes repeatedly yield no additional high-information candidates;
- most new results map to already captured mechanisms;
- unresolved coverage is explicitly recorded; and
- the marginal value of further search is low relative to urgency, reversibility, causal reach, and failure cost.

Record this as **LOCAL_SEARCH_SATURATED**.

It does not mean complete recovery of all past conversation, completeness of the world's candidate space, or absence of further important ideas.

## Completeness claims
Do not use `COMPLETE`, `nothing else remains`, or equivalent unless:
- the accessible corpus is a demonstrably closed set;
- exhaustive processing coverage is verified;
- no image/voice/deleted/unindexed/summary-loss channels remain; and
- omission risk in the extractor itself has been independently audited.

Otherwise use **COVERAGE_UNRESOLVED**.

## Discovery stop versus execution stop
Experiment, canon-promotion, or implementation work may stop for resource reasons without blocking RAW capture. Conversely, a growing RAW reservoir does not require executing every branch.

Policy: `wide discovery + narrow promotion + bounded execution`.

## Prevent pluralist paralysis
Open-world reasoning does not require unlimited branching. Search burden should increase with irreversibility, causal reach, loss of independent recovery paths, uncertainty, and failure cost. Cheap, reversible, recoverable actions may proceed after bounded search. Imminent harm response must not be paralyzed by discovery.

## Repeated-error gate
If the user must repeatedly point out the same structural omission, treat it as a reasoning-regression or recovery-protocol failure candidate. Reopen the reservoir, use a different generator family, identify the loss stage G/K/E/S/R, and reassess mappings.

## Promotion gate
Promotion from RAW to theory/research requires at least an operational statement, hidden assumptions, rival hypothesis, strongest counterexample, failure/KILL condition, provenance/evidence boundary, and synchronized Korean Original 1 / English Original 2.

## Status terms
- `PASS_NO_NEW_CANDIDATE`: no new candidate in one pass.
- `LOCAL_SEARCH_SATURATED`: temporarily pause heterogeneous search under current cost/risk conditions.
- `COVERAGE_UNRESOLVED`: unsearched or inaccessible channels remain.
- `COMPLETE`: only after demonstrated exhaustive audit of a closed corpus.

Status: **KEEP / ACTIVE**. Modify or kill the protocol if it Goodharts candidate generation or creates disproportionate search cost.
