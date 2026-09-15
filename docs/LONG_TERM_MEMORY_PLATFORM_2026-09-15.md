# Project Intersection — Long-Term Memory Platform

**Snapshot:** 2026-09-15  
**Role:** cross-platform restoration protocol and routing map. This is an index/procedure, not a replacement for raw sources.  
**Repository:** `gmodrasa7-rgb/rgbm-lab` (private research workspace)

## 0. Purpose

Preserve enough durable context that a future session can reconstruct Project Intersection/RGBM research, decisions, experiments, corrections, funding state, tool state, and next actions without relying on one model session or one platform's memory.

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
- Gmail threads for external correspondence, funding/submission/payment/KYC state, when the task depends on them.
- Slack messages for live hypothesis/falsification/error logs when the task depends on them.
- Public primary sources for current external facts.

### Tier B — canonical recovery indexes

- GitHub: `docs/CANONICAL_RESEARCH_MEMORY_2026-09-13.md`.
- GitHub: `docs/PRESERVATION_MANIFEST_2026-09-13.json`.
- Google Drive: `/RGBM/00_CANONICAL/Project Intersection — Canonical Research Memory & Recovery Map — 2026-09-13`.
- Notion: `Project Intersection — Canonical Research Memory & Preservation Manifest v1.0`.

### Tier C — live state indexes

Recent commits/PRs/issues after the last canonical snapshot, current Notion decision pages, current Drive project folders, current funding state, current automation/task state, and current connector/tool access.

### Tier D — product/chat memory

Useful as a routing hint and convenience layer only. Never make it the sole source of research truth or the only copy of an important correction.

## 3. Platform and plugin routing

As of 2026-09-15 the connected working stack includes GitHub, Google Drive, Notion, Slack, Gmail, Firecrawl, Longbridge, and Public Equity Investing. Use each for a distinct job rather than copying everything everywhere.

| Surface | Primary role | Durable material |
|---|---|---|
| GitHub | executable source, reproducibility, audit lineage | code, experiments, tests, governance, claims, machine-readable manifests, commit/issue/PR history |
| Google Drive | platform-independent durable file store and recovery copy | canonical human-readable snapshots, originals, evidence, funding/career/recovery files |
| Notion | living concept/decision map and reusable workflows | research syntheses, decisions, corrections, indexes, task-scoped restoration skill |
| Slack | low-latency research/log stream | hypotheses, falsification/error observations, short operational logs; promote only durable findings |
| Gmail | external-state evidence | funding correspondence, application/submission/payment/KYC evidence, external decisions |
| Firecrawl | public web evidence acquisition | current primary/secondary web evidence; durable conclusions must cite/store provenance elsewhere |
| Longbridge / Public Equity Investing | market and listed-company research | market observations, issuer research, models and thesis evidence; keep prediction/decision audits separate |
| Automations | scheduled observation/execution prompts | current schedules and prompts are operational state, not scientific evidence by themselves |

Do not duplicate secrets, passwords, API keys, full bank/account numbers, authentication artifacts, or unnecessary sensitive personal data into cross-platform memory.

## 4. Context restoration boot sequence

For a new session or after context loss:

1. **Scope the task.** Determine whether the task concerns core research, funding, investment/Hyundai, career, evidence, or operations.
2. **Read the GitHub canonical memory and preservation manifest.** Restore invariants, experiment lineage, source pointers, and restoration order.
3. **Inspect repository changes after the canonical snapshot.** Read recent commits/PRs/issues and affected files before assuming the snapshot is current.
4. **Read the relevant Notion canonical/decision pages.** Treat them as living indexes; resolve conflicts against stronger primary provenance.
5. **Read Google Drive `RGBM/00_CANONICAL` and the task-specific folder** (`01_RESEARCH`, `02_FUNDING`, `03_EVIDENCE`, `04_CAREER`, recovery/archive as needed).
6. **Query Gmail or Slack only when the task requires external correspondence or live-log evidence.** Do not sweep personal data without task relevance.
7. **Check connector and automation state when operations depend on it.** Installed/connected does not prove a capability is currently callable, free, authorized, or producing valid data.
8. Build a compact restoration state with four buckets: `verified current facts / uncertain or stale / conflicts / next falsification or action`.
9. Perform the task.
10. Write back only durable changes to the appropriate source-of-record; do not create redundant snapshots for transient chatter.

