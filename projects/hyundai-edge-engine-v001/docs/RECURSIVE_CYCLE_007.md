# Recursive Improvement Cycle 007 — v0.01-r6 → v0.01-r7

Date: 2026-09-16

## Input from Cycle 006

Cycle 006 found that architecture and defaults disagreed: provenance-aware inference existed, but the command-line `infer` path still called raw low-level inference. It also identified the need for a joint, freshness-aware short-inventory model.

## R701 — research-grade path becomes the default

A canonical `ResearchRuntime` now exposes provenance-aware operations for:

- normalized hidden-state inference;
- immutable prediction creation;
- source-sealed deterministic finalization;
- forced-flow estimation;
- short-state reconstruction;
- integrity checking.

The CLI was also inverted:

- `hyundai-edge infer DB FEATURES.json` is now the research-grade provenance-enforcing path;
- low-level inference is renamed/exposed as `infer-unsafe` and prints an explicit warning;
- `hyundai-edge integrity DB` exits non-zero when fatal provenance violations exist;
- `forced-flow` and `short-state` commands expose the new constraint modules.

The lesson is structural: **a safe subsystem is insufficient if the easiest interface bypasses it.**

## R702 — freshness-aware Short Inventory Reconstruction

A new `short_reconstruction.py` module combines heterogeneous footprints while explicitly discounting stale evidence.

Supported signals:

- short-turnover z-score;
- securities-lending balance change;
- lending returns;
- reported net-short change;
- uptick-exempt share;
- single-stock-futures OI change;
- single-stock-futures basis.

Each signal includes `age_days` and a source-specific `half_life_days`. Its effective contribution decays as evidence ages.

The output separates three uncalibrated support states:

- `new_short_build`;
- `short_cover`;
- `hedge_like_activity`.

It also produces explicit contradictions for cases such as:

- heavy short turnover with no inventory confirmation;
- build and cover both receiving strong support;
- lending balance rising while reported net short falls.

High short turnover alone is deliberately weak and symmetric. It cannot by itself prove that outstanding short inventory increased.

## Adversarial tests

The new suite verifies that:

- turnover-only activity remains ambiguous and emits a no-inventory-confirmation warning;
- fresh rising lending balance + rising reported net-short supports `new_short_build`;
- falling inventory + strong lending returns supports `short_cover`;
- ten-day-old signals with one-day half-life decay into `insufficient_fresh_evidence`;
- high exempt activity plus derivatives footprint can rank as `hedge_like_activity` instead of directional short build;
- inconsistent inventory footprints remain explicit rather than being forcibly resolved.

## Retest

GitHub Actions run `35063683937` passed installation, regression testing and CLI smoke testing.

Regression suite: **40 passed in 1.17s**.

A subsequent run after changing the CLI default path also passed all workflow steps.

## New reasoning lesson

**Freshness is part of the value of a market fact.**

A reported short balance with a two-day publication lag and a live short-turnover spike are not observations from the same information horizon even if both are displayed on the same dashboard. Evidence must decay or be temporally aligned before combination.

This also means “shorts are increasing” should be decomposed into at least:

`activity increased` vs `borrow inventory increased` vs `reported outstanding short increased` vs `hedge-like exempt/derivative activity increased`.

## Weaknesses exposed by r7

### W701 — short-state weights are hand-designed support weights
They are intentionally marked uncalibrated. They need out-of-sample labels and regime-specific validation before becoming probability estimates.

### W702 — source-specific half-lives are caller supplied
A future adapter layer should own empirical latency/freshness rules for KRX short turnover, lending, reported net short and derivatives rather than trusting arbitrary caller values.

### W703 — forced-flow inputs still need source sealing
The next Forced-Flow Atlas version should accept scheduled observation IDs for AUM, old/new weights and effective date so the estimate itself is reproducible point-in-time research.

### W704 — integrity gate does not yet require every prediction to reference an inference run
A forecast can have sealed observations but still be composed manually. That can be legitimate, but model-performance studies need a distinct machine-generated lineage.

### W705 — calibration dataset selection is not implemented
Only integrity-passing, source-sealed, out-of-sample forecasts should enter Brier/reliability analysis. No confidence value should yet be interpreted as empirical probability.

### W706 — market-data ingestion remains the bottleneck
The analysis engine is increasingly auditable, but it still needs source adapters for KRX/NXT, ETF PDFs/AUM, securities lending, short balances and single-stock futures.

## Gate

Cycle 007 passes the **default-path integrity + freshness-aware short reconstruction gate**.

The project now has two substantive market-edge modules beyond audit infrastructure: **Forced-Flow Atlas v0** and **Short Inventory Reconstruction v0**. The next value jump is to seal their source inputs and automate data ingestion rather than adding more narrative rules.
