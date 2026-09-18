# Project Intersection — Long-Term Memory Platform

**Snapshot:** 2026-09-15  
**Role:** cross-platform restoration protocol and routing map. This is an index/procedure, not a replacement for raw sources.  
**Repository:** `gmodrasa7-rgb/rgbm-lab` (private research workspace)

## 0. Purpose

Preserve enough durable context that a future session can reconstruct Project Intersection/RGBM research, decisions, experiments, corrections, research-tool state, and next falsification steps without relying on one model session or one platform's memory.

This platform MUST NOT claim that every historical chat transcript is permanently retrievable. It preserves canonical summaries, source pointers, provenance, version history, and task-specific primary evidence so missing conversational context can be rebuilt honestly.

## 1. Preservation law

1. Raw primary sources are never replaced by a summary.
2. Conflicts are preserved and resolved explicitly; never silently average or merge incompatible histories.
3. Negative results, failed experiments, embarrassing errors, retractions, and correction paths remain recoverable.
4. Durable claims should retain the chain:
   `claim -> source/provenance -> rival -> test -> result -> correction -> current status -> next falsification`.
5. `not retrieved != did not exist` and `not remembered != disproven`.
6. New canonical snapshots are additive/versioned.

The research invariants and priority locks remain governed by the existing canonical memory, preservation manifest, governance, theory, claims, experiment, issue/PR, and audit artifacts. This protocol does not weaken them.

## 2. Source-of-truth hierarchy

### Tier A — primary provenance
Use these to resolve factual conflicts.

- GitHub code, commits, issues, pull requests, workflow runs, experiment outputs, governance files, and audit lineage.
- Original Google Drive files and dated recovery artifacts.
- Original Notion decision/research pages when they are the native decision record.
- Gmail threads only when they contain research-review, collaboration, or publication correspondence needed for provenance.
- Slack messages for live hypothesis/falsification/error logs when the task depends on them.
- Public primary sources for current external facts.

### Tier B — canonical recovery indexes

- GitHub: `docs/CANONICAL_RESEARCH_MEMORY_2026-09-13.md`.
- GitHub: `docs/PRESERVATION_MANIFEST_2026-09-13.json`.
- Google Drive: `/RGBM/00_CANONICAL/Project Intersection — Canonical Research Memory & Recovery Map — 2026-09-13`.
- Notion: `Project Intersection — Canonical Research Memory & Preservation Manifest v1.0`.

### Tier C — live state indexes

Recent commits/PRs/issues after the last canonical snapshot, current Notion research-decision pages, current research Drive folders, current research automation/task state, and current connector/tool access.

### Tier D — product/chat memory

Useful as a routing hint and convenience layer only. Never make it the sole source of research truth or the only copy of an important correction.

## 3. Platform and plugin routing

As of 2026-09-15 the connected working stack includes GitHub, Google Drive, Notion, Slack, Gmail, Firecrawl, Longbridge, and Public Equity Investing. Use each for a distinct job rather than copying everything everywhere.

| Surface | Primary role | Durable material |
|---|---|---|
| GitHub | executable source, reproducibility, audit lineage | code, experiments, tests, governance, claims, machine-readable manifests, commit/issue/PR history |
| Google Drive | platform-independent durable file store and recovery copy | canonical human-readable snapshots, originals, research evidence, recovery files |
| Notion | living concept/decision map and reusable workflows | research syntheses, decisions, corrections, indexes, task-scoped restoration skill |
| Slack | low-latency research/log stream | hypotheses, falsification/error observations, short operational logs; promote only durable findings |
| Gmail | external research-state evidence | reviewer, collaborator, publication, or institutional-research correspondence |
| Firecrawl | public web evidence acquisition | current primary/secondary web evidence; durable conclusions must cite/store provenance elsewhere |
| Automations | scheduled observation/execution prompts | current schedules and prompts are operational state, not scientific evidence by themselves |

Do not duplicate secrets, passwords, API keys, full bank/account numbers, authentication artifacts, or unnecessary sensitive personal data into cross-platform memory.

## 4. Context restoration boot sequence

For a new session or after context loss:

