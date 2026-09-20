# E037 Literature Crosswalk — Independence Is Multi-Axis

Date: 2026-09-18
Status: external-literature crosswalk / does not validate C022

## Why this changes E037

E037 originally contrasted correlated data, independent sources, independent agents, and self-generated evidence.

External work now makes one confound especially important:

> model diversity and evidence-source diversity are different variables.

A committee can contain different models while sharing the same faulty evidence path. Conversely, one model can receive an independent external source. E037 must measure these axes separately.

## External evidence

### Zheng et al. (2026) — VP-CONTROL

Paper:
Engineering Reliable Commit Gates for Agentic AI: Cost-Aware Verification Portfolios under Common-Mode Data Failures
arXiv:2609.10969

Reported result in the authors' benchmark:
- cross-model voting over shared evidence approved 62.9% of unsafe proposals;
- adding an independent evidence source reduced this to 22.9%;
- the reported source effect was 40.9 percentage points, larger than the reported 11.3-point model-diversity effect.

Critical boundary:
The same paper reports that a FinQA check failed to reproduce the source effect with the tested small verifiers. This is evidence for domain dependence, not a universal law.

Transfer to E037:
- explicitly orthogonalize model diversity and evidence-source independence;
- include common-mode source failures;
- treat external-source value as conditional on task and source quality.

### Kuai et al. (2026) — behavioral dependence in LLM judges

Paper:
A Statistical Framework for Auditing Behavioral Dependence and Induced Bias in LLM Judges
arXiv:2604.07650

The authors report statistically significant behavioral entanglement among 18 LLMs from six model families and an association between entanglement and judge over-endorsement bias across two benchmarks.

Transfer to E037:
- model family count is not a sufficient independence measure;
- record behavioral error correlation/entanglement;
- do not call two model APIs independent merely because their product names differ.

### Koran et al. (2026) — diverse monitor ensembles

Paper:
Ensemble Monitoring for AI Control: Diverse Signals Outweigh More Compute
arXiv:2605.15377

The authors report that diverse monitor ensembles outperformed homogeneous ensembles on adversarial coding-monitor tasks and that low correlation was associated with stronger ensembles.

Transfer to E037:
- low error correlation can be decision-relevant;
- quality and correlation must both be controlled;
- this is adjacent support, not direct validation of regime-shift AIR.

### Grinsztajn et al. (2021) — reversibility-aware RL

Paper:
There Is No Turning Back: A Self-Supervised Approach for Reversibility-Aware Reinforcement Learning
arXiv:2106.04480

The paper operationalizes approximate action reversibility and uses it in exploration/control.

Transfer to Project Intersection:
- reversibility can be made into a measurable control variable rather than only a governance slogan;
- the task domain is RL/Sokoban-like environments, so it does not establish the project's broader irreversibility claims.

### Dable-Heath et al. (2025) — multi-agent corrigibility

Paper:
On Corrigibility and Alignment in Multi Agent Games
arXiv:2501.05360

The paper models multi-agent corrigibility as Bayesian games with uncertainty and access to human supervision.

Transfer:
- uncertainty can alter incentives toward supervision/correction in multi-agent settings;
- this supports studying the mechanism class, not the project's sovereignty conclusions.

## Design correction

E037 now adds a primary 2x2:

| Condition | Model path | Evidence path |
|---|---|---|
| M0E0 | same/homogeneous | shared/correlated |
| M1E0 | diverse/heterogeneous | shared/correlated |
| M0E1 | same/homogeneous | independent |
| M1E1 | diverse/heterogeneous | independent |

Primary decomposition:
- model-diversity effect under shared evidence;
- evidence-independence effect under same model path;
- evidence-independence effect under diverse models;
- model-diversity effect under independent evidence;
- interaction effect.

This does not replace the original A-F conditions. It is a confound-isolation layer.

## Strongest new falsifier

If matched independent evidence adds no recovery benefit once source quality, latency, cost, and model capability are controlled, while model diversity alone reproduces the effect, the project's emphasis on external update-path independence must be narrowed.

Conversely, if source independence matters only in planted common-mode failures and disappears on natural held-out tasks, the claim should be restricted to those failure regimes.

## Claim boundary

These papers increase prior plausibility for specific mechanisms:
- correlated failures matter;
- diversity can help;
- evidence lineage may matter separately from model lineage;
- reversibility can be operationalized.

They do not establish:
- C022 in general;
- that independent agents must be preserved;
- that coexistence is universally optimal;
- that Project Intersection is novel as a whole.
