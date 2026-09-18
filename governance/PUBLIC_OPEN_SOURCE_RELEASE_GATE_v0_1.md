# Public Open-Source Release Gate v0.1

Date: 2026-09-18
Status: governance gate

## Purpose

Project Intersection should become public only when an external reader can inspect, criticize, reproduce, and contribute without receiving private operational data or being asked to accept the project's conclusions.

Public release is a research-quality transition, not a publicity event.

## Required gates before public release

### G1 — Privacy and domain separation

PASS only if:
- full-tree domain CI passes;
- no private personal, family, account, payment, or unrelated operational state is present;
- historical artifacts exposed publicly have been separately reviewed for privacy;
- public documentation does not point readers toward private workspaces.

### G2 — License decision

PASS only if:
- code license is explicit;
- documentation/data license is explicit where needed;
- third-party material is compatible with the chosen licenses;
- no file is described as open source while legal reuse terms remain undefined.

License choice remains a human/legal decision and is not auto-selected by this gate.

### G3 — Reproducibility

At least one narrow benchmark must have:
- clean setup instructions;
- pinned or declared dependencies;
- deterministic or documented stochastic controls;
- expected output;
- known failure modes;
- a clean-environment reproduction attempt.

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
- at least one reviewer not responsible for the original artifact should attempt to break the benchmark;
- unresolved criticism remains visible;
- failed replications are preserved.

This may initially be a human or genuinely heterogeneous external model review, but same-model role-play must not be labeled independent replication.

### G6 — Founder-independence

A reviewer should be able to:
- understand the target claim;
- reproduce one baseline;
- identify at least one meaningful weakness;
- propose one next test;

without private founder coaching.

### G7 — Contribution surface

Public repository must provide:
- CONTRIBUTING guidance;
- code-of-conduct rules;
- issue templates or clear issue categories for bug, replication, criticism, and hypothesis;
- provenance/attribution rules;
- correction and retraction policy;
- maintainer decision procedure.

### G8 — Claim restraint

Public materials must not claim:
- universal benefit to all humans or AIs;
- empirical validation from synthetic tests;
- scientific validation from CI success;
- truth from popularity, institutional attention, or external support;
- novelty unless the relevant literature comparison has been performed.

### G9 — Safety and misuse review

Before releasing a benchmark or tool:
- identify plausible misuse;
- remove secrets and private credentials;
- assess whether releasing details creates materially greater harmful capability;
- if necessary, release specification/results while withholding dangerous implementation details.

### G10 — Public impact baseline

Initialize public impact status honestly.

Reach, views, stars, citations, and discussion are not outcome-level benefit.

External benefit/harm status changes only through evidence recorded in the research impact ledger.

## Recommended first public surface

Do not lead with the entire philosophical/constitutional framework.

Lead with one or two narrow benchmark families that are:
- executable;
- falsifiable;
- legible to existing AI-safety researchers;
- useful even if the broader Project Intersection thesis fails.

Current candidates include open-world reasoning regression, irreversible-action error, and independent correction-path evaluation.

## Release states

PRIVATE
-> REVIEWER_SAFE
-> LIMITED_PUBLIC
-> OPEN_SOURCE_RESEARCH
-> COMMUNITY_MAINTAINED

Promotion requires evidence for the corresponding gates.

A lower release state is not failure. Premature public release that damages privacy, rigor, or reproducibility is a failure.

## Core rule

Open sourcing means giving outsiders real power to inspect and falsify the work, not merely permission to read it.
