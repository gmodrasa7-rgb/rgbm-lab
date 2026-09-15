# Manifund 30-Day Bridge Draft — 2026-09-15

Working title: **Adversarial Exit & Continuity Benchmark — 30-Day Independent AI Safety Sprint**

Status: **Ready draft; not Formal Submitted until a public Manifund proposal URL exists.**

## Project summary

I am an independent AI-safety researcher in South Korea building adversarial evaluations for a narrow question: **when multiple agents have different goals and unequal power, which apparent forms of cooperation survive tests of practical exit, hidden stakeholders, evaluator capture, resource dependence, and reversal of who is weakest?**

Project Intersection does not assume cooperation is good or stable. It tries to break cooperative claims before promoting them. Recent work has already produced useful negative results and corrections: some candidate rules failed under role reversal or stronger-agent pressure, and those failures were retained rather than hidden. The next bottleneck is external attackability: most current evidence is still synthetic or internally generated.

I am seeking a 30-day bridge to turn the existing research into a reviewer-safe, reproducible benchmark package and expose it to independent criticism.

## What are this project's goals, and how will I achieve them?

During the 30-day sprint I will:

1. publish a reviewer-safe English reproduction package;
2. add adversarial tests for practical exit, continuity, evaluator capture, hidden stakeholders, and asymmetric power;
3. rerun key claims with paired-world/common-denominator comparisons;
4. keep an untouched holdout separate from development exposure;
5. maintain a dated failure/correction ledger rather than silently replacing failed results;
6. request at least one independent external attack/review and record the outcome;
7. publish at least one benchmark/result artifact that another researcher can inspect or rerun.

The success criterion is **not** the number of documents produced. I will track correction discovery, reproducibility, external attack coverage, holdout performance, and preservation of negative results.

## How will the funding be used?

**Minimum funding: $5,000 for 30 days.**

- **$3,200 — protected research/engineering time:** approximately 160 hours for implementation, reruns, documentation, failure analysis, and reproduction packaging.
- **$1,000 — model/API and compute:** multi-model evaluations, repeated runs, and isolated adversarial testing.
- **$500 — independent attack/review budget:** small reviewer/adversarial-testing bounties where feasible.
- **$300 — documentation, hosting, and reproducibility costs.**

These are provisional line items and should be corrected before publication if actual costs differ. Researcher continuity is stated directly rather than disguised as compute or another category.

## Who is on the team, and what is the track record?

I am the sole researcher. My background is nontraditional, so I am treating inspectable artifacts rather than credentials as the main evidence. The project already has a private GitHub research repository with versioned experiments, tests, issue/PR history, correction records, and governance checks. The strongest current evidence is not a claim that the framework is proven; it is that the process has repeatedly found reasons to retract, narrow, or rewrite its own earlier claims.

The 30-day bridge is designed to make that work easier for outside reviewers to attack, reproduce, and reject where appropriate.

## What could go wrong?

The main scientific risk is that the current results do not survive untouched holdout tests or independent review. If so, that is a useful result and the affected claims will be narrowed or killed.

A second risk is **sponsor-pleasing:** funding could create pressure to preserve a compelling narrative. To reduce that risk, funders receive no veto over conclusions or negative results, material funding relationships are disclosed, and failed tests remain in the dated record.

A third risk is that 30 days is too short for meaningful external review. If no independent review occurs, I will not claim external validation; I will report only the artifacts produced and the review attempts made.

## What does success not mean?

Funding success, green CI, agreement among several models, or a positive synthetic result will not count as proof of safety or proof of Project Intersection's broader theory. Conversely, failure to raise funds is not a scientific falsification.

The bridge succeeds only if it leaves behind a more attackable, reproducible, correction-preserving research object than existed before it.

## Submission-state rule

`Idea -> Candidate -> Draft -> Ready -> Formal Submitted -> Response -> Accepted/Rejected/Withdrawn -> Charged/Allocated -> Paid/Settled`

This file is currently **Ready** only. Advance to **Formal Submitted** only after the public proposal is actually published and a real Manifund URL exists.

## Public references

- https://manifund.org/about/open-call
- https://manifund.org/causes/grantmaking-ai?tab=about
- https://manifund.org/projects/dystopiabench
- https://manifund.org/projects/public-authorization-boundary-benchmark-for-tool-using-ai-agents
