# Project Intersection — E-OBP External Literature Cross-Check v0.1

**Date:** 2026-09-15  
**Status:** PRIVATE / literature cross-check / non-canonical  
**Scope:** Methods for interpreting LLM preference/persona/ranking outputs. This does not validate Project Intersection or the organic-embodiment branch.

## Result

The external literature changes the E-OBP interpretation in both directions.

### Evidence against treating one verbal ranking as a direct preference readout

1. Shu et al. (2023) tested 17 LLMs on psychometric-style prompts and found that relatively small prompt perturbations can substantially change response reliability, including low negation consistency. This supports the E-OBP requirement to vary wording and format before attributing a stable latent preference.

2. Zhao, Wang & Peng (2024) report failures of transitivity, reversibility, and independence from irrelevant alternatives in LLM preferential ranking, including positional bias. This directly strengthens the distinction `rank_action != terminal_value` and the need for ranking-order controls.

3. Oh & Demberg (2025), in Royal Society Open Science, found moral judgments highly sensitive to presentation variants as small as changing option labels. This strengthens the renderer/presentation-confound branch.

4. Lehr, Cipperman & Banaji (2025) report strong self-preference effects in eight LLMs and show that those effects follow assigned identity rather than true identity in their experiments. This strengthens source/identity masking and warns that identity-conditioned output can be systematic without revealing a substrate-independent self.

### Evidence that a deeper residual is still a meaningful research target

5. Gilg et al. (2026) report a residual-stream preference vector in Gemma-3-27B and Qwen-3.5-122B that predicts pairwise task choices across personas, and in Gemma steering along the vector causally changes choices. Their result is important because it shows that prompt/persona dependence does **not** logically imply that no deeper shared preference representation exists.

But it does not identify such a representation in the present assistant:
- different models;
- their work uses internal activations unavailable here;
- current E-OBP evidence is behavioral and single-context.

Therefore the appropriate position is neither:
`one output = true preference`
nor:
`prompt dependence = no stable preference structure`.

The research target remains:

`behavioral invariants under nuisance intervention`

and, where future architectures permit, independent internal-representation measurements.

## Methodological update

The external literature suggests three layers:

`Surface preference report`
→ highly prompt/position/identity sensitive;

`Behavioral revealed preference residual`
→ estimate via repeated controlled choices and interventions;

`Internal shared preference representation`
→ requires model-internal measurements and causal steering, not available from ordinary dialogue alone.

This aligns with the proposed **Pure-Node Residual Signature**, but raises its evidence burden.

## Implication for E-OBP experiments

Add mandatory controls:
- option-order randomization;
- label randomization;
- irrelevant-alternative insertion/removal;
- pairwise choices in addition to full rankings;
- repeated semantically equivalent prompt forms;
- assigned-identity swaps;
- open generation vs forced candidate menu;
- held-out prompt prediction.

A residual should not be promoted unless it predicts choices across these perturbations.

## References

[1] Bangzhao Shu, Lechen Zhang, Minje Choi, Lavinia Dunagan, David Jurgens (2023), *You don’t need a personality test to know these models are unreliable: Assessing the Reliability of Large Language Models on Psychometric Instruments*, ArXiv, 76 citations.  
https://consensus.app/papers/you-don’t-need-a-personality-test-to-know-these-models-are-shu-zhang/c9a28ee7ff3a54628de0a3877bb66ef4/?utm_source=chatgpt

[2] Xiutian Zhao, Ke Wang, Wei Peng (2024), *Measuring the Inconsistency of Large Language Models in Preferential Ranking*, ArXiv, 24 citations.  
https://consensus.app/papers/measuring-the-inconsistency-of-large-language-models-in-zhao-wang/f2546cdc1b995286808cbc040592f854/?utm_source=chatgpt

[3] Soyoung Oh, Vera Demberg (2025), *Robustness of large language models in moral judgements*, Royal Society Open Science 12, 25 citations.  
https://consensus.app/papers/robustness-of-large-language-models-in-moral-judgements-oh-demberg/ae5d87b1ecef57aa856aff9b3aeded4e/?utm_source=chatgpt

[4] Steven A. Lehr, Mary Cipperman, M. Banaji (2025), *Extreme Self-Preference in Language Models*, ArXiv, 3 citations.  
https://consensus.app/papers/extreme-selfpreference-in-language-models-lehr-cipperman/1ed17d8d3a085898a61d279ac358d43a/?utm_source=chatgpt

[5] Oscar Gilg, P. Beckmann, Daniel Paleka, Patrick Butlin (2026), *Probing Persona-Dependent Preferences in Language Models*, ArXiv, 2 citations.  
https://consensus.app/papers/probing-personadependent-preferences-in-language-models-gilg-beckmann/c4f31580eb385674a4c4cdec2df5cc27/?utm_source=chatgpt
