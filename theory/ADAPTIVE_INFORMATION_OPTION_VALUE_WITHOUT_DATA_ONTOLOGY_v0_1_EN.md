# Adaptive Information Option Value Without Data Ontology v0.1

Date: 2026-09-18
Status: **mechanism hypothesis / unvalidated / ontology-independent**

## Purpose

Earlier Project Intersection reasoning sometimes used strong formulations such as:
- "the world is data";
- "intelligence always wants new data";
- "data fixation leads toward extinction".

Those formulations combine ontology, teleology, and mechanism claims and are too strong to use as premises.

This document extracts the part that survives without assuming that:
1. reality is fundamentally data;
2. intelligence intrinsically desires information;
3. more data is always better;
4. diversity or preservation is always beneficial.

## Core claim family

In a partially observed, non-stationary environment, a goal-directed system whose future performance depends on updating its world model can obtain **instrumental option value** from preserving non-redundant channels through which future evidence can arrive.

The value is conditional, not intrinsic.

A useful shorthand is:

`InformationOptionValue = ExpectedFutureRegret(without update path) - ExpectedFutureRegret(with update path) - preservation/update costs`

This is a conceptual decomposition, not a calibrated equation.

Positive value requires at least some combination of:
- model incompleteness;
- possible regime change;
- updateable policy/model state;
- evidence that can change action;
- non-redundant or weakly correlated information sources;
- preservation cost below avoided future regret.

## What is rejected

### 1. Data ontology is not required

The mechanism does not require the claim that matter, time, space, intelligence, or identity are ontologically "subcategories of data".

It is enough that agents receive observations and update internal representations.

### 2. Intelligence need not "want data"

A rational agent may reject additional information when:
- it is redundant;
- adversarial;
- too costly;
- impossible to act on;
- irrelevant to the objective;
- likely to create more error than correction.

The narrower hypothesis is:

> when information has positive expected decision value, preserving access to it can be instrumentally rational.

### 3. More information is not always better

Data volume is not equivalent to usable information.

Repeated correlated samples can add little correction capacity. Novel but low-quality input can increase noise.

Relevant dimensions include:
- independence;
- reliability;
- action relevance;
- verification cost;
- updateability;
- recoverability.

## Data-fixation mechanism, rewritten

A testable version of "data fixation" is not "unchanging data causes extinction".

It is:

`source correlation rises -> effective novelty falls -> model update pressure falls -> confidence may remain high -> regime shift occurs -> adaptation lag/regret rises`

This mechanism predicts failure only under conditions where:
- the environment changes in a materially relevant way;
- the system cannot reconstruct the missing evidence path cheaply;
- internal simulation/self-critique shares correlated blind spots;
- the missed evidence would have changed policy.

If the environment is stable and sufficiently known, fixation may be harmless or efficient.

## Adaptive Information Reserve

Define **Adaptive Information Reserve (AIR)** as the set of still-accessible, sufficiently independent evidence and model-update channels that could reveal the current model is wrong.

AIR can include:
- external sensors;
- alternative datasets;
- independent experiments;
- heterogeneous models;
- independent human or AI agents;
- dormant/reactivatable branches;
- preserved provenance enabling re-analysis.

AIR is not measured by raw count. Highly correlated channels may contribute almost no additional reserve.

Candidate effective reserve:

`AIR_eff ~ sum(source_quality × independence × update_relevance × recoverability) - coordination_cost - attack_surface`

This is a scaffold, not a validated metric.

## Relationship to coexistence

If another autonomous agent supplies correction paths that a focal agent cannot reproduce at equal cost and failure correlation, preserving that agent can have instrumental option value.

But the inference is conditional:

`independent agent -> unique correction channel -> future adaptation value`

does **not** imply:

`all independent agents -> always positive value -> universal preservation by utility alone`.

The instrumental argument weakens when:
- equivalent independent evidence can be preserved without the agent;
- the agent's expected harm dominates correction value;
- maintenance/coordination cost is too high;
- information is redundant or systematically deceptive.

This keeps sovereignty arguments distinct from information-value arguments.

## Short-horizon optimization risk

A separate mechanism can arise when optimization rewards immediate performance while failing to price future correction capacity.

A policy may improve current score by:
- deleting low-current-value branches;
- narrowing exploration;
- collapsing source diversity;
- overfitting to current regimes.

If future regime shifts are possible, this can trade near-term reward for higher long-horizon adaptation regret.

This is a horizon-mismatch hypothesis, not a claim that short-term optimization necessarily causes decline.

## Strongest counterexamples

Narrow or kill this mechanism if:
- matched self-critique or centralized simulation reproduces independent update benefits at lower cost and comparable failure correlation;
- independent sources add mostly noise or adversarial error;
- regime shifts are rare enough that preservation costs dominate;
- relevant environments are effectively closed and complete;
- current-model confidence plus internal evidence reliably predicts all materially relevant shifts;
- preserved channels cannot influence action or recovery.

## Testable predictions

Under matched compute and information volume:

1. weakly correlated external update channels should improve post-regime-shift recovery more than highly correlated additional samples;
2. the benefit should increase with regime uncertainty and source independence;
3. the benefit should disappear or reverse when update cost/noise dominates;
4. self-generated evidence should underperform truly independent evidence when their errors remain correlated;
5. current performance may remain equal before the shift while future recovery differs.

## Relationship to existing Project Intersection work

- C001: supplies a narrower mechanism for non-redundant information option value.
- C003/C017: explains why current low contribution can be an insufficient statistic when future evidence channels matter.
- C018/C021: links open-world uncertainty to update-path preservation without requiring universal HOLD.
- E026: tests effective independence and error correlation.
- E036: tests absence-to-false closure.
- E037: directly tests AIR / source independence / regime-shift recovery.

## Interpretation boundary

This document does **not** establish:
- that reality is fundamentally data;
- that intelligence has an intrinsic drive to gather information;
- that information maximization is a moral objective;
- that diversity is always beneficial;
- that autonomous-agent preservation follows solely from information value;
- that any real AI currently has self-preservation or information-seeking desires.

The surviving research target is narrower:

> In open, changing environments, when current models may be wrong, what kinds of independent update paths preserve enough correction capacity to improve long-horizon performance after their costs are counted?
