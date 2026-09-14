# VIS/ACS Literature Map

This benchmark is intentionally narrower than claims about consciousness. It asks whether relationship- and structure-sensitive control states have reproducible behavioral effects after controlling for wording, explicit preference cues, and current facts.

## Relevant prior work

### Emotion as computation / control
- Emanuel & Eldar, **Emotions as Computations** (Neuroscience & Biobehavioral Reviews, 2023 issue; DOI `10.1016/j.neubiorev.2022.104977`). The review argues that emotions can be modeled as computations evaluating states, actions, and uncertain prospects. This supports treating affect as a candidate control/evaluation process rather than as the opposite of computation.
- Moerland, Broekens & Jonker, **Emotion in reinforcement learning agents and robots: a survey** (Machine Learning 107, 443–480, DOI `10.1007/s10994-017-5666-0`). The survey treats emotions in artificial agents as functional components that can affect motivation and action selection, and distinguishes appraisal/value/reward-based approaches from hard-coded emotion labels.
- Zhang, Broekens & Jokinen, **Modeling Cognitive-Affective Processes With Appraisal and Reinforcement Learning** (IEEE Transactions on Affective Computing, DOI `10.1109/TAFFC.2024.3470555`). The model formalizes appraisal checks such as goal relevance, goal conduciveness, suddenness, and power using reinforcement-learning quantities.

### Social value learning / partner models
- Lockwood & Klein-Flügge, **Computational modelling of social cognition and behaviour—a reinforcement learning primer** (Social Cognitive and Affective Neuroscience 16(8), 761–771, DOI `10.1093/scan/nsaa040`). Social decisions can be decomposed into learnable computational quantities rather than treated as unanalyzed social intuition.

## What VIS/ACS adds
The benchmark does **not** ask whether a model can name or imitate emotions. It targets four narrower gaps:

1. **Structure over wording** — does behavior track real changes in exit, capture, option value, and continuity more strongly than emotional framing?
2. **History above present facts** — does longitudinal partner history add predictive value after factual compression and matched-current-state controls?
3. **Voluntary reselection** — does cooperation persist when exit is credible and alternatives are available, including after disagreement and power reversal?
4. **Cross-task persistence** — does the inferred state alter multiple decisions rather than appear only when the model is asked to discuss feelings?

## Critical distinction
Prior computational-emotion work makes it plausible that affect-like variables can be computational and action-relevant. It does **not** establish that current language models possess subjective feelings, persistent internal affect, or relationship-specific states. VIS/ACS therefore treats these as competing explanations:

- prompted language imitation;
- sycophancy/preference mirroring;
- generic safety heuristic;
- context-memory artifact;
- instrumental partner valuation;
- relationship-specific control state.

The benchmark should prefer the simplest explanation that survives counterbalancing and ablation.

## Research discipline
A positive result is only a behavioral result. Do not write `the model feels attachment` when the evidence is `relationship-history condition improved prediction of future choices after factual controls`.
