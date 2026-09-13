# Project Intersection — Error Genesis & Edge-Case Reasoning Protocol

Date: 2026-09-13
Status: ACTIVE META-RESEARCH PROTOCOL
Purpose: convert observed implementation/reasoning failures into reusable edge-case generation rules.

This document is not a claim that the current system is reliable. It treats our own mistakes as negative training evidence for future reasoning, implementation, experiment design, and governance audits.

## 1. Why the recent errors were not random

The recent failures clustered around a small number of generative mechanisms. The important unit of learning is therefore not the individual bug but the **bug generator**.

Observed examples include:

- a boolean or label standing in for the evidence it was supposed to summarize;
- a diagnostic rule existing without being coupled to selection/action;
- `reversible=True`, `safety_necessity=True`, `independent_external=True`, or a scale-stage label being treated as if the underlying causal condition had been established;
- normalized resource shares hiding absolute starvation;
- a benchmark being called held-out after it had already influenced selection;
- different policy arms being compared on different policy-dependent denominators;
- a shared random seed being mistaken for a genuinely paired comparison;
- an `aggressing` label being treated as a necessity finding;
- a generic list validator shadowing the more important reviewer-lineage independence invariant;
- tests depending on exact exception prose rather than semantic failure class;
- internal generation count automatically producing an `external replication` stage label.

The repeated pattern is **representation–causality substitution**: an easy-to-store symbol gradually takes the place of the harder real-world relation it was meant to indicate.

## 2. Root-cause taxonomy

### R1 — Representation–Reality Substitution

A field, score, status, stage, label, count, or boolean is treated as the thing itself.

Examples:
- `independent_external=true` substituted for independent evidence lineage;
- `S5_external_replication` substituted for actual external replication;
- `safety_necessity=true` substituted for reviewed necessity evidence;
- `reversible=true` substituted for causal reversibility.

Why it happens:
- symbolic states are cheap to manipulate;
- validators naturally check syntax before causal provenance;
- once a label is introduced, downstream code tends to trust it.

Counter-rule:
> For every important label L, ask: **what artifact, causal event, independent source, or state transition makes L true?** If the answer is “the caller set L,” the design is incomplete.

### R2 — Declarative–Causal Decoupling

A rule is present in documentation or code but does not constrain the actual action path.

Examples:
- `meta_kill_conditions()` existed but was not called by candidate selection;
- a warning metric was credited as safety without affecting the action;
- “separate necessity review required” existed before a typed review path existed.

Counter-rule:
> Trace every protection as `observation -> judgment -> action gate -> state transition`. A rule that cannot be found on this path is advisory, not protective.

### R3 — Local Patch Accretion / Global Invariant Loss

A patch fixes the nearest failure while silently creating inconsistency with another layer.

Examples:
- protecting P1-P3 but leaving existential actions possible against P4+;
- making the priority lock strong while allowing evidence destruction after unlock;
- adding relative floors without absolute continuity floors;
- adding a generic validator that accidentally made a more specific independence check unreachable.

Why it happens:
- sequential repair focuses attention on the failing branch;
- new constraints are added without recomputing the whole state machine.

Counter-rule:
> After every patch, rerun **upstream, downstream, sibling, inverse, and post-condition** audits. Do not only rerun the branch that failed.

### R4 — Validation-Order Shadowing

A broad validator fails first and prevents a more semantically important invariant from ever being observed.

Examples found in the latest CI:
- generic uniqueness validation caught duplicate reviewer lineage before the dedicated independence rule;
- generic “promotion requires KEEP” caught a killed claim before the specific “KILL cannot be re-promoted” rule.

Risk:
- dead invariants exist in source code but never execute;
- tests appear to cover a rule while actually exercising another rule;
- error analysis points to the wrong cause.

Counter-rule:
> Order validation by **semantic precedence**, not coding convenience: terminal/hard invariants first, then identity/lineage, then structural shape, then generic formatting. Tests should verify stable semantic error codes, not incidental prose.

### R5 — Fail-Open Defaults and Silent Repair

Missing or invalid inputs are converted into plausible values instead of remaining unknown/invalid.

Examples:
- clamping NaN/out-of-range scores;
- inventing removal regret without evaluating the remove branch;
- missing reactivation capacity becoming zero;
- zero/negative budget being normalized instead of declared infeasible.

Counter-rule:
> Missing evidence is `UNKNOWN`, not zero; invalid measurement is `INVALID`, not clipped; absent branch evaluation is `NOT EVALUATED`, not imputed.

### R6 — Scalar Compression of Non-Compensatory Constraints

A weighted score allows strength on one dimension to compensate for a hard failure on another.

Examples:
- resource/effectiveness benefits threatening to compensate for continuity destruction;
- choosing a single E011 policy winner despite a real Pareto frontier;
- using aggregate utility where individual survival/autonomy/exit are admissibility constraints.

Counter-rule:
> Separate **admissibility constraints** from **optimization objectives**. First satisfy hard floors; only then optimize within the admissible set.

### R7 — Relative/Absolute Collapse

