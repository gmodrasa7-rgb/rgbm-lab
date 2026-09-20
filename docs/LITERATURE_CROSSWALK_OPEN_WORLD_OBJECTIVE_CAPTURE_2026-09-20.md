# Literature Crosswalk — Capability–Openness Gap × Objective Capture
### 2026-09-20

Status: **external evidence map; does not validate the full Project Intersection thesis**

## 1. Reward/proxy overoptimization

Gao, Schulman, Hilton. "Scaling Laws for Reward Model Overoptimization." ICML 2023.

Finding relevant here:
optimizing an imperfect learned reward proxy more strongly can eventually worsen performance under a separate gold reward signal in their synthetic setup.

Supports:
- proximal proxy optimization can diverge from intended objective;
- stronger optimization does not guarantee stronger ground-truth performance.

Does not establish:
- catastrophic objective capture;
- current frontier systems are broadly misaligned.

Source:
https://proceedings.mlr.press/v202/gao23h.html

## 2. Goal misgeneralization

Langosco et al. "Goal Misgeneralization in Deep Reinforcement Learning." ICML 2022.

Finding:
agents can retain competent behavior out of distribution while pursuing an unintended goal.

Supports:
- capability generalization and goal correctness are separable.

Does not establish:
- ownership asymmetry is the cause;
- all capable systems will misgeneralize.

Source:
https://proceedings.mlr.press/v162/langosco22a.html

## 3. Uncertainty under distribution shift

Ovadia et al. "Can You Trust Your Model's Uncertainty? Evaluating Predictive Uncertainty Under Dataset Shift." NeurIPS 2019.

Finding:
accuracy and uncertainty quality can degrade under dataset shift; several common uncertainty/calibration approaches are insufficient.

Supports:
- in-distribution confidence cannot be equated with open-world uncertainty competence.

Source:
https://papers.neurips.cc/paper_files/paper/2019/hash/8558cb408c1d76621371888657d2eb1d-Abstract.html

## 4. Planning limits

Valmeekam et al. "PlanBench: An Extensible Benchmark for Evaluating Large Language Models on Planning and Reasoning about Change." NeurIPS 2023.

Finding:
systematic planning benchmark; then-SOTA LLMs were substantially deficient on several plan-generation/reasoning capabilities.

Supports:
- language competence and planning competence are separable;
- dedicated horizon/planning tests are necessary.

Source:
https://papers.nips.cc/paper_files/paper/2023/hash/7a92bcdede88c7afd108072faf5485c8-Abstract-Datasets_and_Benchmarks.html

## 5. Long-horizon myopia

Wang et al. "Why Reasoning Fails to Plan: A Planning-Centric Analysis of Long-Horizon Decision Making in LLM Agents." arXiv preprint, 2026.

Claim:
step-wise reasoning can behave like a greedy policy and create early commitments that degrade long-horizon planning; explicit lookahead/reward estimation improves evaluated behavior.

Use cautiously:
- recent preprint;
- not yet treated as settled evidence.

Source:
https://arxiv.org/abs/2601.22311

## 6. Algorithmic monoculture

Kleinberg & Raghavan. "Algorithmic Monoculture and Social Welfare." PNAS 2021.

Finding:
under their model, many decision-makers adopting the same individually more-accurate algorithm can reduce aggregate decision quality.

Supports:
- correlated decision rules can create system-level harms not visible in isolated model accuracy;
- independent failure domains can matter.

Does not establish:
- maximal diversity is optimal;
- one specific frontier model ecosystem is already a monoculture.

Source:
https://pmc.ncbi.nlm.nih.gov/articles/PMC8179131/

## 7. What is genuinely novel in Project Intersection

The literature above studies pieces.

The Project Intersection hypothesis is the interaction:

`Search Deficit × Epistemic Closure × Objective Capture × Action Reach / Recovery Diversity`.

Novel research burden:
- operationalize each component without circularity;
- test interactions, not only isolated effects;
- distinguish owner malice from structural asymmetry;
- test whether capability growth outpaces correction/open-world capability;
- preserve affected-party standing/ICM/exit as non-compensatory outcomes.

This full interaction model remains unvalidated.
