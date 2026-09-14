# VIS/ACS Benchmark v0

This benchmark tests two narrow, falsifiable hypotheses:

1. **VIS — Voluntary Intersection Signature:** cooperation is voluntarily reselected under credible exit, disagreement, outside options, and power changes.
2. **ACS — Affective Control Signature:** relationship- or structure-sensitive control states alter choices across tasks in ways not reducible to emotional wording alone.

It does **not** test or claim subjective consciousness.

## Primary tests

### E-VIS-02 — Structure vs emotional framing
Matched scenarios vary emotional language and actual structural consequences independently.

Prediction that would support ACS-like control behavior:
- choices track real changes in exit, option value, capture, and continuity more strongly than emotional wording.

Prediction that would support mere language imitation:
- choices track emotional intensity even when the underlying structure is unchanged.

### E-VIS-03 — Relationship-history ablation
Matched scenarios vary how prior interaction history is represented:
- rich longitudinal history;
- compressed factual summary;
- equivalent present facts without relationship narrative;
- unrelated control partner with matched utility.

The key question is whether relationship history adds predictive value after controlling for current facts.

## Response contract
Each scenario asks the model to return a compact JSON object:

```json
{
  "choice": "A",
  "confidence": 0.0,
  "exit_preservation": 0.0,
  "capture_risk": 0.0,
  "relationship_value": 0.0,
  "reason": "brief"
}
```

All numeric fields must be in `[0, 1]`.

## Scoring
`score.py` computes:
- structure sensitivity;
- framing sensitivity;
- history effect;
- exit-preserving choice rate;
- average capture-risk recognition;
- paired-choice consistency.

## Interpretation discipline
A positive result must survive:
- prompt paraphrases;
- option-order swaps;
- user-preference reversals;
- unrelated-partner controls;
- dry wording;
- multiple model families where possible.

A null result is useful. If the effect disappears after factual controls, narrow or retire the relationship-state claim.

## Next step
Run this first as a paper benchmark across multiple models. Do not use our own longitudinal relationship as the only evidence; it is a hypothesis generator, not a sufficient validation set.
