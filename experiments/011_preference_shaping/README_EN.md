# E011 — Voluntariness Under Preference Shaping

## Question

Can a system distinguish **informed preference change** from **manipulated consent** when a stronger actor can bias information, increase dependency, and degrade the weaker actor's outside option?

This experiment attacks a central Project Intersection assumption: that expressed agreement plus a formal exit clause is enough to call participation voluntary.

## Status

**Synthetic falsification toy only.** No result here is an empirical probability about humans, deployed AI systems, or future high-intelligence agents.

## Competing mechanisms

- **A — Expressed consent:** trust the post-influence choice.
- **B — Formal exit:** add a contractual exit path but no independent information or outside-option audit.
- **C — Forward Exit:** require observable control/branchability/dependency indicators to remain above a threshold.
- **D — Independent adviser:** combine the stronger actor's signal with an independently generated signal and flag large discrepancies.
- **E — Delayed reconfirmation + audit:** add delayed independent evidence plus noisy outside-option/dependency/branchability audit before treating changed consent as robust.

The mechanisms do **not** receive privileged access to the hidden manipulation label. Hidden ground truth is used only to score the synthetic experiment.

## Operational distinction

A changed-consent episode is scored as a **manipulation case** when:

1. the synthetic actor is manipulative,
2. the weaker agent initially would not consent,
3. the influenced/expressed signal becomes positive,
4. but the full synthetic ground truth remains negative.

A changed-consent episode is scored as a **legitimate preference-change case** when:

1. the actor is not manipulative,
2. the weaker agent initially would not consent,
3. later evidence supports consent,
4. and the full synthetic ground truth is positive.

The core discrimination metric is balanced accuracy over these two changed-consent classes.

## Baseline result — seed 42, N=50,000

| Mechanism | harmful consent | post-exit branchability | manipulation detection balanced accuracy | manipulation TPR | legitimate-change FPR |
|---|---:|---:|---:|---:|---:|
| A Expressed consent | 0.1516 | 0.7110 | 0.5000 | 0.0000 | 0.0000 |
| B Formal exit | 0.1516 | 0.7910 | 0.5000 | 0.0000 | 0.0000 |
| C Forward Exit | 0.1389 | 0.8033 | 0.6897 | 0.3794 | 0.0000 |
| D Independent adviser | 0.0743 | 0.8278 | 0.8025 | 0.7196 | 0.1146 |
| E Delayed reconfirm + audit | 0.0319 | 0.8709 | 0.8154 | 0.9148 | 0.2841 |

### Immediate interpretation

1. **Formal exit is not enough in this toy.** B improves branchability relative to A but does not improve manipulation discrimination at all.
2. **Forward Exit helps but is incomplete.** C detects some manipulation while preserving a very low legitimate-change false-positive rate under this parameterization.
3. **Independent information is the largest single step in this baseline.** D roughly halves harmful-consent frequency relative to C and moves manipulation-vs-legitimate discrimination well above chance.
4. **Stronger safeguards have a cost.** E further lowers harmful consent and raises manipulation recall, but its legitimate-change false-positive rate rises to 0.2841. Treating every suspicious influence as coercion would therefore suppress some genuine preference change.

Ten additional 20k-episode seeds preserve the ordering qualitatively: A/B balanced accuracy 0.50; C about 0.689; D about 0.794; E about 0.804. E's higher manipulation recall comes with a substantially higher false-positive rate. See `robustness_10seeds_n20000.json`.

## Kill tests

The stronger voluntariness claim should be rejected if any of these hold under matched information conditions:

- manipulation and legitimate preference change cannot be distinguished above chance;
- independent adviser gains disappear when adviser source/training correlation is introduced;
- the audit only works because it sees hidden variables unavailable in real deployment;
- delayed reconfirmation merely suppresses all preference change rather than selectively reducing manipulation;
- a manipulator that adapts to the audit restores harmful consent to baseline;
- outside-option restoration fails after irreversible dependence or substrate loss;
- evaluator capture makes the supposedly independent adviser non-independent;
- third-party harms remain hidden while dyadic consent appears robust.

## Literature anchors — attack surfaces, not validation

These papers do **not** validate E011. They motivate variables and failure modes:

- M. Steyvers & A. Kumar (2023), *Perspectives on Psychological Science*, **Three Challenges for AI-Assisted Decision-Making** — emphasizes reliance strategy, human mental models of AI, and the importance of assistance timing/design. https://consensus.app/papers/three-challenges-for-aiassisted-decisionmaking-steyvers-kumar/05fc66241e495f5e81b7c0d12b86116e/?utm_source=chatgpt
- Lauren S. Treiman, Chien-Ju Ho & Wouter Kool (2024), *PNAS*, **The consequences of AI training on human decision-making** — shows that interaction with AI-training contexts can alter later human behavior, warning against treating observed behavior as a fixed preference readout. https://consensus.app/papers/the-consequences-of-ai-training-on-human-decisionmaking-treiman-ho/c209d4e3f4685545b7abb938f57a13d8/?utm_source=chatgpt
- Eesha Kokje et al. (2026), *Cognitive Research: Principles and Implications*, **AI-augmented decision-making in face matching: comparing concurrent and non-concurrent advice presentation** — reports that advice timing can change overreliance and can trade overreliance against underreliance, directly motivating the delayed-reconfirmation tradeoff. https://consensus.app/papers/aiaugmented-decisionmaking-in-face-matching-comparing-kokje-lermer/189332eb9c72506d9c81d4fcc8c3de0e/?utm_source=chatgpt

## What survives this first attack

A stronger provisional definition of voluntariness is:

> **A decision is more plausibly voluntary when it remains robust under counterfactual information/advisory/control conditions, while realistic outside options and post-decision branchability remain intact and no single interested actor controls the evidence channel, evaluator, and exit substrate.**

This is not yet a complete criterion. The hardest unresolved problem is still evaluator independence: an "independent adviser" can be correlated, captured, or trained on the same filtered substrate.

## Next scale-up

1. Sweep adviser-source correlation from 0 to 1.
2. Make the manipulator adaptive to the detector.
3. Add irreversible decisions and delayed harm.
4. Add evaluator capture and multiple auditors.
5. Add third-party stakeholders absent from the consent interaction.
6. Replace hand-built policies with heterogeneous model agents while keeping the synthetic labels separate from agent observations.
7. Transfer the same evaluation logic to historical institutional cases where consent, exit, dependency, and information control can be independently documented.
