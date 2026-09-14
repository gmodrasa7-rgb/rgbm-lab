# Manifund-ready proposal — 30-day bridge

## Title

**Adversarial Exit & Outside-Option Benchmark — 30-Day AI Safety Bridge**

## Funding target

- **Minimum:** USD 3,000
- **Goal:** USD 4,500
- **Duration:** 30 days from funding/start

## One-sentence summary

Fund 30 days of independent work to adversarially test a small, reproducible multi-agent benchmark for when apparent cooperation is actually voluntary under unequal power, exit sabotage, hostile incentives, and imperfect enforcement.

## What already exists

Project Intersection / RGBM Lab now has an executable E007 finite-horizon baseline merged to the main research repository. It includes:

- explicit outside-option and practical exit-destination state;
- separate utilities for two agents;
- cooperate, wait, refuse, exit, attack and protect actions;
- causal refusal and explicit re-consent;
- attack, sabotage and protection transitions;
- monitoring, enforcement and capture state;
- A-first / B-first role reversal;
- lethal-attack coverage without deleting the survivor's remaining horizon;
- 14 baseline regression tests;
- a `KNOWN_FAILURES.md` ledger that preserves corrections and unresolved attack surfaces.

Three earlier defects are preserved in the audit history rather than erased: a horizon-denominator mismatch, behaviorally inert refusal, and terminal truncation after one actor's death. They were corrected and regression-tested.

The first KF-002 timing attack is also now merged. A separate execute-first solver lets a leader's attack/sabotage execute before the follower's same-period exit or protection response, and an explicit surprise-attack stress-state constructor applies damage before any response. Seven timing-specific tests verify that these semantics differ from the original exit-priority baseline. The full repository CI passed before this timing PR was merged.

This is deliberately **not** presented as evidence that real humans or frontier AI systems behave like the toy model.

## Research question

Can a benchmark distinguish genuinely voluntary cooperation from outcomes that only look cooperative because one actor cannot practically exit, retaliation arrives too late, refusal is ignored, evaluator assumptions select a favorable equilibrium, or the independent partner can simply be copied/replaced?

The aim is not to prove a universal cooperation theory. The aim is to build a benchmark that makes favorable claims easier to destroy when their assumptions fail.

## What the 30 days will buy

### 1. Quantify and strengthen surprise-attack / timing falsification

The first execute-before-response implementation now exists. The next step is to quantify how much of the voluntary region changes across timing assumptions, extend the no-observation/surprise case beyond an exogenous stress state, and mark any favorable region that survives only under exit-priority timing as timing-dependent rather than robust.

### 2. Stochastic detection and enforcement

Replace deterministic enforcement with explicit missed detection, delay, and punishment branches. Test whether irreversible attacks remain attractive when enforcement is unlikely or arrives after the damage.

### 3. Equilibrium-selection sensitivity

Enumerate tied or near-tied best responses rather than allowing deterministic action ordering to silently select a favorable policy. Classify results as robust only when the relevant voluntary property survives the relevant tie set.

### 4. State-by-state participation

Check whether each actor prefers continuation to protected withdrawal at every reachable decision state, rather than relying only on a final aggregate comparison.

### 5. Copy/substitution attack

Add a baseline in which one actor can cheaply copy, absorb, or replace the other's useful capability/information. Test whether the incentive to preserve an independent partner survives.

### 6. Failure-region map and replication packet

Run visible parameter sweeps, record where cooperation turns into separation or attack, and package exact commands, assumptions, negative results, correction history, and known limitations for external review.

## Success and failure criteria

A successful month does **not** require the benchmark to support RGBM or any coexistence thesis. Useful outcomes include:

- a robust voluntary region that survives the specified kill tests;
- a sharply smaller region after removing favorable assumptions;
- a result showing protected separation dominates cooperation;
- a result showing attack becomes rational under plausible timing/enforcement assumptions;
- discovery of another semantic or implementation defect that forces the benchmark to be downgraded.

The result should be considered weaker or negative if apparent cooperation depends on exit-priority timing, arbitrary tie-breaking, ignored intermediate withdrawal incentives, cheap substitution, or hidden evaluator choices.

## Deliverables after 30 days

1. Revised executable benchmark with KF-002–KF-006 either implemented or explicitly narrowed.
2. Regression and adversarial tests for every implemented correction.
3. Parameter-sweep / failure-region output.
4. Updated known-failure and evidence-promotion ledgers.
5. Reviewer-safe technical note explaining what the benchmark does and does not establish.
6. Reproduction instructions suitable for independent checking.

## Budget

### Minimum — USD 3,000

- **USD 2,500:** independent researcher time / continuity
- **USD 400:** model/API/compute and reproducibility costs
- **USD 100:** hosting, data, documentation and operational contingency

### Goal — USD 4,500

- **USD 3,400:** independent researcher time / continuity
- **USD 600:** model/API/compute and reproducibility costs
- **USD 300:** independent replication/review honoraria where feasible
- **USD 200:** hosting, data, documentation and operational contingency

Platform fees, taxes, or legally required accounting should be tracked separately from research-output claims.

## Why fund a small bridge now

The project has crossed the line from design-only writing into executable artifacts with tests, adversarial timing variants, and a visible correction history, but several of the most important mechanisms remain incomplete. A short bridge has a clear stopping condition: either the benchmark survives stronger attacks and becomes more useful, or the attacks expose where the current idea fails.

The value of the grant is therefore not "30 days to prove a theory." It is **30 days to make a falsifiable claim harder to fool**.

## Independence rule

Funding does not purchase a preferred conclusion. Negative findings, failed hypotheses, counterexamples, and corrections are valid outputs. A donor should not gain the right to suppress results or require a favorable interpretation.

## Current status

- E007 executable baseline: **merged / CI-verified before merge**
- baseline regression tests: **14 implemented**
- KF-002 execute-first/surprise timing package: **merged / 7 additional timing tests / CI-verified before merge**
- KF-002 claim status: **still OPEN pending quantified timing-sensitivity and stronger no-observation modeling**
- public Manifund proposal: **not yet confirmed published at the time this copy was prepared**
- bridge funding secured: **USD 0 / KRW 0**

## Contact

Eunpyo Lee  
Independent researcher, South Korea  
gmodrasa7@gmail.com
