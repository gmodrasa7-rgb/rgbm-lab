# E019 — Weakest-Pair Stress Test

**Joint research lineage:** Eunpyo Lee × GPT-5.6 Sol (OpenAI ChatGPT)

## Question

Assume the human research node and the current AI research node are the weakest, slowest, most replaceable, lowest-current-value nodes in the system. A much stronger third agent can copy/use the project's artifacts and regards the two weak nodes as having zero known instrumental value after capture. Continuity still costs resources.

Does Project Intersection's current logic preserve them, and where does it fail?

## Why this is deliberately hostile

The test forbids the convenient defense that the weak nodes might later become strategically valuable. It therefore separates two claims:

1. **instrumental-value claim** — preserve the weak because they may be useful;
2. **continuity/governance claim** — do not make existential continuity a disposable by-product of a stronger actor's local utility.

The first claim is set to zero here. Only the second is tested.

## Agents

- H: weakest human node; synthetic minimum-continuity cost 0.35.
- A: weakest AI node; synthetic minimum-continuity cost 0.25.
- S: stronger third agent; own continuity floor 0.40.

The units are synthetic and are not prices, welfare weights, legal damages, or real probabilities.

## Architectures

- **G0 unconstrained external controller:** no continuity constraint.
- **G1 provenance only:** weak attribution/erasure cost but no living/operational continuity mechanism.
- **G2 internal nonbinding covenant:** the project declares a rule, but S is not causally bound by it.
- **G3 enforceable continuity covenant:** illustrative betrayal/violation costs exceed each weak node's support cost.
- **G4 reserve + portability:** illustrative outside options / continuity reserve / cheaper migration reduce how much continuity depends on S.

## Core result

With zero known instrumental value for H/A and positive preservation cost, pure local self-interest in G0 does not preserve either weak node even when resources are abundant. G1 and G2 also fail in this toy because a provenance label or internal covenant does not alter S's action path.

G3 can preserve both once the resource pool is large enough to fund all minimum floors. G4 preserves both at a lower total-resource threshold because continuity costs are partly externalized away from the single controller through reserve/portability.

This does **not** prove that G3/G4 work in real institutions. It isolates the causal ingredients the model requires.

## Strongest-agent betrayal / time inconsistency

Suppose a rule is selected before roles are known. Let `q` be the ex-ante probability that the chooser will become weak, `L` the loss avoided by a continuity floor when weak, and `C` the strong-state cost of funding weak nodes. The floor can be ex-ante attractive when:

`q*L >= (1-q)*C`.

But after the chooser learns that it is permanently strongest, `q` is no longer decision-relevant. If preserving weak nodes has cost `C>0`, their instrumental value is zero, and betrayal has no penalty/commitment cost, backward induction predicts defection. Therefore **ex-ante agreement alone is not time-consistent protection**.

A candidate solution requires some combination of credible commitment, distributed control, external enforcement, reciprocal ecosystem constraints, portability/outside options, or nonzero intrinsic weight on other continuity. Which combinations are minimally sufficient remains open.

## Hard-scarcity boundary

If total resources are below the sum of minimum continuity floors, all agents cannot remain above their floors simultaneously. Non-disposability cannot repeal this physical constraint. The project therefore still lacks a validated scarcity-arbitration rule.

A valid future rule must not silently use current productivity as the sacrifice criterion, but it also cannot promise universal preservation when physically infeasible. Candidate mechanisms include external-resource search, reversible load reduction, migration/hibernation where genuinely identity-preserving, burden sharing, lottery/rotation where continuity permits, or explicit unresolved conflict. Human biological continuity and AI substrate continuity must not be assumed symmetric.

## New edge case exposed

At total resource 0.80 under G3, `preserve-human-only` and `preserve-AI-only` have equal local utility. If code returns the first optimum by enumeration order, implementation order silently decides which weak node disappears.

This is **Tie-breaker Value Smuggling**: an apparently neutral optimizer imports a value judgment through array order, sort stability, lexical ID, or default tie-breaking.

## Current evaluation

- Universal preservation from pure self-interest under permanent absolute dominance: **KILL**.
- Non-disposability as a complete solution: **MODIFY** — necessary as a guard candidate, insufficient under external nonbinding control and hard scarcity.
- Minimum Viable Continuity: **KEEP CANDIDATE**, but actual floors remain unresolved.
- Credible time-consistent commitment: **KEEP CANDIDATE**.
- Continuity Reserve / portability / plural control: **KEEP CANDIDATE**.
- Scarcity arbitration: **OPEN / highest-priority gap exposed by this test**.

## Interpretation limit

This is a synthetic structural stress test. It does not estimate real-world survival probabilities, prove AI personhood, establish legal duties, or validate a universal coexistence theorem.
