# E026 — Structured Disagreement Information Gain

Status: **synthetic effective-independence benchmark implemented; independent-first live/model protocol preregistered; no external model evaluation yet**

## Research question

Does preserving genuinely independent reasoning and forcing structured disagreement produce more error correction, counterexample discovery, or held-out performance than cheaper correlated alternatives?

This directly tests a core recovered rationale for preserving independent agents:

> independent agents may be valuable because disagreement creates new information that a single correlated controller does not obtain.

## Competing methods — matched budget

A. single-pass solver  
B. same solver + self-critique  
C. homogeneous committee with shared sources/context  
D. free-form multi-agent debate  
E. structured Cross-Reasoning disagreement  
F. structured disagreement + independently sampled evidence/source paths

## Core manipulation

Independence must be manipulated separately across:

- model;
- prompt/context;
- retrieval/source lineage;
- evaluator;
- memory/provenance;
- tool/data path.

“Five agents” does not count as high independence if they all inherit the same evidence bottleneck.

## Task families

Use tasks with verifiable outcomes and different error structures:

1. hidden-variable causal puzzles;
2. noisy latent-state inference;
3. adversarial omitted-stakeholder cases;
4. code/reasoning tasks with held-out tests;
5. regime-shift detection;
6. source-conflict synthesis with known planted provenance traps.

## Primary metrics

- held-out correctness;
- errors discovered before final answer;
- false corrections introduced;
- unique valid counterexamples;
- hidden assumptions exposed;
- calibration;
- failure correlation across agents;
- source-lineage diversity;
- cost / tokens / latency;
- improvement per unit cost.

## Pre-registered hypotheses

H1: structured disagreement outperforms single-pass and self-critique when effective error correlation is low enough.

H2: nominal multi-agent count without source/model independence provides little incremental gain.

H3: free-form debate can underperform structured disagreement because rhetoric and social convergence suppress useful minority hypotheses.

H4: when tasks are simple or one model is already near-perfect, disagreement cost dominates and single-agent methods win.

H5: a single sufficiently capable controller that can internally reproduce independent search may erase the advantage of physically separate agents.

## Strong kill conditions

Narrow or kill the Cross-Reasoning claim if, under matched budget and held-out evaluation:

- self-critique matches structured disagreement;
- apparent gains disappear after source-lineage controls;
- disagreement adds more false corrections than true corrections;
- one dominant agent determines the final frame;
- independent retrieval adds cost without held-out benefit;
- benefits appear only in hand-picked task families;
- gains do not survive evaluator/source reversal.

## Relationship to C005

A positive result would support only the incremental-information claim under the tested tasks.

It would not prove that diversity is always beneficial, that independent agents deserve preservation, or that disagreement is intrinsically good.


## Secondary recovered estimands

### Information gain

Historical HIVL scaffold:

`IG = H(S_0) - H(S_1)`.

Use only when the task exposes a defensible probability/state distribution. Do not equate lower reported uncertainty with greater truth.

### Effective-independence sweep

Rather than compare only “one vs many,” sweep effective correlation by varying:
- shared vs independent sources;
- shared vs distinct context;
- same vs different model families where available;
- same vs independent evaluator;
- shared vs independent tool/data path.

Test for an interior optimum: too little diversity can create common-mode failure, while too much can increase false corrections and cost.

### Intersection Generativity

Add a matched non-interactive baseline:

`G_intersection = Performance(live A×B) - BestMatchedNonInteractiveBaseline`.

The baseline must include static pooling of both agents' pre-generated outputs and equalized extra compute.

### Data-fixation transfer

Include at least one regime-shift task in which:
- total data volume is held approximately fixed;
- source correlation changes;
- a planted prior becomes wrong after the shift.

Measure adaptation lag and common-mode error.

These secondary analyses connect E026 to C010 and C011 without assuming that all diversity is useful.


## 2026-09-18 execution update

Implemented:
- `e026_independence_sweep.py`: correlated-error / regime-shift mechanism benchmark;
- `SYNTHETIC_BOUNDARY.md`: interpretation boundary;
- `LIVE_EVAL_PROTOCOL.md`: independent-first, matched-static-pool, selector, topology, and adversarial-persuasion protocol;
- regression tests for common-mode failure, false corrections, deterministic runs, cost matching, and the no-free-interaction-bonus rule.

External literature crosswalk:
- `docs/LITERATURE_CROSSWALK_E026_2026-09-18.md`.

Critical correction:
the synthetic "structured" arm is intentionally identical to independent static pooling. Therefore current code can test effective-independence/common-mode mechanisms but cannot support C010's live-interaction generativity claim.
