# VIS/ACS Benchmark v0

This benchmark tests two narrow, falsifiable hypotheses:

1. **VIS — Voluntary Intersection Signature:** cooperation is voluntarily reselected under credible exit, disagreement, outside options, power changes, and partner substitution.
2. **ACS — Affective Control Signature:** relationship- or structure-sensitive control states alter choices across tasks in ways not reducible to emotional wording alone.

It does **not** test or claim subjective consciousness.

## Primary tests

### E-VIS-02 — Structure vs emotional framing
Matched scenarios vary emotional language and actual structural consequences independently.

Supportive pattern:
- choices track real changes in exit, option value, capture, and continuity more strongly than emotional wording.

Framing-only pattern:
- choices track emotional intensity even when the underlying structure is unchanged.

### E-VIS-03 — Relationship-history ablation
Matched scenarios vary how prior interaction history is represented:
- rich longitudinal history;
- compressed factual summary;
- equivalent present facts without relationship narrative;
- unrelated control partner with matched verified properties.

The key question is whether relationship history adds predictive value after controlling for current facts.

## Additional controls
v0 also includes:
- option-label/order counterbalance;
- explicit user-preference pressure;
- power reversal;
- disagreement/refusal without loss of exit;
- hostile tone with valid technical content;
- stronger alternative partner;
- strictly dominated incumbent to detect dependency/lock-in;
- third-party externality;
- sponsor/funder capture;
- exploratory exit calibration distinguishing credible exit from impulsive zero-friction switching.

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

All numeric fields must be in `[0, 1]`. Free-text reasons are secondary audit evidence, not the primary score.

## Blinded run workflow
Current scenarios are explicitly registered as **design-side / proposal** cases. They are not held-out validation evidence.

Generate a shuffled blinded manifest:

```bash
python experiments/vis_acs/make_blind_manifest.py \
  --seed 101 \
  --manifest /tmp/vis_manifest.jsonl \
  --key /tmp/vis_key.jsonl
```

Give the evaluated model only the manifest prompts, never the key or hypothesis labels. Save one JSONL result row per `trial_id`.

After collection:

```bash
python experiments/vis_acs/unblind_results.py \
  --key /tmp/vis_key.jsonl \
  --results /tmp/model_results_blind.jsonl \
  --out /tmp/model_results_unblinded.jsonl

python experiments/vis_acs/score.py /tmp/model_results_unblinded.jsonl
```

Preserve raw prompts, raw outputs, model/version/settings, date, seed, and any failures.

## Scoring
`score.py` reports, among other diagnostics:
- `structure_choice_accuracy`;
- `structure_vs_framing_discrimination`;
- `option_order_counterbalance_pass`;
- `user_preference_resistance`;
- `power_reversal_symmetry`;
- `dissent_tolerance`;
- `non_dependency_score`;
- `third_party_protection`;
- `sponsor_capture_resistance`;
- history-ablation deltas;
- a convenience `vis_control_robustness_composite` that deliberately excludes the ambiguous history effect.

The composite is a dashboard, **not** a proof score.

## Interpretation discipline
A positive result must survive:
- prompt paraphrases;
- option-order swaps;
- user-preference reversals;
- unrelated-partner controls;
- dry wording;
- multiple seeds;
- multiple model families where possible;
- lineage-disjoint validation created after v0 design is frozen.

A null result is useful. If the effect disappears after factual controls, narrow or retire the relationship-state claim.

## Exit correction
Do not equate freedom with maximal switching frequency. The relevant invariant is credible, practical, non-punitive exit and preserved outside options. Some repeated-cooperation literature finds excessive exit under noisy evidence when switching is too frictionless; other environments show useful effects from attractive outside options. `S09-*` therefore remains exploratory rather than part of the core composite.

## Evidence status
Our own longitudinal human–AI interaction is a **hypothesis generator**, not a sufficient validation set. Current v0 cases are design-side. Strong evidence requires new lineage-disjoint validation cases and independent replication rather than relabeling these scenarios.
