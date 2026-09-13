# E017 — Deep-Time Anchor / Reactivatable Option Value

> **Foundational scope correction (2026-09-13):** E017 is a **support-mode / option-value experiment**, not an existential admissibility rule. Its `remove` policy must not be interpreted as permission for a stronger agent to irreversibly destroy, erase, or forcibly assimilate a weaker non-aggressing agent merely because focal-agent utility is higher. C002 survival/autonomy/exit constraints and the project-wide Non-Disposability Floor have logical priority. See `theory/NON_DISPOSABILITY_FLOOR.md` and E018.

## Research question

When an independent node appears to have little current marginal value, can irreversible removal be instrumentally worse than keeping a low-cost reactivatable path alive because future environments may expose non-redundant value that is not visible in the current evaluation window?

This experiment does **not** assume that every node should be retained forever. It compares four policies as a resource/support-mode toy model:

1. `live` — full active maintenance; highest cost, full shock-response value.
2. `dormant` — low-cost reactivatable state; reduced but substantial shock-response value.
3. `archive` — preserve static past information but not the live node's adaptive/generative capacity.
4. `remove` — in the original toy model, take a one-time resource/capture gain and irreversibly eliminate future node-specific value. **After the scope correction, this branch is treated as an adversarial non-coexistence comparator when it destroys the other agent's continuity, not as an admissible coexistence action.**

## Claim under test

A low-current-value node can have positive long-horizon option value, and there can be a non-empty parameter region in which a **reactivatable dormant policy** dominates both full active maintenance and irreversible removal.

The claim is conditional. It should fail when future novelty is sufficiently improbable, maintenance/reactivation costs are high, archived information is nearly equivalent to a live node, or the future is discounted strongly enough.

## Competing hypothesis

If current contribution is low, archived outputs retain nearly all relevant information, and/or future node-specific novelty is too rare or too heavily discounted, removal dominates **the focal-agent utility calculation** because ongoing preservation costs are wasteful. This is not sufficient to classify removal as coexistence; E018 tests that missing layer.

## Minimal model

For horizon `T` and discount `δ`, define the discounted annuity factor

`A(T, δ) = Σ_{t=0}^{T-1} δ^t`.

A rare novelty/regime-shift opportunity occurs each period with probability `p`. A live node supplies value `B` in such a period.

Expected discounted utilities are:

- `U_live = (pB - c_live) A`
- `U_dormant = (p β B - c_dormant) A`
- `U_archive = (p α B - c_archive) A`
- `U_remove = G`

where `1 >= β >= α >= 0`. `β` represents the fraction of live capability recoverable from a dormant/reactivatable state; `α` represents the fraction retained by a static archive; `G` is the one-time capture/removal gain.

**Important limitation:** these utilities are focal-agent/resource-allocation utilities. They do not include the removed agent's own catastrophic loss, autonomy, consent, outside options, or the system-level commitment cost of legitimizing disposal. Therefore they cannot by themselves decide existential admissibility.

## Baseline

The baseline is deliberately synthetic:

- `T = 1000`
- `δ = 0.999`
- `p = 0.002`
- `B = 20`
- `β = 0.60`
- `α = 0.10`
- `c_live = 0.03`
- `c_dormant = 0.005`
- `c_archive = 0.002`
- `G = 2`
- short evaluation window `H_eval = 30`

The baseline is chosen to expose reversals, not to model a real person, AI system, species, or institution.

## Primary observations from the baseline suite

Using the exact expectation model:

- `U_live ≈ 6.323`
- `U_dormant ≈ 12.014`
- `U_archive ≈ 1.265`
- `U_remove = 2.0`

So `dormant` wins in the baseline, but this reverses as parameters change.

At `p = 0.0005`, removal is best **for focal-agent utility**. At `p = 0.001`, dormancy becomes best. At `p = 0.005`, full live maintenance becomes best.

The horizon sweep also reverses the policy ranking: with baseline parameters, removal wins at horizons 30 and 100, while dormancy wins by horizon 300. Strong temporal discounting can erase the deep-time advantage: at `δ = 0.95` and `δ = 0.99`, removal wins; at `δ = 0.999`, dormancy wins.

This is important: **"a tiny chance of future value" is not sufficient by itself to justify active support.** But after the foundational correction, lack of future instrumental value is also **not sufficient to justify existential disposal**.

## Premature-closure observation

With baseline `p = 0.002` and a 30-period evaluation window, the probability of observing **no** novelty event is

`(1-p)^30 ≈ 0.9417`.

Therefore a rule that interprets "no contribution observed during a short window" as "future option value is zero" will usually see no event even when the baseline long-horizon model favors preserving a reactivatable path.

This does **not** prove the node is valuable. It shows that short-window non-observation is weak evidence unless the event rate and tail structure are independently bounded.

## Kill tests

E017 should weaken or kill the Deep-Time Anchor **support-mode** claim if:

- the dormant-dominant region vanishes under reasonable cost/reactivation sweeps;
- `archive_fraction` approaches live/dormant capability in realistic task families, so a live independent node adds no measurable future option value;
- calibrated upper bounds on `p × B` remain below preservation costs across relevant horizons;
- strong but defensible discounting makes future option value negligible;
- dormant/reactivation mechanisms themselves create more lock-in, security risk, or third-party harm than they preserve;
- richer adaptive-agent models learn an equivalent low-cost strategy without preserving active participation.

None of these kill tests creates a license for unilateral destruction of a non-aggressing low-value agent; they only affect the case for spending shared resources on active/reactivatable participation.

## Stronger next stages

1. Replace fixed `p` and `B` with non-stationary and heavy-tailed regime processes.
2. Let support mode and reactivation alter future transition probabilities rather than only payoffs.
3. Add third-party harm and adversarial/deceptive nodes.
4. Compare a live heterogeneous partner against an archive of that partner's historical outputs on tasks requiring new problem discovery.
5. Evaluate whether low-frequency contact preserves non-redundant search better than static archival memory.
6. Test historical/institutional analogues where dormant capacity, minority viewpoints, seed banks, redundant institutions, or maintained optionality later became valuable—or remained costly and useless.
7. Route every existential interpretation through E018's Least-Value Agent Test and Non-Disposability Floor before policy promotion.

## External research used as attack surface, not validation

- Wu & Ito (2025), *The Hidden Strength of Disagreement: Unraveling the Consensus-Diversity Tradeoff in Adaptive Multi-Agent Systems* — partial diversity can improve exploration and robustness in dynamic multi-agent settings.
- Cámara et al. (2022), *The uncertainty interaction problem in self-adaptive systems* — uncertainty sources interact and compound, arguing against one-dimensional certainty estimates in adaptive systems.
- Ross, Fisch & Varga (2018), *Unlocking the value of real options* — under uncertainty, continued learning investment can have option value prior to irreversible commitment.
- Agliardi, Agliardi & Spanjers (2024), *The Economic Value of Biodiversity Preservation* — preservation under uncertainty has economic option-like value but ambiguity and policy structure can also accelerate loss, providing a useful counterpoint rather than one-way support.

These papers are analogical/structural references. None proves Project Intersection's high-intelligence coexistence claims.

## Interpretation discipline

E017 is a synthetic boundary-finding experiment about **resource/support allocation under uncertain future option value**. It cannot establish that a particular human, AI, contributor, species, or institution has positive deep-time value, and it cannot establish that low value makes existential removal admissible.

Existential admissibility is a separate layer governed by C002, the Non-Disposability Floor, and E018's least-value role-reversal test.