1. **Scope the task.** Confirm that the task belongs to core research, evidence, reproducibility, or research governance. Funding/business/market-analysis tasks use their separate operational repositories.
2. **Read the GitHub canonical memory and preservation manifest.** Restore invariants, experiment lineage, source pointers, and restoration order.
3. **Inspect repository changes after the canonical snapshot.** Read recent commits/PRs/issues and affected files before assuming the snapshot is current.
4. **Read the relevant Notion canonical/decision pages.** Treat them as living indexes; resolve conflicts against stronger primary provenance.
5. **Read Google Drive `RGBM/00_CANONICAL` and research-specific folders** (`01_RESEARCH`, `03_EVIDENCE`, recovery/archive as needed).
6. **Query Gmail or Slack only when the task requires external correspondence or live-log evidence.** Do not sweep personal data without task relevance.
7. **Check connector and automation state when operations depend on it.** Installed/connected does not prove a capability is currently callable, free, authorized, or producing valid data.
8. Build a compact restoration state with four buckets: `verified current facts / uncertain or stale / conflicts / next falsification or action`.
9. Perform the task.
10. Write back only durable changes to the appropriate source-of-record; do not create redundant snapshots for transient chatter.

## 5. Write-back routing

- New code, experiment, validator, machine-readable governance, reproducibility change -> **GitHub**.
- Durable concept synthesis, decision rationale, research map, reusable workflow -> **Notion**.
- Original research document, evidence bundle, and human-readable canonical recovery snapshot -> **Google Drive**.
- Short-lived hypothesis, observation, or coordination log -> **Slack**, then promote only if durable.
- External research correspondence and its actual state transition -> **Gmail** plus a pointer/status record if long-term relevant.
- Stable user preference that improves future conversation routing -> **product/chat memory**, but also store project-critical rules outside product memory.

## 6. Control boundary

Broad internal search, analysis, drafting, versioned notes, private-branch changes, and non-destructive organization may proceed when they advance the project. The following remain explicit-approval actions unless the user has clearly authorized that exact action in the current context:

- deleting primary evidence, archives, or canonical history;
- changing sharing/permissions or making private material public;
- final external research submissions, contracts, permission changes, or other irreversible external commitments; operational finance/market actions are outside this protocol;
- publishing private hypotheses, personal data, or sensitive recovery material.

The goal is high initiative without confusing reversible internal work with irreversible external authority.

## 7. Memory retention triggers

Create or update a durable record when at least one applies:

- a major experiment changes a claim status;
- a new failure mode, edge case, or correction changes future reasoning;
- a primary research invariant or governance rule changes;
- a repository, plugin, connector, platform, or permission change alters the restoration path;
- an automation is added, retired, consolidated, or found to have schedule/prompt drift;
- a weekly/monthly audit finds a reusable error pattern.

Routine repetitions without new causal information should strengthen existing provenance rather than create duplicate records.

## 8. Current anchors observed on 2026-09-15

- Accessible GitHub research repository: `gmodrasa7-rgb/rgbm-lab`.
- Canonical GitHub recovery files: `docs/CANONICAL_RESEARCH_MEMORY_2026-09-13.md` and `docs/PRESERVATION_MANIFEST_2026-09-13.json`.
- Google Drive research root: `/RGBM`, using `00_CANONICAL`, `01_RESEARCH`, `03_EVIDENCE`, `90_ARCHIVE`, and `99_RECOVERY` for research continuity.
- Notion living canonical page: `Project Intersection — Canonical Research Memory & Preservation Manifest v1.0`.
- Repository chronology must be refreshed from GitHub at restoration time; dated commit anchors are not treated as current state.
- Non-research automation state is outside this research memory platform.

## 9. Anti-failure rules for future sessions

- Never state "I remember everything"; reconstruct from sources.
- Never treat a summary as stronger than its primary provenance.
- Never treat connector installation as proof of live access or valid output.
- Never call a private repository/publication public.
- Never convert green CI, synthetic results, model agreement, or repeated internal runs into external scientific validation.
- Never infer submission/acceptance/payment from a draft, inquiry, recommendation, or platform registration.
- Never optimize away the minimum substrate, provenance, correction path, outside option, or weakest-node tests protected by the core research invariants.

## 10. Minimal restoration instruction

A future session can start with:

> Restore Project Intersection using the cross-platform memory protocol: read the GitHub canonical memory and preservation manifest, inspect changes since the snapshot, read the Notion living canonical page and Drive `RGBM/00_CANONICAL`, then use task-relevant Gmail/Slack/web research sources. Report verified current state, conflicts, stale/unknown items, and the next falsification/action before continuing.

This file is a routing/recovery protocol. Scientific claims remain governed by their actual evidence and provenance.