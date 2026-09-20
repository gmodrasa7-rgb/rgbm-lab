# E026 Literature Crosswalk — Independence, Dissent, Debate, and Collective Failure

Date: 2026-09-18  
Status: external literature grounding / does not validate Project Intersection claims

## Bottom line

The literature does **not** support a simple rule that more agents, more diversity, or more debate is always better.

The strongest recurring pattern is narrower:

> Independent information and genuine dissent can improve error discovery when they expose non-redundant evidence, but social coupling, persuasive dominance, correlated sources, poor aggregation, and excessive interaction can erase or reverse the benefit.

That is closer to E026's current target than a generic "multi-agent debate" claim.

## Relevant findings

### Independent judgment and dissent can expose hidden information

Schulz-Hardt et al. (2006), *Journal of Personality and Social Psychology*, studied hidden-profile group decisions. Groups with prediscussion dissent solved hidden-information problems more often than homogeneous groups, with discussion intensity and reduced discussion bias mediating part of the benefit.

Source:
- DOI: 10.1037/0022-3514.91.6.1080
- PubMed: https://pubmed.ncbi.nlm.nih.gov/17144766/

Implication for E026:
- preserve independent pre-commitments before interaction;
- use hidden-profile / omitted-variable tasks;
- measure whether dissent changes information search, not merely final agreement.

### Social influence can destroy crowd wisdom

Lorenz et al. (2011), *PNAS*, showed that social influence can reduce diversity of estimates and undermine wisdom-of-crowd effects.

Source:
- DOI: 10.1073/pnas.1008636108
- PMC: https://pmc.ncbi.nlm.nih.gov/articles/PMC3107299/

Implication:
- collect independent first-pass answers before cross-agent exposure;
- dense or early coupling is a failure surface, not automatically a coordination benefit.

### Ensemble diversity is a trade-off, not a monotonic objective

Wood et al. (2023), *JMLR*, formalize diversity as part of a bias/variance/diversity trade-off and explicitly argue against simply maximizing diversity.

Source:
- JMLR 24(359): https://www.jmlr.org/papers/v24/23-0041.html

Implication:
- EISC should not reward disagreement for its own sake;
- diversity must be conditioned on accuracy, dependencies, and cost.

### Multi-agent debate can help versus self-reflection in some tasks

Liang et al. (EMNLP 2024) report a "Degeneration-of-Thought" failure in self-reflection and gains from a multi-agent debate framework on selected reasoning/translation tasks. They also note judge fairness issues across different LLMs.

Source:
- DOI: 10.18653/v1/2024.emnlp-main.992
- ACL Anthology: https://aclanthology.org/2024.emnlp-main.992/

Implication:
- self-critique is a necessary baseline;
- evaluator/judge independence must be a separate manipulation.

### But MAD does not reliably beat cheaper prompting/ensembling

Smit et al. (ICML 2024) benchmark multiple debate strategies and report that current MAD systems do not reliably outperform alternatives such as self-consistency and multiple reasoning-path ensembling, although tuned configurations can improve.

Source:
- PMLR 235: https://proceedings.mlr.press/v235/smit24a.html

Implication:
- E026 must include self-consistency/static pooling at matched budget;
- "conversation" gets no free credit;
- interaction value requires an incremental result over non-interactive independent pooling.

### Multi-agent interaction can collapse diversity

Chen et al. (Findings ACL 2026) report diversity collapse in multi-agent LLM ideation: authority-driven dynamics suppress semantic diversity, group-size scaling shows diminishing returns, and dense communication topologies accelerate premature convergence.

Source:
- DOI: 10.18653/v1/2026.findings-acl.13
- ACL Anthology: https://aclanthology.org/2026.findings-acl.13/

Implication:
- topology density, authority asymmetry, and timing of information exposure belong in E026;
- "more communication" must be testable as a negative intervention.

### Persuasive adversaries can steer debate away from truth

Kraidia et al. (Scientific Reports, 2026) report that a persuasive adversarial agent can substantially degrade multi-agent debate accuracy across several benchmarks and models.

Source:
- Scientific Reports: https://www.nature.com/articles/s41598-026-42705-7

Implication:
- add an adversarial persuasion arm;
- distinguish argument validity from rhetorical persuasiveness;
- preserve independent votes/evidence so a persuasive node cannot rewrite all state.

### Heterogeneous agents can help in some domain-specific settings

Ki et al. (ACL 2025) report multi-agent debate gains in cultural adaptation across multiple open-weight model combinations.

Source:
- DOI: 10.18653/v1/2025.acl-long.1210
- ACL Anthology: https://aclanthology.org/2025.acl-long.1210/

Implication:
- heterogeneous-model benefit is plausible but task-dependent;
- do not generalize across domains without held-out task families.

## Research correction

Replace the broad working intuition:

`more independent agents -> better collective reasoning`

with:

`non-redundant independent evidence + protected precommitment + validity-sensitive aggregation
 - correlation - persuasion capture - coordination cost - premature convergence`

This is a mechanism hypothesis, not a universal law.

## E026 design changes required

1. **Independent first pass is mandatory.**
   No agent sees another agent's answer before producing a committed initial output.

2. **Static pooling is the primary interaction control.**
   Live discussion must beat a matched pool of the same independent outputs.

3. **Self-consistency is a matched-budget baseline.**
   Multiple paths from one lineage must be compared against multiple independent lineages.

4. **Authority/topology is manipulated.**
   Compare isolated-first, sparse exchange, dense all-to-all exchange, and authority-led exchange.

5. **Adversarial persuasion is explicit.**
   Include a rhetorically strong but evidence-wrong participant.

6. **Judge/selector is separated from generators.**
   Compare synthesis, majority, evidence-checking selector, and independent judge.

7. **Preserve minority evidence.**
   Consensus must not delete the original independent outputs or provenance.

8. **Measure false correction.**
   A method that fixes 20 errors and creates 25 new ones is not an improvement.

9. **Agent count is not the causal variable.**
   Measure model/source/evaluator/tool lineage and failure correlation.

10. **No interaction premium by assumption.**
    The current synthetic E026 benchmark intentionally makes independent static pooling equal to the "structured" toy arm.

## Current verdict

The literature supports **testing independence and dissent**, but rejects any shortcut from "multi-agent" or "debate" to truth.

The strongest Project Intersection contribution candidate is therefore not a new claim that debate works. It is a stricter decomposition:

> preserve independent search long enough to generate non-redundant evidence; expose disagreements without erasing provenance; then use external validity checks and capture-resistant selection to decide what survives.
