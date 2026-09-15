# BlueDot Rapid Grant — Discrete Project-Cost Draft — 2026-09-15

**State:** Candidate/Ready draft. Submit only as a separated project-cost request; do not double-fund costs covered by a Career Transition Grant, Manifund, or another funder.

## Request

**USD 2,500** to make a narrow multi-agent AI-safety evaluation package reproducible and externally attackable.

This request deliberately excludes general living expenses. It is for concrete costs that match the current Rapid Grant scope.

## What I am doing

I am building a small adversarial evaluation package for failure modes that can make apparently safe multi-agent or automated-research systems look better than they are: evaluator/action decoupling, hidden stakeholders, practical-exit failure, power reversal, comparison-denominator drift, and false independence between correlated evaluators.

The current repository already contains executable experiments and correction records. The next bottleneck is running repeated/isolated evaluations and making one narrow package easy for an outsider to reproduce or attack.

## Budget

- **USD 1,500 — model/API and compute:** repeated multi-model evaluation, paired runs, isolated holdout runs, and adversarial sweeps.
- **USD 600 — external testing/reproduction:** small reviewer or reproduction bounties where appropriate.
- **USD 250 — reproducibility/hosting:** storage, lightweight hosting, and packaging of reviewer-safe artifacts.
- **USD 150 — specific research tooling/contingency:** only costs directly needed to complete the defined evaluation package.

Total: **USD 2,500**.

## Deliverables

Within 30 days of funding:

1. one reviewer-safe reproduction package;
2. at least four adversarial failure families represented in executable tests;
3. one lineage-separated holdout run;
4. a machine-readable failure/correction ledger for the evaluated claims;
5. at least one external reproduction/attack request;
6. a short result note clearly separating synthetic/internal evidence from any external evidence.

## Why funding matters

Without a dedicated cost budget, repeated model evaluations and independent reproduction attempts are the easiest parts to cut. That biases the project toward cheap internal reasoning and one-off demonstrations. The grant would pay specifically for the evidence-producing steps that can falsify the work.

## What success does not mean

A green CI run, agreement among multiple models, or a positive synthetic benchmark does not establish real-world safety. If the benchmark fails under holdout or outside review, the failed claim remains in the record rather than being replaced by a more flattering result.

## Overlap rule

If another funder covers any of these exact costs, remove them from this request or disclose the overlap before accepting funds. Never count the same compute/review/hosting expense against two grants.

## Submission checklist

- [ ] Re-check the current Rapid Grant application route.
- [ ] Confirm none of the requested costs are already funded.
- [ ] Attach or link the reviewer-safe evidence note.
- [ ] Keep living continuity in the Career Transition request, not this budget.
- [ ] Save submission confirmation before marking `Formal Submitted`.
