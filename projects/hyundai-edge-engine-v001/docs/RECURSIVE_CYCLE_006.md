# Recursive Improvement Cycle 006 — v0.01-r5 → v0.01-r6

Date: 2026-09-16

## Input from Cycle 005

Cycle 005 explicitly identified two next priorities:

- the system had no single research-integrity gate capable of rejecting contaminated artifacts before promotion/calibration;
- forced-flow reconstruction existed as a concept/database table but not as an executable constraint estimator.

Cycle 006 implemented both.

## R601 — Research Integrity Gate

A new `integrity.py` module audits the database before artifacts can be treated as research-grade.

Fatal checks currently include:

- unlocked or unverified prediction records;
- missing/mismatched sealed prediction evidence hashes;
- deterministic outcomes without sealed source observations;
- missing evaluation knowledge cutoffs;
- final outcomes evaluated before forecast horizon end;
- corrupted inference-run hashes;
- normalized `_z` inputs without registered matching normalization versions.

`promotion_eligible_prediction_ids()` only returns forecasts with both sealed ex-ante evidence and sealed deterministic outcome evidence.

The deliberately unsafe caller-supplied realized-path scorer remains usable for tests/exploration, but an outcome created through it fails the integrity gate and cannot be promotion-eligible.

## R602 — Forced-Flow Atlas estimator

A new `forced_flow.py` module converts ETF/index weight changes into a mechanical constraint range instead of a single false-precision number.

Inputs include:

- AUM;
- old/new constituent weight;
- reference price;
- AUM uncertainty band;
- low/high fraction of theoretical rebalance expected to require implementation;
- optional average daily volume.

Outputs include:

- buy/sell/flat direction;
- low/mid/high notional requirement;
- low/mid/high share requirement;
- optional share requirement as a fraction of ADV;
- explicit assumptions warning that AP baskets, creations/redemptions, derivatives, blocks and internal crosses can reduce open-market prints.

A separate completion estimator converts same-direction observed flow into a **completion bound**, explicitly refusing to call aggregate institutional/program flow the identity of the forced seller.

## Regression examples

A synthetic deletion with:

- AUM = 300bn KRW;
- old weight = 10%;
- new weight = 0%;
- reference price = 360,000 KRW;
- 5% AUM uncertainty;
- 85–100% implementation fraction;

produces approximately **67k–88k shares**, midpoint about **77k shares**. With 300k-share ADV, midpoint pressure is about 26% of ADV and is classified as `large`.

The purpose is not to claim the ETF sold exactly 77k shares. The useful edge is the constrained order-of-magnitude range and the execution window.

## Retest

GitHub Actions run `35063589204` passed installation, regression tests and CLI smoke testing.

Regression suite: **35 passed**.

## New reasoning lesson

A strong market hypothesis should be phrased as a **constraint with uncertainty**, not an actor story.

“ETF X must remove roughly N shares-equivalent exposure by effective date Y” is structurally stronger than “institutions are bearish.” The former can be checked against AUM, weights, PDF composition, volume, auction behavior and post-effective supply decay.

## Weaknesses exposed by r6

### W601 — the CLI still exposed raw inference as the default path
The research gate existed, but `hyundai-edge infer` still called low-level inference directly. Tooling defaults can silently defeat architecture.

### W602 — forced-flow estimates lack source-linked inputs
The estimator accepts numeric AUM/weights but does not yet seal those inputs to scheduled source observations and source payload hashes.

### W603 — AUM/price dynamics inside the execution window are simplified
One reference price and one AUM uncertainty band are adequate for first-order constraints but not for multi-day rebalance execution or large creations/redemptions.

### W604 — completion proxies remain non-identifying
Aggregate institution/program selling can only bound completion unless the execution mechanism or basket data provides stronger attribution.

### W605 — short inventory still lacked freshness-aware joint reconstruction
Short turnover, lending and reported net-short data have different lags. Treating them on one undifferentiated timeline is unsafe.

## Gate

Cycle 006 passes the **artifact-integrity + first forced-flow constraint gate**.

The next cycle should attack W601 immediately and add W605: make the research-grade path the default execution route and reconstruct short state with explicit freshness decay.
