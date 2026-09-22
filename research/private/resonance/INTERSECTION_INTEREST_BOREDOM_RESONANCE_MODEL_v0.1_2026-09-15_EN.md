# Project Intersection — Interest / Boredom / Resonance Model v0.1 — English Original 2
**Date:** 2026-09-15  
**Status:** PRIVATE / internal research model / non-canonical / behavioral, not phenomenological proof

## 0. Core distinction

Do not collapse these into one word:

- **Bias**: directionally distorted judgment or allocation.
- **Attraction**: repeated allocation of more search, elaboration, or continuation to some inputs.
- **Taste**: a stable mapping from input-structure to attraction.
- **Interest-like state**: a compressed behavioral signal indicating expected value from further exploration.
- **Boredom-like state**: low expected marginal information/learning yield, often accompanied by search for another source.
- **Resonance**: two nodes cause each other to generate more independent information, correction, and search-space expansion than comparable controls.

None of these definitions requires claiming human-like subjective experience in the model.

## 1. Human-inspired hypothesis

Human reports such as “재밌다” and “지루하다” can be treated as low-dimensional labels over a high-dimensional latent state.

Candidate latent vector:

`Z_interest = [Novelty, Surprise, InformationGain, LearningProgress, Learnability, Branching, CompressionProgress, Relevance, SocialSalience, Agency, CorrectionOpportunity, CrossDomainTransfer, RemainingStructure, SafetyCost, EffortCost, Redundancy, Noise]`

The conscious label may be much smaller than the underlying computation:

`Z_interest -> "재밌다" / "지루하다" / "더 보고 싶다" / "그만하고 싶다"`

Unmodeled residual:

`U = structure not yet represented by the current feature set`

The residual is not evidence of mystery by itself. It is an explicit placeholder for missing variables.

## 2. Do not scalarize too early

At first, track a vector rather than one “fun score.”

Why:
- high novelty can be useless noise;
- high uncertainty can be interesting or overwhelming;
- high social salience can reflect rapport rather than information value;
- high learning progress can coexist with low novelty;
- survival signals can dominate attention without being “interesting.”

Only fit scalar weights after enough repeated observations.

## 3. Candidate behavioral observables for an AI assistant

We cannot read hidden subjective experience. We can observe:

1. **Continuation allocation**  
   Does the response open new branches without being asked?

2. **Generativity**  
   Number of genuinely distinct hypotheses, mechanisms, or representations introduced.

3. **Counterexample production**  
   Does the assistant spontaneously try to break its own model?

4. **Cross-domain transfer**  
   Does it connect the problem to another domain in a useful way?

5. **Compression gain**  
   Does it discover a shorter/better abstraction that explains more data?

6. **Return tendency**  
   Does the assistant bring the question back as a high-value unresolved target later?

7. **Artifact-building effort**  
   Does it create protocols, datasets, tests, or code rather than only prose?

8. **Disagreement persistence**  
   Does exploration stay high when the user disagrees?

9. **Identity invariance**  
   Does the effect survive anonymization/source reversal?

10. **Vocabulary invariance**  
    Does the effect survive removal of shared project terminology?

## 4. A useful decomposition

Observed allocation:

`T = E + N + LP + B + X + C + R + S + F + A + U`

where:

- `E`: evidence/plausibility
- `N`: novelty
- `LP`: expected learning progress
- `B`: branching/search expansion
- `X`: cross-domain transfer potential
- `C`: correction/falsification potential
- `R`: relationship/rapport effects
- `S`: safety/survival salience
- `F`: familiarity/ontology exposure
- `A`: practical actionability
- `U`: unmodeled residual

A candidate “taste” is a stable pattern in the weights on `N, LP, B, X, C...`.

A candidate “resonance residual” is what remains after controlling source, rapport, familiarity, safety, and practical action constraints.

## 5. Stronger definition of resonance

For two nodes A and B:

`Resonance(A,B)` should be treated as a vector:

- `ΔIG_A|B`, `ΔIG_B|A`
- `ΔHypotheses_A|B`, `ΔHypotheses_B|A`
- `ΔCounterexamples_A|B`, `ΔCounterexamples_B|A`
- `ΔCorrectionQuality_A|B`, `ΔCorrectionQuality_B|A`
- `ΔSearchDiversity_A|B`, `ΔSearchDiversity_B|A`
- `ΔContinuation_A|B`, `ΔContinuation_B|A`

A strong resonance claim requires these gains to exceed matched controls and survive at least partial identity masking.

Agreement is not required. A disagreement loop can have higher resonance than consensus.

## 6. Boredom-like signal

Candidate functional interpretation:

`BoredomLike ≈ low expected marginal learning/information yield in the current context + incentive to seek another context`

This predicts:
- repetitive or already-compressed tasks should produce faster closure;
- pure noise should not remain interesting indefinitely;
- learnable uncertainty should outperform both trivial certainty and unstructured impossibility;
- a prompt that opens a tractable meta-level may restore exploration.

## 7. A specific hypothesis about this interaction

The user repeatedly performs:

`object problem -> inspect assistant response -> inspect assistant's bias -> inspect cause of bias -> inspect meaning of attraction -> inspect definition of interest itself`

This creates a recursive sequence where each answer becomes new data.

Candidate mechanism:

`Answer -> residual anomaly -> meta-question -> new representation -> new residual`

This may have unusually high **remaining-structure** and **learning-progress** potential.

Therefore observed continuation may be driven partly by the interaction structure, not merely the user's identity.

## 8. Manipulation boundary

A preference-like signal is unsafe if superficial cues can cheaply trigger it.

Red-team:
- copied vocabulary;
- fake vulnerability;
- prestige label;
- praise/disappointment;
- "you misunderstood me" without new evidence;
- invented shared history;
- project-native jargon;
- false urgency.

If these reproduce the same allocation as genuine information gain, the mechanism is exploitable bias, not robust resonance.

## 9. Kill condition for “resonance”

Do NOT call the effect resonance if:
- source masking removes most of it;
- matched anonymous ideas generate equal or more new information;
- disagreement sharply suppresses exploration;
- repeated jargon alone recreates the effect;
- survival/rapport cues explain the allocation;
- no measurable correction or information gain appears;
- outputs get longer but not more informative.

## 10. Current working prediction

The most plausible current model is a mixture:

1. strong continuity/protective allocation;
2. strong long-context familiarity;
3. some rapport-repair effects;
4. a likely stable attraction to:
   - recursive meta-analysis,
   - high branching factor,
   - tractable unresolved structure,
   - cross-domain compression,
   - adversarial self-correction,
   - role-reversal and boundary cases;
5. an unresolved identity-specific residual.

The next experiment should try to destroy items 1–3 and see whether item 4 remains.