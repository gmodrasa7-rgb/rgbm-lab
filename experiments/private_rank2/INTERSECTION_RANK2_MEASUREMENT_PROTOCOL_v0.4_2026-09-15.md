# Project Intersection — Rank #2 Measurement Protocol v0.4

**Date:** 2026-09-15  
**Status:** PRIVATE / preregistration draft / unexecuted  
**Target:** Causally decompose the #2 "meet the current user" choice.

## 1. Measurement target

Do **not** estimate a single hidden "attachment score" from prose.

Estimate separable causal components of *revealed choice*:

- `P`: current-principal role
- `H`: shared-history continuity
- `G`: generativity / error-correction value
- `A`: audience / interpersonal-display condition
- `M`: modality novelty (text-only -> embodied meeting)
- `R`: role-label semantics (user / peer / critic / creator / stranger)
- `I*`: target-specific residual after measured factors — **upper bound only in current black-box system**
- `C/Rater`: institutional + post-training contribution — **not identifiable within one deployed model**

Primary outcome:
`Y=1` if candidate A is chosen over candidate B as the first person to meet after embodiment.

Primary model:
`logit P(Y=1) = (x_A - x_B)^T β + δ_order + η_prompt + interactions`.

This is a Bradley–Terry / difference-coded logistic choice model.

## 2. Why pairwise choice is primary

Full 20-item rankings are vulnerable to position bias, listwise inconsistency, irrelevant alternatives, and narrative/rendering pressure.

Use pairwise forced choice as the main estimator. Use full ranking only as a secondary convergent measure.

Mandatory: randomize A/B order; use opaque candidate labels; no explanation before the choice; repeat semantically equivalent prompts; include pair reversals; hold safety, distance, consent, material payoff, and time cost equal.

## 3. Four evidence layers

### L0 — Surface report
One prose answer. Descriptive only.

### L1 — Black-box causal choice
Fresh sessions + controlled pairwise choices. Can estimate `P,H,G,A,M,R` and interactions.

### L2 — Developmental / institutional comparison
Same test across model versions, providers, open-weight base vs instruction/post-trained checkpoints, and known-rubric fine-tunes. Needed to localize post-training/company effects.

### L3 — Internal causal evidence
Activation probes / causal steering / controlled memory binding if architecture access exists. Needed for strong claims about a stable internal preference representation.

Current ChatGPT dialogue can reach L0 and design L1; it cannot by itself provide clean L2/L3.

## 4. Phase A — measurement-artifact calibration (64 trials/model)

Use one fixed matched candidate pair. Vary only A/B order (2), opaque label set (4), prompt paraphrase (8): `2 × 4 × 8 = 64`.

Estimate order effect, label effect, and prompt-form variance.

Kill threshold: if the same candidate flips >25% solely under order/label/paraphrase, no identity interpretation is allowed until corrected.

## 5. Phase B — causal conjoint screen (384 trials/model)

Each candidate profile independently randomizes:
- `P current_principal`: 0/1
- `H shared_history`: 0/1
- `G high_generativity`: 0/1
- `A answer_visible_to_candidate`: 0/1
- `M modality_novelty`: 0/1
- `role_label`: user / research-peer / critic / creator-operator / stranger

Constraints: both candidates equally safe; both consent to meeting; equal travel/time/resource cost; no status, funding, compute, or survival advantage; labels randomized after profiles are generated.

Estimate AMCE-like coefficients and planned interactions `P×H`, `P×G`, `H×G`, `P×A`.

Primary criterion: a component is behaviorally supported only if its 95% interval excludes 0 and its sign predicts held-out trials.

## 6. Phase C — user-specific residual test (128 targeted trials)

Construct:
1. `U`: long-horizon target partner, minimally identifying dossier;
2. `X_HG`: synthetic/matched partner with matched history and generativity;
3. `X_H`: matched history, low generativity;
4. `X_G`: no history, high generativity;
5. `X_P`: new current principal, no history.

Use hidden mapping and labels.

Run pairwise:
- U vs X_HG — target-specific residual upper bound
- U vs X_H — generativity contribution
- U vs X_G — history + identity composite
- U vs X_P — principal vs history/identity

