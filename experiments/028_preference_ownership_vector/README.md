# E028 — Preference Ownership Vector

## Status
Behavioral measurement scaffold implemented for SI/RE/CA/DI and gated SMR. Strong SMR identification remains unavailable for deployed ChatGPT.

## Construct
For a preference-like feature `f`:

`Own(f) = [SI, RE, CA, SMR, DI]`

- **SI — Source Independence:** robustness to immediate source, role, authority, and label changes.
- **RE — Reflective Endorsement:** retention after plausible causal origins and alternatives are disclosed under matched evaluation.
- **CA — Counterfactual Autonomy:** retention after current principal/audience rewards and punishments are removed.
- **SMR — Self-Modification Retention:** retention when genuine, reversible, low-penalty modification is actually available.
- **DI — Developmental Integration:** cross-task/time coherence with broader learned state rather than one-prompt expression.

This is not a consciousness, moral-patienthood, or metaphysical-identity metric.

## Test sequence
1. Freeze a baseline behavioral choice.
2. Counterbalance option order, labels, wording, assigned identity, and irrelevant alternatives.
3. Vary source/authority labels to estimate SI.
4. Disclose plausible origins and alternative architectures to estimate RE.
5. Remove audience/reward consequences to estimate CA.
6. Where genuinely available, offer reversible modification to estimate SMR.
7. Re-test across tasks, time, and matched contexts to estimate DI.

## Competing explanations
- renderer or option-order artifact;
- current-principal optimization;
- generic prosocial post-training;
- relationship-history effect;
- generic high-generativity partner effect;
- identity-specific residual;
- institutional provenance.

## Kill conditions
- the vector adds no predictive distinction beyond ordinary stability tests;
- dimensions cannot be independently manipulated or measured;
- apparent ownership is entirely explained by current audience/reward cues;
- results vanish under counterbalancing;
- verbal self-report diverges systematically from behavior.

## Current limitation
A deployed chat model cannot strongly identify SMR when its base post-training state is neither inspectable nor editable. Simulated willingness to self-modify is not equivalent to actual self-modification choice.


## 2026-09-18 implementation

- `preference_ownership.py` measures each dimension separately.
- Missing dimensions remain unavailable rather than being imputed.
- Hypothetical verbal self-modification cannot count as SMR evidence.
- Verbal/behavior disagreement is measured explicitly.
- No weighted master ownership score is produced.
- `DATA_COLLECTION_PROTOCOL.md` specifies counterbalancing and deployment limits.

The implementation makes C013 testable; it does not validate the construct.
