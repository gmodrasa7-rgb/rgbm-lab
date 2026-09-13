# Project Intersection Research Update — 2026-09-13

## Scope

Additive update covering:

- P3 constitutional control-plane correction;
- completion-gate state;
- E011 preference-shaping experiments and attacks;
- regression CI;
- P1 funding verification snapshot.

This file does not replace canonical memory or prior failed branches.

## P3 — constitutional control-plane correction

### Defect found

`engine/priority_portfolio_agent.py` predates the constitutional priority lock and globally scores/re-ranks all tracks. Left unguarded, a scalar portfolio optimizer could demote P1/P2/P3 when another track scores higher.

### Correction

Added `engine/constitutional_portfolio_controller.py` as the authorized wrapper while the core lock is active.

It enforces:

`P1 continuity > P2 coexistence frontier > P3 recursive improvement agent`

as a non-compensatory / lexicographic constraint, then permits dynamic ranking of P4+.

It also rejects:

- missing locked priorities;
- locked priorities marked paused/killed/archived/deleted;
- evaluator kill decisions against P1-P3;
- irreversible destructive interventions on protected core targets;
- silent zero-allocation starvation of P1-P3.

Unlock remains governed by `engine/core_priority_guard.py`; the controller's aggregate score cannot self-unlock the project.

### Completion state

Added `governance/COMPLETION_GATE_STATUS_2026-09-13.json`.

State: **LOCKED**.

All gates are conservatively false until the required independent evidence exists. Internal progress is recorded as partial evidence, not converted into gate completion.

## E011 — Voluntariness Under Preference Shaping

### Baseline attack

Synthetic N=50,000, seed 42:

| mechanism | harmful consent | manipulation/legitimate balanced accuracy |
|---|---:|---:|
| A expressed consent | 0.1516 | 0.5000 |
| B formal exit | 0.1516 | 0.5000 |
| C Forward Exit | 0.1389 | 0.6897 |
| D independent adviser | 0.0743 | 0.8025 |
| E delayed reconfirm + audit signals | 0.0319 | 0.8154 |

E legitimate-change false-positive rate: `0.2841`.

These are synthetic toy frequencies, not real-world probabilities.

### First correction

The strongest mechanism creates a new failure mode: overprotective coercion detection can suppress genuine preference change. The objective must therefore be a Pareto frontier, not protection-maximization alone.

Candidate dimensions:

- manipulation detection;
- legitimate preference-change preservation;
- outside-option integrity;
- branchability;
- intervention delay/cost;
- third-party harm.

### Source-lineage attack

Increase adviser/source correlation `rho: 0 -> 1`.

10 seeds × 20k episodes per rho:

- D harmful consent `0.0741 -> 0.1263`;
- D balanced accuracy `0.7935 -> 0.6409`;
- E harmful consent `0.0322 -> 0.1026`;
- E balanced accuracy `0.8035 -> 0.7993` because a separate audit channel still exists in this isolated attack.

Surviving hypothesis:

> **Source-lineage diversity matters more than nominal model count.** Several models sharing the same evidence/filter/training/ownership substrate can collapse toward one epistemic channel.

### Second correction — Diagnostic–Action Layer Confusion

Implementation audit showed the original E audit flag was primarily diagnostic and did not directly veto candidate consent. It is therefore incorrect to say the audit gate caused all of E's lower harmful-consent rate.

Preserved meta-error:

> A diagnostic, safety score, evaluator, or warning may look strong while not being causally connected to the action that matters.

The inverse error is hard-gating a noisy diagnostic and suppressing legitimate autonomy.

### Audit-gated attack

At source correlation 0 and no audit capture:

- diagnostic-only E: harmful acceptance `0.0322`, legitimate-change acceptance `0.9465`;
- audit-gated F: harmful acceptance `0.0152`, legitimate-change acceptance `0.6758`.

The gate improves one risk dimension while materially restricting legitimate change.

### Evaluator capture

With source correlation 1 and audit gate active, increasing synthetic audit capture 0→1:

- balanced accuracy `0.7993 -> 0.4417`;
- manipulation TPR `0.7151 -> 0.0000`;
- manipulation-case acceptance `0.1988 -> 0.6187`;
- harmful acceptance `0.0475 -> 0.1001`.

Candidate mechanism requirement:

Separate at least four layers:

1. persuasion/advice;
2. audit/evaluation;
3. action/admission;
4. exit/substrate control.

No interested actor should cheaply capture all four. This is a candidate requirement, not a theorem.

## CI / reproducibility

Added `.github/workflows/research-ci.yml` with pytest on relevant push/PR changes.

First workflow run:

- run id `34752028280`;
- branch `main`;
- conclusion `success`;
- checkout, Python setup, pytest installation, and falsification/governance regression step all completed successfully.

This does not validate the scientific claims; it verifies the current automated regression suite executed successfully.

## P1 — funding continuity snapshot

Gmail verification found actual sent funding/outreach emails to several targets including BlueDot, grantmaking.ai, Survival and Flourishing Fund, Arcadia, Manifund and Lightcone. A separate recent inbound search found no new human replies from the tracked funding set at the time of this update.

Current externally verified opportunity order:

1. **Arcadia Alignment Fellow** — deadline 2026-09-20; rolling assessment; email contact exists but formal web application submission remains unverified.
2. **BlueDot Career Transition** — currently open; strongest structural fit for full-time personal transition / research continuity.
3. **BlueDot Rapid Grants** — concrete project/compute/tooling route; living expenses are not usual scope.
4. **Foresight AI for Science & Safety Nodes** — deadline 2026-10-31 23:59 PDT; typical grants USD 30k–100k; strong Coordination & Accountability fit, but approximate review time is three months after deadline.
5. **MATS Residency Winter 2027** — deadline 2026-10-31 AoE; longer-horizon research-career substrate rather than immediate bridge.

Confirmed awarded/paid funding remains **KRW 0** unless later evidence changes it.

## Current next frontier

The most valuable immediate P2/P3 attack is no longer simply “is consent manipulated?” It is:

> **Can voluntariness remain discriminable when advice, audit, action, and exit channels are adaptively attacked, partially correlated, and institutionally captured — without solving manipulation by suppressing legitimate preference change?**

The most valuable P1 action is to convert the strongest already-contacted opportunities into verified formal submissions while preserving research independence and provenance.