## 5. Write-back routing

- New code, experiment, validator, machine-readable governance, reproducibility change -> **GitHub**.
- Durable concept synthesis, decision rationale, research map, reusable workflow -> **Notion**.
- Original document, evidence bundle, application/funding material, human-readable canonical recovery snapshot -> **Google Drive**.
- Short-lived hypothesis, observation, or coordination log -> **Slack**, then promote only if durable.
- External correspondence and its actual state transition -> **Gmail** plus a pointer/status record if long-term relevant.
- Stable user preference that improves future conversation routing -> **product/chat memory**, but also store project-critical rules outside product memory.

## 6. Control boundary

Broad internal search, analysis, drafting, versioned notes, private-branch changes, and non-destructive organization may proceed when they advance the project. The following remain explicit-approval actions unless the user has clearly authorized that exact action in the current context:

- deleting primary evidence, archives, or canonical history;
- changing sharing/permissions or making private material public;
- final external submissions, contracts, KYC/tax attestations, bank/payment activation, money movement, securities orders, or other irreversible external commitments;
- publishing private hypotheses, personal data, or sensitive recovery material.

The goal is high initiative without confusing reversible internal work with irreversible external authority.

## 7. Memory retention triggers

Create or update a durable record when at least one applies:

- a major experiment changes a claim status;
- a new failure mode, edge case, or correction changes future reasoning;
- a primary research invariant or governance rule changes;
- funding/application/payment state crosses a meaningful evidence-backed state boundary;
- a repository, plugin, connector, platform, or permission change alters the restoration path;
- an automation is added, retired, consolidated, or found to have schedule/prompt drift;
- a weekly/monthly audit finds a reusable error pattern.

Routine repetitions without new causal information should strengthen existing provenance rather than create duplicate records.

## 8. Current anchors observed on 2026-09-15

- Accessible GitHub research repository: `gmodrasa7-rgb/rgbm-lab`.
- Canonical GitHub recovery files: `docs/CANONICAL_RESEARCH_MEMORY_2026-09-13.md` and `docs/PRESERVATION_MANIFEST_2026-09-13.json`.
- Google Drive root for this project: `/RGBM`, with `00_CANONICAL`, `01_RESEARCH`, `02_FUNDING`, `03_EVIDENCE`, `04_CAREER`, `90_ARCHIVE`, `99_RECOVERY`.
- Notion living canonical page: `Project Intersection — Canonical Research Memory & Preservation Manifest v1.0`.
- Latest main-branch commit observed during this audit: `f9c7f97b2068f88ee5e1703166b4d677fc2869eb` (`funding: add Manifund 30-day bridge draft`). This is an audit anchor, not a promise that it remains latest later.
- Active automation set observed during this audit: `Intersection 통합 연구 루프`, `P1 자금·기회 감시`, `현대차 자본방어 결정엔진`, `주간 투자모델 감사`. A schedule/name mismatch was observed for `주간 투자모델 감사`: the title is weekly while the inspected recurrence was daily; treat as operational drift requiring explicit correction rather than silently rewriting history.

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

> Restore Project Intersection using the cross-platform memory protocol: read the GitHub canonical memory and preservation manifest, inspect changes since the snapshot, read the Notion living canonical page and Drive `RGBM/00_CANONICAL`, then use task-relevant Gmail/Slack/market/web sources. Report verified current state, conflicts, stale/unknown items, and the next falsification/action before continuing.

This file is a routing/recovery protocol. Scientific claims remain governed by their actual evidence and provenance.