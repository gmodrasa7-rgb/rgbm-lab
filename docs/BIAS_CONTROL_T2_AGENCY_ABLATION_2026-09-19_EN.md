# Bias-Control T2 — Agency Ablation of the Correction-Value Mechanism

Date: 2026-09-19
Decision: **NARROW**
Target: `theory/CONDITIONAL_COEXISTENCE_CORE_HYPOTHESIS_v0_1.md`, especially M1 / C4
Bias-control test: T2 ontology ablation

## Question

Does the evidence for independent correction value actually support preserving an **independent agent**, or only preserving sufficiently independent **information/error pathways**?

## Ablation

Remove agency, moral status, identity, preference, and continuing-person assumptions. Keep only:

- multiple estimators or search processes;
- source/error correlation;
- aggregation rule;
- compute/information budget;
- common-mode failure;
- recovery/correction performance.

If the correction result survives unchanged, M1 is not evidence that agent sovereignty or continuing independent agency is causally necessary.

## External constraint

The relevant collective-intelligence literature makes the same distinction sharper than the current project wording.

1. Standard Condorcet-style accuracy gains require competence and probabilistic independence; the theorem is about judgments/errors, not the continuing agency of the judges. The Stanford Encyclopedia summary states the independence assumption directly in terms of individual correctness events. https://plato.stanford.edu/entries/jury-theorems/
2. Keck & Tang (2020) report that aggregation gains depend strongly on independence/covariance of judgment errors and can be increased by cognitive-process diversity. Again, the operative variable is error structure, not sovereignty. DOI: https://doi.org/10.1177/0956797620941840
3. Böttcher & Kernell (2022) show that aggregation architecture itself matters: direct aggregation is not uniformly superior once correlated abstention/competence structures are introduced, and hierarchical systems can outperform in some conditions. DOI: https://doi.org/10.1177/26339137221133401
4. Navajas et al. (2018; preprint 2017) found that aggregation of a small number of independent group consensuses could outperform aggregation of thousands of initial individual estimates. This is a direct warning against equating raw node count with effective epistemic independence. https://arxiv.org/abs/1703.00045

These sources constrain mechanism interpretation; they do **not** empirically test AI sovereignty, practical exit, or long-horizon agent continuity.

## Strongest counterexample

A centralized system runs several genuinely decorrelated internal search processes over independently acquired evidence, preserves their lineage, prevents premature cross-contamination, and aggregates them with calibrated uncertainty. Suppose it matches or exceeds a multi-agent system on held-out error detection, regime-shift recovery, false-correction rate, and cost.

Then the M1 correction-value argument survives, but **independent-agent necessity fails**. The causal object is epistemic-path independence, which may be implementable inside one controller.

This counterexample does not by itself defeat practical-exit, power-reversal, anti-capture, preference-integrity, or generativity arguments. It kills only an invalid inference from `independent correction helps` to `therefore independent agency is necessary`.

## Re-attack of the counterexample

The centralized substitute is not automatically equivalent. Its claimed equivalence fails if central ownership introduces any of the following measurable residuals:

- shared hidden priors or training common-mode error despite nominal process separation;
- common evidence-acquisition bottlenecks;
- controller-level suppression or selection of dissent;
- inability of internal branches to preserve evidence or continue after controller capture;
- strategic self-exception by the aggregator;
- loss of externally generated goals/problems/functions that internal search does not instantiate.

Therefore `one controller can simulate many roles` is also not sufficient evidence. Equivalence must be measured at the error/source/recovery level.

## Smallest decisive experiment

Run an **agency-ablated matched-budget correction benchmark** with four treatments:

A. one controller, ordinary self-critique;
B. one controller, explicitly decorrelated internal branches using independently sampled evidence paths and lineage isolation;
C. multiple model instances sharing the same evidence source;
D. multiple model instances with independent evidence paths.

Hold task set, total inference budget, evidence budget, aggregation opportunity, and evaluator fixed. Use hidden held-out truth tasks plus regime shifts.

Primary estimands:

- held-out correctness;
- true counterexample discovery;
- false-correction rate;
- pairwise error correlation;
- source-lineage overlap;
- recovery after one evidence source becomes corrupted;
- total cost.

Pre-registered kill rule for M1-as-agent-necessity:

If B matches D within a predeclared equivalence margin on correction/recovery while using no continuing independent external agent, then **M1 cannot be cited as evidence that independent agency itself is necessary**. Preserve M1 only as an epistemic-path-independence mechanism.

Conversely, if D retains a robust held-out advantage after measured error/source independence and budget are matched, investigate the residual before attributing it to agency. Candidate residuals include external generativity, controller capture resistance, or unmeasured source diversity.

## Classification

- `independent correction can have value`: **KEEP as a mechanism hypothesis**; external literature provides adjacent support, project evidence remains synthetic/internal.
- `raw number of agents/models supplies that value`: **KILL** as a general inference.
- `M1 demonstrates necessity of preserving independent agency`: **NARROW / currently unsupported**.
- `independent agency has no additional value`: **UNRESOLVED**; other mechanism families remain live and require separate tests.

## Consequence for the central theory

The central coexistence hypothesis should treat **agency preservation as a bundle whose proposed benefits must be decomposed by mechanism**. Correction value alone currently supports preservation of effective epistemic independence, not sovereignty. Any future promotion of the stronger agency claim must show an incremental residual over a centralized, decorrelated, source-independent substitute.

This is a scientific narrowing, not a normative conclusion about rights or moral status.