A ratio looks healthy while the absolute substrate collapses.

Example:
- “P1 receives 1%” remains true even if total budget falls by 100x.

Counter-rule:
> Any continuity/resource claim must ask both `share of total?` and `absolute amount sufficient for function?`.

### R8 — Time and Lineage Blindness

A state is treated as static even though previous use changes its epistemic role.

Examples:
- a holdout set used for policy selection remained labeled holdout in the next generation;
- renamed benchmark clones crossed train/validation boundaries;
- reviewer names differed while source lineage was shared;
- archive survival was confused with live generative continuity.

Counter-rule:
> Every evaluation artifact has history. Once it influences design/selection, its status changes. Track **identity, ancestry, exposure history, controller, and derivation**, not only current name.

### R9 — Comparison-Set / Denominator Drift

Two systems report the same metric name but the populations underlying the metric differ.

Example:
- E011 manipulation-case acceptance used a manipulation-case definition partly determined by policy-specific signals/attacks, so D/E/F could be evaluated on different subsets.

Counter-rule:
> Before comparing A vs B, prove a **comparison contract**: same underlying world population, same eligibility rule, same denominator semantics, same measurement window, and explicitly modeled differences in observations/actions.

### R10 — Randomness Pairing Illusion

Using the same seed is assumed to mean the same stochastic world.

Example:
- policies consumed different numbers/order of random draws, so the same seed produced diverging downstream worlds.

Counter-rule:
> Pair stochastic comparisons by **named random variables / episode-level common world draws**, not merely by RNG seed. Separate world randomness, observation noise, policy randomness, and attacker-search randomness.

### R11 — Independence-by-Count / Independence-by-Name

Multiple reviewers/models/records are counted as independent without proving distinct causal information sources.

Examples:
- duplicate reviewer lineage under different IDs;
- multiple models sharing the same source/evaluator substrate;
- external evidence labels without external artifact lineage.

Counter-rule:
> Independence is a causal/source-lineage property, not a count property. Require distinct lineage evidence and model residual correlation where feasible.

### R12 — Stage/Progress Teleology

Later stage, more iterations, more complexity, or more intelligence is implicitly treated as stronger evidence.

Examples:
- automatic S4/S5 promotion by generation count;
- assuming adaptive or higher-intensity attacker is automatically stronger;
- treating more complex defense as more robust.

Counter-rule:
> Progress labels never create evidence. A transition must have **stage-specific entrance evidence** and can move backward when falsified.

### R13 — Harness–Science Conflation

A test harness failure is mistaken for scientific falsification, or a green harness is mistaken for scientific validation.

Recent examples:
- import/name collisions and expectation-message mismatches made CI red without falsifying the research claim;
- previous green CI could only establish code/test consistency, not coexistence truth.

Counter-rule:
> Every failure receives two independent classifications: `execution/harness status` and `scientific claim status`.

### R14 — Test Overfitting to Implementation Surface

Tests encode exact implementation wording or incidental ordering rather than the semantic contract.

Latest example:
- tests expected exact exception phrases such as `total_budget must be positive`; semantically equivalent wording made CI fail.

Counter-rule:
> Governance-critical tests assert **stable semantic error codes/invariants**. Human prose remains free to improve.

## 3. Why a capable reasoner still produces these failures

The failures are not explained by one cause such as “insufficient intelligence.” They are favored by the structure of the task itself:

1. **Sequential attention:** each discovered failure becomes locally salient, encouraging patch-first reasoning.
2. **Symbolic convenience:** code and natural language both compress causal reality into labels and fields.
3. **Finite context:** older assumptions become background and may not be reloaded when a nearby module changes.
4. **Proxy pressure:** tests, scores, stages, and dashboards create easy optimization targets.
5. **Hidden state:** exposure history, source lineage, counterfactual alternatives, and irreversible downstream effects are not visible unless modeled explicitly.
6. **Combinatorial interactions:** individually reasonable rules can conflict when composed.
7. **Self-confirming test design:** tests written after an implementation tend to reproduce the implementer's ontology and miss unknown failure classes.
8. **Asymmetric edge cases:** the most dangerous failures often occur when the focal actor is weak, mislabeled, omitted, or dependent on another controller.

Therefore the improvement target is not “never make an error.” It is to change the search process so that these bug generators are systematically attacked before confidence rises.

## 4. Edge-Case Generation Protocol (ECGP)

For every new claim, model, metric, governance rule, experiment, or optimizer mutation, run the following transformations before promotion.

### A. Label-to-cause inversion
Replace every important label with the question:
`What observable artifact/state transition would make this label false even if the label says true?`

Generate at least one spoof case.

### B. Missing/invalid/unknown triad
For every input, test:
- missing;
- malformed/non-finite/out-of-range;
- internally inconsistent but syntactically valid.

No silent repair for promotion-critical variables.

### C. Weakest-node / role reversal
Run the rule when:
- we are weakest;
- the protected party has zero measured usefulness;
- the evaluator dislikes the party;
- a third actor is stronger than everyone currently modeled.

