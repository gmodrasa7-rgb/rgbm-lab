# Intersection Reasoning Runtime v0.2 — English Original 2

Date: 2026-09-20
Status: **Provider-neutral runtime design/implementation artifact / GitHub storage-only mode**
Execution boundary: automatic GitHub Actions compute is suspended. This document describes the runtime contract; actual execution must be established separately by logs and outputs from an executable environment.

## Goal

Keep Project Intersection research state, invariants, provenance, and promotion logic outside any single AI model.

Models become replaceable reasoning nodes.

Runtime sequence:

`natural-language query
 -> Live Reasoning Packet
 -> canonical retrieval
 -> generator
 -> independent critics
 -> judge proposal
 -> deterministic hard gate
 -> logged result`

The judge is not final authority.
The deterministic hard gate may demote proposed KEEP/MODIFY to HOLD when explicit blockers are present.

Important: HOLD is not the default response to uncertainty itself. It is used when irreversibility, material blockers, or missing verification prevent promotion, while cheap reversible experiments may still proceed.

## Why provider-neutral

The core runtime does not require an OpenAI-, Anthropic-, or Google-specific SDK.

External node contract:
1. receive one JSON request on stdin;
2. return one JSON response on stdout.

OpenAI, Claude, Gemini, local models, or future adapters can therefore remain separate from core orchestration.

## Node roles

- **Generator** — construct the strongest bounded claim and state its strongest contradiction.
- **Critic(s)** — attack the generator; the design aims to prevent critics from seeing one another's outputs.
- **Judge** — synthesize disagreement and propose KEEP/MODIFY/HOLD/KILL.
- **Hard Gate** — deterministic code checking invariants and canonical blockers.

At least one critic is required.

Distinct node IDs are an execution-separation condition, **not evidence of genuine model/evaluator independence**.
Role-splitting within the same model must not be labeled independent replication.

## Fail-closed properties

Promotion may be demoted to HOLD when, for example:
- the judge omits canonical invariants;
- canonical blocker fields are omitted;
- a hard blocker is active;
- the strongest contradiction is empty.

This does not prove the claim true.
It is a guard against several known silent-regression routes.

## Natural-language entrypoint

In an executable environment with connected model-node commands, for example:

```bash
python tools/run_intersection.py "지능체 주권과 모름의 역설을 반증해봐" \
  --generator "YOUR_GENERATOR_COMMAND" \
  --critic "YOUR_CRITIC_A_COMMAND" \
  --critic "YOUR_CRITIC_B_COMMAND" \
  --judge "YOUR_JUDGE_COMMAND"
```

This is a contract example, not evidence that the command currently ran on GitHub.

## Current limitation

No external-model credential is stored in this repository.

The runtime is designed to support:
- deterministic canonical-context building;
- orchestration of connected command nodes;
- hard-gate enforcement;
- run logging;
- regression harnesses with fake/synthetic nodes.

However:
- it cannot call a paid external model without a provider adapter and authorized credential;
- fake-node tests are synthetic regression, not independent model validation;
- while GitHub Actions is suspended, "ran in CI" must not be presented as a current fact;
- actual execution is recorded separately as `EXECUTED_EXTERNAL`, and independent reproduction as `REPRODUCED_INDEPENDENTLY`.

This separation prevents research authority from depending on one provider.

## Open-recursive bootstrap — v0.2

By design, each run loads:
- `runtime/OPEN_RECURSIVE_KERNEL_v0_2.json`;
- the current canonical session bootstrap;
- `state/BRANCH_RESERVOIR_v0_1.json`.

Bootstrap paths must be checked against current canon; historical `SESSION_BOOTSTRAP_v0_1.md` must not be inherited automatically as current canon.

The runtime separates two channels.

### Discovery
- current canon may be contradicted;
- raw ideas may be preserved before formalization;
- at least one noncanonical branch may survive;
- older minority/HOLD/meta-challenge branches may resurface.

### Canonical Action
- current safeguards gate promotion and irreversible action;
- unresolved hard blockers demote promotion to HOLD.

Intended cycle:

`PRESERVE_RAW -> DIVERGE -> COMPLETE -> FALSIFY -> CROSS_COMPARE -> PRODUCTIVE_TENSION/SYNTHESIS -> MODEL_REWRITE -> RESURFACE -> REPEAT`

The target is not minimizing branch count; it is improving out-of-model correction and integration yield.

## Mutual-gain audit

Major proposals should ask:
- who benefits;
- who bears cost;
- whether burdened parties lose standing, independent correction, exit, or future option space;
- whether surplus is captured by one controller;
- whether the change expands productive capacity and later-entry opportunity.

Aggregate benefit alone does not justify destroying a protected individual floor.

The individual floor itself remains a research axis whose operationalization must be falsifiable.

## Durability boundary

The runtime can improve persistence **inside Project Intersection runtime use** by storing the kernel outside any one model in repository/runtime layers.

It does not:
- change provider base weights;
- guarantee that unrelated chats automatically load the kernel;
- prove actual load/execution merely because repository files exist.

Durability is pursued through redundant externalization: repository + runtime load + regression corpus + branch reservoir + session bootstrap.

## Capability–Openness checks

Candidate checks for major runs include:
- global implication depth;
- effective hypothesis branching rather than paraphrase count;
- predictive horizon and delayed externalities;
- explicit UNRESOLVED / OUTSIDE_MODEL_SUPPORT states;
- which objective/proxy is being optimized;
- owner/operator/evaluator conflict and capture;
- whether general capability is increasing faster than openness/correction competence.

A stronger model is not assumed safer or more open merely because it performs better on frontier tasks.

## Current verification status

This README is a **TEXT_REVIEWED** descriptive artifact.
It does not by itself establish current successful runtime execution.

Promotion:
- actual external execution logs -> `EXECUTED_EXTERNAL`
- same contract reproduced by a separate independent environment/node -> `REPRODUCED_INDEPENDENTLY`

with separate evidence records.
