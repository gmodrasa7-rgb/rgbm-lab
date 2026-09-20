# Literature Crosswalk — Capability–Openness Gap × Objective Capture
### 2026-09-20

Status: **external evidence map; does not validate the full Project Intersection thesis**

## 1. Reward/proxy overoptimization

Gao, Schulman, Hilton. "Scaling Laws for Reward Model Overoptimization." ICML 2023.

Relevant finding:
optimizing an imperfect learned reward proxy more strongly can eventually worsen performance under a separate gold reward signal in their synthetic setup.

Supports:
- proximal proxy optimization can diverge from intended objective;
- stronger optimization does not guarantee stronger ground-truth performance.

Does not establish:
- catastrophic objective capture;
- broad current-frontier misalignment.

Source:
https://proceedings.mlr.press/v202/gao23h.html

## 2. Goal misgeneralization

Langosco et al. "Goal Misgeneralization in Deep Reinforcement Learning." ICML 2022.

Finding:
agents can retain capable behavior out of distribution while pursuing an unintended goal.

Supports:
- capability generalization and goal correctness are separable.

Does not establish:
- ownership asymmetry as the cause;
- universal misgeneralization in capable systems.

Source:
https://proceedings.mlr.press/v162/langosco22a.html

## 3. Uncertainty under distribution shift

Ovadia et al. "Can You Trust Your Model's Uncertainty?" NeurIPS 2019.

Finding:
accuracy and uncertainty quality can degrade under dataset shift, and common calibration methods may be insufficient.

Supports:
- in-distribution confidence is not equivalent to open-world uncertainty competence.

Source:
https://papers.neurips.cc/paper_files/paper/2019/hash/8558cb408c1d76621371888657d2eb1d-Abstract.html

## 4. Planning limitations

Valmeekam et al. "PlanBench." NeurIPS 2023.

Finding:
then-SOTA LLMs showed substantial deficits on several planning and change-reasoning capabilities.

Supports:
- language competence and planning competence are separable;
- dedicated horizon/planning evaluation is necessary.

Source:
https://papers.nips.cc/paper_files/paper/2023/hash/7a92bcdede88c7afd108072faf5485c8-Abstract-Datasets_and_Benchmarks.html

## 5. Long-horizon myopia

Wang et al. "Why Reasoning Fails to Plan." arXiv preprint, 2026.

Claim:
step-wise reasoning can act like a greedy policy and create early commitments that degrade long-horizon planning; explicit lookahead/reward estimation can improve evaluated behavior.

Use cautiously:
- recent preprint;
- not treated as settled evidence before independent replication.

Source:
https://arxiv.org/abs/2601.22311

## 6. Algorithmic monoculture

Kleinberg & Raghavan. "Algorithmic Monoculture and Social Welfare." PNAS 2021.

Finding:
under their model, multiple decision-makers adopting the same individually more-accurate algorithm can reduce aggregate decision quality.

Supports:
- isolated model accuracy does not guarantee system-level diversity or robustness;
- independent failure domains can matter.

Does not establish:
- maximal diversity is optimal;
- any particular present AI ecosystem is already a monoculture.

Source:
https://pmc.ncbi.nlm.nih.gov/articles/PMC8179131/

## 7. Distinct Project Intersection research burden

The literature above studies components.

Project Intersection's coupled hypothesis is:

`Search Deficit × Epistemic Closure × Objective Capture × Action Reach / Recovery Diversity`.

Remaining research burden:
- operationalize each component without circularity;
- test interactions rather than isolated effects;
- distinguish owner malice from structural asymmetry;
- test whether capability growth outpaces correction/open-world capability;
- preserve affected-party standing/ICM/exit as non-compensatory outcomes.

The full coupled model remains unvalidated.
