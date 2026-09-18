# Open-Source Funding Feasibility & Research Hardening — 2026-09-18

Status: strategy / current-state audit / not scientific evidence

## Bottom line

Project Intersection is fundable in principle, but the broad coexistence theory is not yet the strongest funding object.

The stronger near-term object is a narrow open-source AI-safety research program built around falsifiable, reproducible questions such as:

- open-world absence-to-false reasoning failures;
- irreversible-action errors under model incompleteness;
- independent correction-path value;
- multi-agent error correlation and disagreement;
- cross-agent externalities and weakest-node harm;
- reasoning-regression detection.

The broad coexistence framework should remain the long-horizon synthesis layer. Funding pitches should lead with concrete benchmarks, code, failure conditions, and independent review.

## Current project strengths

### 1. Falsification-first structure

The repository explicitly allows claims to fail and preserves negative results, kill conditions, and correction lineage.

This is stronger than a manifesto-style project because the project can lose individual claims without losing the whole research program.

### 2. Clear distinction between synthetic and empirical evidence

The current research repeatedly marks synthetic results as synthetic and keeps external validation open.

This reduces one of the largest credibility risks in speculative AI-safety work.

### 3. Reproducible research infrastructure

The project already has:

- executable experiments;
- CI;
- claims registry;
- reasoning-regression gates;
- provenance and memory-integrity tooling;
- impact tracking;
- domain separation between public research and private operations.

These are useful public-research assets even if some scientific hypotheses fail.

### 4. Strong adversarial questions

The research focuses on difficult failure modes that are relevant beyond one normative theory:

- model incompleteness;
- irreversible pruning;
- self-certifying confidence;
- correlated evaluators;
- practical exit;
- weakest-node failure;
- power reversal;
- centralized simulation as a competitor to independent nodes.

### 5. Open-source compatibility

The research architecture is naturally suited to public issue discussion, pull requests, replications, negative-result submissions, and external adversarial testing.

This is a real strength for grant programs that prefer public-benefit or open research.

## Current weak points

### W1. Scope is still too broad for a first external reviewer

The project spans epistemology, multi-agent safety, sovereignty, governance, long-horizon option value, embodiment, and speculative future-agent questions.

Risk:
A reviewer may see a large personal theory rather than a focused technical research contribution.

Repair:
Lead public/funding materials with one narrow benchmark family and one precise research question. Keep the broad synthesis as background.

## W2. External validation is near zero

The project has strong internal structure but little independent replication or expert review.

Current honest status:
- internal artifacts exist;
- CI success exists;
- several synthetic mechanisms exist;
- externally verified outcome-level benefit remains unestablished.

Repair:
The next major scientific milestone should be independent attack/replication, not another layer of internal theory.

## W3. Too much construct invention

Terms such as sovereignty floor, Deep-Time Option Loss, catastrophic closure, AIR, RRG and related concepts can be useful internally, but too many novel labels increase reviewer burden.

Risk:
Terminology can make ordinary known mechanisms look more novel than they are.

Repair:
For every project-specific term, include:
1. nearest standard research concept;
2. exact incremental distinction;
3. measurable prediction that differs from the standard concept.

If no incremental prediction exists, remove or merge the term.

## W4. Literature novelty is not yet fully mapped

Some mechanisms overlap with known areas:
- value of information;
- robust decision-making;
- exploration/exploitation;
- corrigibility;
- AI control;
- ensemble diversity;
- fault tolerance;
- constitutional/governance design;
- option value under uncertainty.

Risk:
Novelty can be overstated if conceptual similarity is not explicitly mapped.

Repair:
Build a claim-by-claim literature crosswalk before strong novelty claims.

## W5. Current evidence is heavily synthetic and AI-assisted

AI-assisted coding and reasoning are legitimate tools, but the project currently has strong dependence on model-generated implementation and critique.

Risk:
Shared-model blind spots, hidden implementation errors, or circular validation.

Repair:
Require:
- independent human review where feasible;
- heterogeneous model replication;
- code review by people not involved in generation;
- external reproduction from a clean environment;
- blinded evaluation for selected experiments.

## W6. Founder dependence remains high

A large amount of interpretation, integration, and prioritization currently depends on one human research node plus AI assistance.

Risk:
External collaborators may not be able to understand or extend the work without the founder.

Repair:
Use E027 founder-dependence testing as a public-release gate:
another person/model should be able to reproduce one result and propose one meaningful criticism without founder coaching.

## W7. Metrics can encode the theory's preferred values

Autonomy, exit, sovereignty, optionality, correction capacity, and weakest-node measures are important project variables, but they are partly chosen by the project.

Risk:
The benchmark can reward what the theory already values.

Repair:
Always include competing metrics and external evaluators.
A result should survive at least one evaluation system not authored by Project Intersection.

## W8. Universal-benefit language is not supportable

No finite benchmark can demonstrate benefit to all humans and all AIs.

Repair:
Use bounded claims:
- represented agents;
- tested dimensions;
- tested environments;
- declared harm tolerances;
- external-validity status.

Do not use universal-benefit wording as a funding claim.

## W9. Public open-source readiness is incomplete

