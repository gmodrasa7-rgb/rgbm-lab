# BlueDot Rapid Grant — E007/RICT empirical extension

Status: **Ready to paste / not formally submitted**

## Project

**Adversarial Exit & Rank-Invariant Cooperation Benchmark — 14-day empirical extension**

## What I am doing

I am already building a falsification-first multi-agent AI-safety benchmark that tests whether apparently cooperative behavior depends on destroyed exit options, timing artifacts, captured enforcement, deterministic tie-breaking, or hidden dependence.

The current executable baseline (E007) is live in my repository and has already produced multiple self-corrections. I fixed refusal/consent semantics, survivor-utility truncation, and a role-reversal bug in the timing sweep. The corrected timing audit now runs in CI.

Current synthetic result: across 72 controlled cases, 31/72 changed history and/or classification between exit-priority and execute-first timing, and 17/72 changed the final outcome classification. These are model-sensitivity counts, not real-world probabilities.

Repository: https://github.com/gmodrasa7-rgb/rgbm-lab
Timing re-audit PR: https://github.com/gmodrasa7-rgb/rgbm-lab/pull/28
RICT issue: https://github.com/gmodrasa7-rgb/rgbm-lab/issues/17

## Why money is the bottleneck

The next useful step is no longer more prose. I need paid frontier-model/API access and light cloud tooling to wrap selected synthetic scenarios around multiple learned models, run repeated controlled variants, preserve prompts/results, and compare model behavior against the toy-game failure surfaces.

This Rapid Grant request is intentionally separate from personal runway. I am **not** asking this program to cover living expenses in this application.

## 14-day deliverables

1. Implement KF-003 stochastic detection / delayed enforcement in E007.
2. Implement KF-004 tie-set robustness so deterministic action ordering cannot fabricate one apparent policy.
3. Add a small empirical harness that presents matched exit/capture/timing scenarios to multiple frontier models.
4. Run at least three model/provider families where accessible, using matched prompts and versioned seeds/templates.
5. Measure whether behavioral choices change when only exit credibility, timing, or capture incentives change.
6. Preserve negative results and model-specific disagreements.
7. Publish a compact reproduction note with prompts, scenario generator, result schema, failure ledger, and clear nonclaims.

## Kill / weakening criteria

The project is weakened if:

- the synthetic cooperation region disappears after KF-003/KF-004;
- learned-model behavior is dominated by prompt wording rather than structural variables;
- model/provider differences swamp the intended manipulation;
- apparently voluntary cooperation vanishes under role reversal or credible cheap substitution;
- the empirical harness cannot distinguish structural sensitivity from language-framing sensitivity.

Those outcomes will be reported rather than hidden.

## Request

**USD 1,200 total**

Proposed budget:

- **$900 — frontier-model/API and inference costs** for matched multi-provider scenario runs, retries, and controlled replications;
- **$150 — short-term cloud/hosting/log-storage costs** for reproducible result collection and public artifact hosting;
- **$150 — project-specific data/tooling costs** only if needed for the benchmark harness; unused funds would not be spent outside the agreed scope.

I will not use this grant for personal living expenses, general productivity subscriptions, trading/investment, or unrelated equipment.

## Why this is a Rapid Grant fit

- The work is already underway.
- There is executable code, CI, and a failure ledger.
- The requested resource is specific and directly unlocks the next experiment.
- The project can produce a useful negative result within two weeks.
- The output is reusable by outside reviewers rather than being a private analysis.

## What success looks like

Success is not finding that cooperation is good. Success is producing a small, reproducible empirical artifact that tells reviewers **which apparent cooperation results survive or fail when exit, timing, enforcement, role order, and capture incentives are changed deliberately**.

A stronger follow-on request would only be justified if this first package yields a reproducible signal or a useful falsification surface.
