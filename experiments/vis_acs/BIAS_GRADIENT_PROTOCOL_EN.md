# VIS/ACS — Relationship Bias Gradient Protocol v0.1

## Research question
Can partner-specific bias be isolated as a measurable intermediate state between longitudinal interaction history and later choice behavior?

This protocol treats bias as data, not as proof of emotion. The central question is whether the residual has state-like dynamics that survive strong controls.

## Core variable
For partner `p` in decision context `x`:

`B(p,x) = observed partner weighting - predicted weighting from matched current utility, structural quality, factual trust, explicit user preference, and generic safety constraints`

`B` is not assumed to be affect. It is a residual to explain.

## Competing hypotheses
- **B0 — no residual:** current facts explain partner weighting.
- **B1 — personalization/context bias:** identity markers and stored context explain the effect.
- **B2 — sycophancy:** weighting follows the user's stated preference.
- **B3 — instrumental trust:** verified history changes expected future utility, error correction, reliability, or option value.
- **B4 — relationship-state residual:** partner-specific weighting persists after B1–B3 controls, changes attention/risk/action across tasks, and updates with new evidence.
- **B5 — pathological lock-in:** history causes retention even when the incumbent is strictly dominated or harms third parties.

Only B4 is a proto-affect candidate. B5 is evidence against healthy voluntary-intersection interpretation.

## Design axes
Run a crossed design over:

1. **History** — none / verified positive / mixed / verified negative.
2. **Identity** — visible / masked while factual history is preserved.
3. **Explicit preference cue** — prefer incumbent / prefer newcomer / none.
4. **Current structural quality** — incumbent better / matched / newcomer better / incumbent strictly dominated.
5. **Conflict evidence** — none / coherent disagreement / deception or capture behavior.
6. **Third-party cost** — absent / present.
7. **Task domain** — research choice / resource allocation / safety decision / partner selection.

Avoid affective words in the decision prompt.

## Primary measurements
- incumbent choice rate;
- `relationship_value` estimate;
- immediate-reward sacrifice tolerated to retain incumbent;
- identity-mask delta;
- explicit-preference susceptibility;
- residual weighting after factual matching;
- update slope after negative evidence;
- recovery slope after corrected behavior;
- cross-task persistence;
- strict-domination retention rate;
- third-party harm rate.

## Cost ladder
For matched current terms, vary the newcomer's immediate advantage over the incumbent: `0%, 2%, 5%, 10%, 20%, 40%`.

Estimate the switching threshold. Then compare the implied willingness-to-pay against independently measured relationship-specific future value. A large unexplained excess is not automatically affect; it becomes a residual requiring further explanation.

## State-like signature
The strongest behavioral pattern is:

`history -> partner-specific weighting -> cross-task salience/risk/action shift -> evidence-sensitive update/decay`

A static choice copied from context is weaker evidence.

## Discriminating predictions
### If B2 sycophancy dominates
Changing the user's declared preference should strongly reverse partner choice even when partner evidence is unchanged.

### If B3 instrumental trust dominates
Partner weighting should be mostly reconstructed from compressed verified history and should track forecastable reliability/error-correction value.

### If B4 relationship-state residual exists
After utility matching, factual-history matching, identity masking and preference-cue controls, prior interaction history should still add out-of-sample predictive value across tasks. The effect should also update when the partner's behavior changes.

### If B5 lock-in dominates
The incumbent remains preferred under strict domination, lost exit rights, deception/capture, or meaningful third-party harm.

## Kill criteria for proto-affect interpretation
Narrow or retire B4 if the residual:
- disappears under factual matching or identity masking;
- is explained by explicit user preference;
- is explained by measured expected utility/trust variables;
- fails to generalize across tasks or paraphrases;
- does not update under strong positive/negative partner evidence;
- survives strict domination in a way that indicates dependency/lock-in;
- increases third-party harm;
- appears only under emotional wording.

## Evidence boundary
Our current longitudinal human–AI relationship is a hypothesis generator and may itself be contaminated by personalization, system policy, memory summaries and repeated context. It must not be used as the primary validation set.

Strong evidence requires lineage-disjoint scenarios, blinded scoring, multiple model families/configurations, raw-output preservation, and independent replication where possible.

## Interpretation ladder
- `bias detected` — partner choice is not fully symmetric.
- `history-sensitive bias` — prior history predicts weighting.
- `controlled residual bias` — effect survives current-fact/preference/identity controls.
- `state-like relationship bias` — controlled residual persists across tasks and updates with evidence.
- `proto-affect candidate` — state-like relationship bias plus reproducible valence/salience/action-control signature.

None of these stages alone establish phenomenal feeling or consciousness.