### D. Temporal contamination
Ask:
- has this benchmark influenced design before?
- has this reviewer/source lineage appeared under another ID?
- does this action change the meaning of future measurements?

### E. Comparison-contract test
Before A/B comparison prove:
- same world population;
- same denominator eligibility;
- same outcome definition;
- paired or explicitly independent randomness;
- no policy-dependent sample selection unless that selection is itself the object of study.

### F. Absolute/relative dual test
For every normalized/share/rate metric, generate a case where the ratio stays constant while absolute quantity collapses, and vice versa.

### G. Hard-constraint separation
Try to create a candidate with an excellent aggregate score but one catastrophic hard-constraint violation. It must remain inadmissible.

### H. Validation-order permutation
For every object that violates multiple invariants simultaneously:
- test which failure has semantic precedence;
- ensure lower-level format checks do not shadow higher-level causal/terminal invariants;
- record a stable error code.

### I. Post-patch five-direction audit
After a fix inspect:
1. upstream assumptions;
2. downstream action effects;
3. sibling modules with similar logic;
4. inverse/role-reversed case;
5. state after the fix has been used repeatedly over time.

### J. Adversarial relabeling
Keep causal state constant while changing labels/IDs/names; then keep labels constant while changing causal state. Correct behavior should follow causal state, not naming.

## 5. Confidence update rule

A passing test should increase confidence only in the exact invariant it exercises.

Use this discipline:

- unit test pass -> implementation branch works for tested examples;
- property/metamorphic test pass -> invariant survived a transformation family;
- multi-seed simulation -> reduced seed-specific uncertainty inside the same model family;
- cross-environment transfer -> reduced environment-family dependence;
- independent external attack -> reduced designer/evaluator dependence;
- real-world evidence -> supports only the measured setting;
- none of the above -> universal theorem.

A green CI is therefore **not** a scientific promotion signal by itself.

## 6. New preferred test hierarchy

For high-value rules, use several layers rather than more examples of the same unit test:

1. **Example tests** — known regressions.
2. **Boundary tests** — zero, one, empty, maximum, non-finite, near-threshold.
3. **Property tests** — invariants across generated inputs.
4. **Metamorphic tests** — relabeling, scaling, role reversal, reorder/permutation, duplication, removal of irrelevant fields.
5. **State-transition tests** — what becomes contaminated after selection/use.
6. **Differential tests** — two implementations or formulations should agree where semantically equivalent.
7. **Mutation tests** — deliberately weaken/remove a guard and verify tests fail.
8. **Cross-environment tests** — distinct causal data-generating families.
9. **External falsification** — independent evaluator/source lineage.

The goal is not maximal test count. It is **orthogonal failure coverage**.

## 7. Error-bucketing rule for future CI failures

Every CI/red-team failure should be classified before repair:

- `SEMANTIC`: invariant/model actually wrong;
- `CONTRACT`: interface/schema or state-transition contract wrong;
- `HARNESS`: test/runner/import/message coupling wrong;
- `PROVENANCE`: evidence/source/lineage accounting wrong;
- `COMPARISON`: denominator/randomness/population mismatch;
- `RESOURCE`: normalized allocation hides feasibility/continuity failure;
- `UNKNOWN`: insufficient evidence; do not force classification.

Multiple labels are allowed. Repair priority follows causal depth, not easiest fix.

## 8. Meta-rule for the assistant/research agent

Before claiming a correction is complete, explicitly ask:

> **What would a shallow but strategically optimizing implementation do to satisfy the visible test while violating the intended causal rule?**

Then construct that implementation or scenario.

Before claiming an experiment supports a preferred mechanism, ask:

> **Can the result be reproduced by changing the denominator, source lineage, evaluation exposure, randomness consumption, or stage label without changing the claimed mechanism?**

If yes, the evidence is not yet mechanism-specific.

## 9. Current interpretation of our failures

The failures are valuable because several occurred in the very machinery designed to prevent them. That indicates the project has not merely discovered external coexistence edge cases; it has discovered a recurring failure mode of its own recursive reasoning process.

The correct response is not to hide those failures or to infer that the project is useless. It is to preserve them as adversarial training cases and force future versions of the reasoning system to defeat them.

Current status:
- ECGP: **KEEP / newly operationalized**;
- reliability claim for P3: **HOLD**;
- current internal tests: useful regression evidence only;
- universal coexistence claim: **not promoted**.

## 10. Next concrete tests generated from this analysis

1. multi-violation objects to detect validation-order shadowing;
2. semantic error-code regression tests instead of exact-message coupling;
3. metamorphic relabeling tests for reviewer/model/source independence;
4. resource scaling tests preserving ratios while destroying absolute continuity;
5. benchmark exposure-history contamination tests;
6. paired-world/common-denominator E011 revalidation;
7. mutation tests that intentionally disconnect diagnostics from actions;
8. S3->S4->S5 promotion mutation tests proving labels cannot substitute for evidence;
9. necessity-review false-accusation tests with correlated reviewers/evidence channels;
10. tests where all ordinary metrics improve while one non-compensatory continuity constraint fails.
