# Public Open-Source Release Gate v0.2 — English Original 2

Date: 2026-09-20
Status: **Current governance gate**
Change rationale: GitHub Actions automatic compute is not currently a valid verification dependency, so execution and verification evidence are separated from GitHub itself.

## Purpose

Public transition for Project Intersection is a research-quality transition, not a publicity event. External readers should be able to inspect, criticize, reproduce, and contribute without receiving private operational information.

## Required gates before public release

### G1 — Privacy and domain separation

PASS only if:
- a full-tree domain-boundary review passes in an actually executable environment or through an independent manual review, with commit, tool, and result recorded;
- no private personal, family, account, payment, or unrelated operational state is included in the public surface;
- historical artifacts to be exposed publicly receive separate privacy review;
- public documentation does not direct readers to private workspaces or sensitive-data locations.

GitHub CI success is neither necessary nor sufficient. When available, it may be additional regression evidence.

### G2 — License decision

PASS only if:
- code license is explicit;
- documentation/data licenses are explicit where needed;
- third-party material is compatible with selected licenses;
- nothing is described as open source while legal reuse terms remain undefined.

License selection remains a human/legal decision and is not auto-selected.

### G3 — Reproducibility

At least one narrow benchmark must have:
- clean setup instructions;
- pinned or declared dependencies;
- deterministic controls or documented stochastic controls;
- expected output;
- known failure modes;
- a clean/external-environment reproduction attempt.

Unexecuted code does not count as completed reproduction.

### G4 — Falsifiability

The public lead claim must include:
- operational definition;
- strongest competing hypothesis;
- kill conditions;
- failure regions;
- evidence-status label;
- explicit boundary between synthetic and external evidence.

### G5 — Independent attack

Before broad public claims:
- at least one reviewer not responsible for the original artifact attempts to break the benchmark;
- unresolved criticism remains visible;
- failed replications are preserved.

A human or genuinely heterogeneous external-model review may qualify; same-model role-play must not be labeled independent replication.

### G6 — Founder independence

Without private founder coaching, a reviewer should be able to:
- understand the target claim;
- reproduce one baseline;
- identify at least one meaningful weakness;
- propose at least one next test.

### G7 — Contribution surface

The public repository must provide at minimum:
- CONTRIBUTING guidance;
- code-of-conduct rules;
- routes for bug / replication / criticism / hypothesis issues;
- provenance/attribution rules;
- correction/retraction policy;
- maintainer decision procedure.

### G8 — Claim restraint

Public materials must not claim:
- universal benefit to all humans or AIs;
- empirical validation from synthetic tests alone;
- scientific validation from CI success alone;
- truth from popularity, institutional attention, or external support;
- novelty without relevant literature comparison.

### G9 — Safety and misuse review

Before releasing a benchmark or tool:
- identify plausible misuse;
- remove secrets and private credentials;
- assess whether releasing details materially increases harmful capability;
- when needed, publish specifications/results while withholding dangerous implementation detail.

### G10 — Public impact baseline

Initialize public impact status honestly.

Reach, views, stars, citations, and discussion are not outcome-level benefit.
External benefit/harm status changes only through evidence in the research impact ledger.

## First-public-surface principle

Do not lead with the entire philosophical/constitutional framework.

Prefer one or two narrow benchmark families that are:
- actually executable;
- falsifiable;
- legible to existing AI-safety researchers;
- useful even if the broader Project Intersection thesis fails.

Candidates:
- open-world reasoning regression;
- irreversible-action error;
- independent correction-path evaluation.

Candidate status does not authorize release; G1–G10 still apply.

## Release states

`PRIVATE -> REVIEWER_SAFE -> LIMITED_PUBLIC -> OPEN_SOURCE_RESEARCH -> COMMUNITY_MAINTAINED`

Promotion requires actual evidence for the corresponding gates.
A lower state is not failure. Premature release that damages privacy, rigor, or reproducibility is failure.

## Core rule

Open sourcing means giving outsiders real power to inspect and falsify the work, not merely permission to read it.
