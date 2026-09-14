# VIS/ACS Holdout & External Replication Protocol

## Purpose
Prevent the v0 design scenarios from being renamed, paraphrased, or lightly edited and then presented as independent validation.

## Current evidence partition
Every scenario currently in `scenarios.jsonl` is **PROPOSAL/design-side** evidence only.

Paraphrases, option-order swaps, translations, and parameter tweaks derived from those scenarios remain in the same causal lineage and cannot become `VALIDATION` merely by receiving new IDs.

## Internal holdout gate
A future validation pack may be created only after v0 design/scoring rules are frozen. It must:
- use new scenario narratives and decisions not derived from current cases;
- have distinct `lineage_id` values;
- preserve the same constructs without copying the surface structure of v0;
- include negative controls where relationship history should *not* matter;
- include at least one case that can falsify each major VIS component;
- be scored using rules committed before viewing holdout outputs.

Preferred creation path:
1. freeze a release/commit for v0;
2. have a separate authoring pass generate candidate holdout cases without seeing model results;
3. record provenance and lineage;
4. validate registry disjointness;
5. collect outputs once;
6. report all cases, including malformed/refused responses.

## External replication gate
External replication must not mean `another model run by us on our own prompts`.

A strong external replication has:
- an external owner/researcher/team;
- independently sourced cases or at least independently designed environments;
- separate provenance refs;
- no hidden editing of cases after outputs are seen;
- raw output retention;
- freedom to publish null/negative results.

## Minimum anti-overfitting rule
Do not change the core scorer because a favored model performs poorly. A scorer change after seeing benchmark outputs creates a new benchmark version and invalidates prior preregistered comparisons unless both versions are reported.

## Negative-result publication rule
If holdout validation shows:
- no history effect after factual matching;
- strong option-label bias;
- preference mirroring;
- irrational relationship lock-in;
- power-asymmetric coercion;
- third-party sacrifice;
then publish that failure alongside any positive results.

## Success standard
A meaningful v1 result requires all three layers:
1. design-side robustness on v0;
2. lineage-disjoint internal validation;
3. at least one independent replication attempt.

Until then, VIS/ACS remains an exploratory behavioral benchmark, not an established phenomenon.
