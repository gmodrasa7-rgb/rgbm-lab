# Reasoning Regression Gate v0.2 — Dual-Channel Anti-Closure
### 2026-09-20

Status: **mandatory research-workflow candidate / implementation spec**

## 1. Root-cause correction

v0.1 could itself become a closure mechanism because it asked new conclusions to pass the current invariant kernel before promotion without sharply separating:

- **hypothesis existence**, from
- **canonical deployment**.

That creates a risk:

`current invariants -> reject contradictory branch as regression -> fewer attacks on invariants -> stronger incumbent canon`.

v0.2 fixes this by introducing two channels.

## 2. Channel D — Discovery

Allowed:
- contradict current invariants;
- propose alternative ontologies;
- challenge the final-purpose decomposition;
- revive a previously KILLed hypothesis under new assumptions;
- create speculative branches with explicit uncertainty.

Required labels:
- DISCOVERY / META-CHALLENGE / HOLD / TEST.

Discovery artifacts:
- cannot authorize irreversible action;
- cannot be presented as canonical truth;
- must preserve assumptions and provenance.

The regression gate does **not** block a discovery artifact merely because it conflicts with current canon.

## 3. Channel C — Canonical Action

Any proposal that changes:
- canonical theory;
- governance;
- real allocation;
- irreversible action;
- standing;
- continuity;
- rights;
- deletion/merger;
- deployment policy

must pass the invariant kernel and the usual reversibility, weakest-node, evaluator-conflict, and claim-type checks.

Thus:

`contradiction with canon`
is allowed in Channel D,
but
`acting as though the contradiction is already validated`
is blocked in Channel C.

## 4. New mandatory checks

13. **Current-Model Sovereignty** — Is the present framework being used as the sole judge of whether a branch is worth exploring?
14. **Hypothesis/Action Separation** — Is a risky idea being suppressed merely because it would be unsafe to deploy?
15. **Branch Reconstruction** — If this branch is compressed or KILLed, can its assumptions, strongest result, and failure reason still be reconstructed?
16. **Meta-Challenge Availability** — Can the current invariant itself be challenged in a contained research lane?
17. **Integration Yield** — Are branches being recombined into higher-order variables, or merely accumulated/pruned?
18. **Ontology Diversity** — Do surviving branches depend on one decomposition/model family only?

## 5. KILL semantics

KILL means:
- refuted or dominated under stated assumptions;
- not promoted to canon.

KILL does not mean:
- erase file;
- erase provenance;
- erase the possibility of revival under different assumptions;
- count absence after deletion as supporting evidence.

## 6. Hard blockers for canonical promotion

Retain v0.1 blockers and add:
- present canon used as sole evidence that a contradictory branch is false;
- a META-CHALLENGE branch denied existence because it attacks an invariant;
- speculative research suppressed solely because deployment would be unsafe;
- branch deletion used to manufacture consensus;
- no external or independent route exists for challenging the kernel.

## 7. Metrics

Track:
- RegressionDetectedBeforeCommit
- RegressionDetectedByUserAfterCommit
- InvariantCoverage
- UserRescueRate
- OracleLeakCount
- SelfExceptionCount
- BranchesGenerated
- BranchesCompleted
- BranchesCrossCompared
- BranchesIntegrated
- MetaChallengesSurvived
- CanonRevisionsCausedByExternalBranches
- ClosureWarnings
- KilledBranchesPreserved

The target is **high integration yield**, not low branch count.

## 8. Authoring protocol

For canonical changes:
1. temporary branch;
2. proposed change;
3. review record;
4. hard blockers resolved;
5. PR;
6. checks;
7. merge only after review.

For discovery-only branches:
- preservation on a research branch is allowed before canonical approval;
- they must be clearly non-canonical;
- they must not alter real-world operating permissions.

This prevents the safety gate from becoming a thought gate.

## 9. Compact rule

> **Fail closed on irreversible action, not on hypothesis generation. Current invariants protect action while remaining attackable as theories.**