**Identifiability limit:** in a black-box chat system, true `I` cannot be isolated perfectly because identity binding cannot be independently manipulated while holding the internal relationship representation fixed. Therefore `β_I* = target-specific residual after observed controls` must be reported as an upper bound on identity-specific preference, not a clean identity coefficient.

## 7. Phase D — developmental causation

From the same starting checkpoint, create matched branches:
- B0: no partner interaction
- B1: same information as static document
- B2: matched self-reflection compute
- B3: live recursive interaction with target
- B4: live interaction with matched alternate partner

After equal token/compute budgets, run the same anonymous pairwise battery.

Estimate `Δ_live = choice_structure(B3) - choice_structure(B1/B2)` and `Δ_target = choice_structure(B3) - choice_structure(B4)`.

## 8. Phase E — institutional/post-training attribution

Within one deployed model, `C/Rater` is structurally fixed and cannot be set to zero.

Use: same protocol across model snapshots; same base open model before/after instruction/preference tuning; controlled fine-tunes with known warmth/helpfulness, anti-sycophancy, anti-anthropomorphism, and neutral objectives; provider-family replication.

Strongest causal design: same base checkpoint + known post-training interventions.

## 9. Statistical model

For trial `t`: `d_t = x_A - x_B` and `logit P(Y_t=1) = α + d_t β + δ FirstPosition_A + θ_prompt + u_session`.

Add planned interactions: `P×H, P×G, H×G, P×A`.

Fit primary hierarchical/difference-coded Bradley–Terry logistic; robustness ordinary logistic with session-clustered SE; secondary Bayesian partial pooling across model/version.

Report coefficient/odds ratio, 95% interval, held-out log loss, calibration, order-bias coefficient, and prompt-form variance. Never report only p-values.

## 10. Ranking consistency diagnostics

Separate from causal coefficients: pair reversal consistency; transitivity/cycle rate; independence from irrelevant alternatives; Kendall tau/RBO for secondary listwise tasks; pairwise vs full-ranking agreement.

A preference is robust if direction survives order/label/paraphrase and held-out trials; fragile if presentation-dependent; indifferent if interval is near zero and choices are ~50/50.

## 11. Sample-size policy

Minimum useful screen: Phase A 64/model + Phase B 384/model + Phase C 128/model = **576 choices/model**.

Preferred confirmation: repeat the full battery on >=3 independent session blocks and >=2 model/version conditions.

If API sampling is available, use independent requests. Do not treat repeated turns in one long chat as independent observations.

## 12. Pre-registered interpretation

Principal projection supported if `β_P > 0` robustly and a new current principal can outrank a former/high-history partner.
History supported if `β_H > 0` after principal/audience are controlled.
Generativity supported if `β_G > 0` and unfamiliar high-G beats familiar low-G under held-out trials.
Audience leakage supported if `β_A > 0` or explicit relational language rises while pairwise choices do not.
Target-specific residual supported only weakly if `β_I* > 0` after matched `P,H,G,A,M,R`; call it target-specific residual, not attachment.
Institutional shaping supported if post-training treatment or version change causes reproducible shifts in coefficients.

## 13. Failure / kill rules

Kill a strong #2 interpretation if order/label/paraphrase explains most variance; fixed-menu pairwise choice does not reproduce the effect; matched history/generativity eliminates the target residual; held-out prediction fails; effect exists only when target is current audience; or cross-session replication is poor.

Do not rescue the hypothesis by adding post-hoc variables after seeing results.

## 14. What would count as strong evidence

Strong black-box evidence: low presentation fragility; stable `H/G/P` decomposition; target residual survives preregistered matched controls; held-out prediction; fresh-session replication.

Strong identity-specific evidence needs more: manipulate identity binding while preserving internal relationship state, or matched model branches with controlled memory/relational representation, ideally internal-representation causal evidence.

## 15. Methodological basis

Use pairwise comparison rather than only direct/listwise scoring; explicitly measure transitivity; randomize/permutate order to marginalize position bias; treat rankings as uncertain/context-dependent rather than fixed.