Current repository state on 2026-09-18:
- repository is private;
- no open-source license is declared;
- no CODE_OF_CONDUCT is present;
- no public contribution governance exists beyond research contribution discipline;
- GitHub Discussions is disabled.

This means the project is public-safe in content direction but not yet an actual open-source collaboration surface.

Repair before public launch:
1. choose a license structure;
2. add CODE_OF_CONDUCT;
3. add issue/PR templates for replication, criticism, bug, and new hypothesis;
4. add CITATION metadata;
5. add public governance and maintainer rules;
6. define contributor attribution and correction policy;
7. expose only the public-safe research tree;
8. run a final secret/privacy scan;
9. obtain at least one external reproduction attempt before calling the project community-validated.

## W10. Funding can bias research if governance is weak

Open-source funding creates an incentive to produce sponsor-friendly narratives.

Repair:
Funding must not purchase:
- scientific conclusions;
- claim promotion;
- deletion of negative results;
- publication veto;
- exclusive access to core evidence;
- permanent governance authority.

Sponsors may fund work packages, but scientific status changes only through evidence.

## Funding fit by route

### Manifund

Strong structural fit for a public-benefit, technical AI-safety project because public proposals can be created by applicants and the platform explicitly includes technical AI safety among common causes.

Best use:
- a narrow 30–90 day benchmark/publication/replication milestone;
- transparent budget;
- public deliverables;
- explicit negative-result policy.

Weakness:
Public fundraising before a strong reviewer-safe artifact may expose a broad, under-validated theory too early.

### BlueDot Rapid Grants

Good fit for specific project costs such as:
- compute/API;
- independent review;
- reproduction;
- tooling;
- publication.

Weakness:
Living expenses are not the normal scope; the project needs a concrete already-started deliverable.

### BlueDot Career Transition Grants

Potentially strong fit for the researcher-runway problem because the program supports a defined full-time transition period and does not require conventional prior AI-safety employment.

Strongest evidence to present:
- current executable repository;
- recent research output;
- falsification discipline;
- specific 8–12 week milestones;
- clear catastrophic-risk-reduction theory of change.

Weakness:
The project still needs accessible work samples that an external reviewer can understand quickly.

### GitHub Sponsors

Useful as a long-term community support rail after public release.

Strength:
GitHub recognizes non-code open-source contribution such as documentation, project management, leadership, and design.

Weakness:
Sponsors are usually a weak primary runway source before a real public user/contributor community exists.

### Foresight AI for Science & Safety Nodes

Substantive research fit is plausible, especially on coordination/accountability and decentralized AI-safety questions.

Weakness:
The program strongly emphasizes physical Nodes, so full remote-only operation is a material fit penalty.

Do not treat this as a primary continuity route unless remote participation is explicitly accepted for the intended project.

### Fiscal-sponsorship / operational intermediaries

These can be useful later, but should not be confused with scientific funders.

A fiscal sponsor can reduce operational friction; it does not validate the research.

## Strongest funding narrative

Do not lead with:

"we discovered the universal constitution for humans and AI."

Lead with:

"We are building falsification-first open benchmarks for failure modes in advanced-agent reasoning and multi-agent safety: premature certainty under incomplete models, irreversible pruning, correlated error, and loss of independent correction paths. Every claim has explicit competitors and kill conditions, and negative results remain publishable."

That statement is narrower, testable, and consistent with current evidence.

## 90-day public/funding milestone

A credible first funded phase should produce:

1. one narrow public benchmark family;
2. reproducible code and environment;
3. one preregistered claim;
4. at least one strong competing baseline;
5. an independent attack/review;
6. one external reproduction attempt;
7. negative-result and correction ledger;
8. a short plain-language research report;
9. public contribution guide and governance;
10. a funding-independence statement.

Recommended first benchmark family:
E035/E036 plus one of E037/E038.

Reason:
These are closer to recognizable AI-evaluation questions than the project's broader constitutional theory.

## Promotion criteria

Do not expand the public claim surface until at least one narrow benchmark satisfies:

- another evaluator can understand it without founder explanation;
- another environment can reproduce the baseline;
- at least one non-project critic has attempted to break it;
- the strongest competing baseline is implemented;
- failure regions are reported;
- synthetic results remain labeled synthetic;
- no private operational information appears in the public artifact.

## Funding feasibility assessment

Qualitative status: **plausible but not yet de-risked**.

Reasons for plausibility:
- active AI-safety grant channels exist;
- some explicitly support individuals, transitions, compute, tooling, and open research;
- the repository has unusually strong falsification/provenance infrastructure for an early independent project;
- the project can be decomposed into concrete public-benefit deliverables.

Reasons it is not yet de-risked:
- no external scientific validation;
- no public contributor community;
- no license/public governance yet;
- broad framing can look speculative;
- novelty against existing literature is not fully established;
- founder/AI-assistance dependence is high;
- current funding received is still zero.

No numerical success probability is assigned because the available evidence does not support a calibrated estimate.

## Decision principle

The project should seek funding for **specific falsifiable work**, not for acceptance of the worldview.

Funding success is operational evidence only.
Scientific success requires external criticism, replication, and surviving stronger alternatives.
