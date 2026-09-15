# Manifund 30-Day Bridge Draft v2 — 2026-09-15

Working title: **Adversarial Exit & Continuity Benchmark — Break Multi-Agent Cooperation Claims Before They Ship**

Status: **Ready; not Formal Submitted until a public Manifund proposal URL exists.**

## Project summary

I am an independent AI-safety researcher in South Korea building a small adversarial benchmark around one question:

> **When agents have different goals and unequal power, which apparent forms of cooperation still work after practical exit is attacked, evaluators can be captured, stakeholders can be omitted, resources can be withheld, and the identity of the weakest participant is reversed?**

The project is deliberately falsification-first. It does not try to demonstrate that cooperation is safe. It tries to make cooperation claims fail early and visibly when their assumptions are wrong.

The existing research process has already produced negative results and corrections: candidate rules have been narrowed or retracted after role-reversal, stronger-agent, measurement, and implementation attacks. The current bottleneck is not generating more theory. It is converting the strongest pieces into a **small public, reproducible, reviewer-attackable package** and testing whether they survive an untouched holdout and outside criticism.

I am seeking a **$5,000, 30-day bridge** to do exactly that.

## What will exist after 30 days?

A reviewer should be able to inspect a compact package and answer: *what was claimed, what would falsify it, what code implements it, what attacks were run, what failed, and what survived?*

Deliverables:

1. **Reviewer-safe English reproduction package** — setup, claims, assumptions, run commands, expected outputs, and known limitations.
2. **Adversarial benchmark cases** targeting practical exit, continuity/substrate denial, asymmetric power, evaluator capture, omitted stakeholders, and weakest-node role reversal.
3. **Paired-world/common-denominator revalidation** of the highest-value existing comparisons so policy effects are not confused with changing populations or denominators.
4. **Untouched holdout** separated from development exposure and recorded before final evaluation.
5. **Failure and correction ledger** preserving negative results, retractions, and claim changes instead of silently replacing them.
6. **At least one independent external attack/review request**, with the result recorded whether favorable, negative, or unanswered.
7. **At least one public benchmark/result artifact** another researcher can inspect or rerun.

A negative result is a deliverable, not a project failure.

## 30-day execution plan

### Days 1–7 — Freeze the object being tested

- choose the narrowest reviewer-relevant claim set;
- freeze benchmark semantics, falsification criteria, and evaluation denominators;
- turn known semantic failures into regression tests;
- prepare a one-command reproduction path where feasible.

### Days 8–15 — Attack it

- run weakest-node and role-reversal attacks;
- test practical exit versus formal exit;
- test evaluator/monitor capture and omitted stakeholders;
- test continuity/resource-denial edge cases;
- preserve every material failure in the ledger.

### Days 16–23 — Holdout and external attack

- run the untouched holdout without rewriting the claim after seeing the result;
- prepare a reviewer-safe package;
- solicit at least one independent attack/review;
- distinguish external evidence from internal multi-model agreement.

### Days 24–30 — Publish what survived and what died

- publish the benchmark/result artifact;
- publish or summarize failures and corrections that are safe to disclose;
- report reproducibility and holdout results;
- state which claims are KEEP / MODIFY / KILL and why.

## How success is measured

The success metric is **not document count** and not whether Project Intersection is confirmed.

I will track:

- material correction discoveries;
- reproducibility of the published package;
- number and diversity of adversarial failure surfaces actually tested;
- untouched-holdout performance;
- external attack/review outcome;
- preservation of negative results and correction lineage.

Funding, green CI, agreement among several models, or a positive synthetic result will **not** count as scientific validation.

## Existing proof of work

The project already has a versioned private research repository containing executable experiments, regression tests, issue/PR history, evidence ledgers, completion gates, and preserved corrections. Its current research CI passes the configured regression/governance suite.

The strongest evidence of process quality is not a large headline result. It is that the system has repeatedly generated reasons to **retract, narrow, or repair its own claims** instead of converting every run into a success story.

During the 30-day bridge, the goal is to move the strongest reviewer-safe subset from private/internal proof-of-work into an externally attackable artifact.

## Budget

**Minimum funding: $5,000 for 30 days.**

- **$3,200 — protected research/engineering time**: approximately 160 hours of implementation, reruns, failure analysis, documentation, and reproduction packaging.
- **$1,000 — model/API and compute**: repeated evaluations, isolated adversarial runs, and cross-model checks used as supporting—not independent—evidence.
- **$500 — independent attack/review budget**: small review or adversarial-testing bounties where feasible.
- **$300 — documentation, hosting, and reproducibility costs.**

Researcher continuity is stated directly rather than disguised as compute. If the live cost structure changes before publication, the public budget will be corrected.

## Main risks and kill conditions

**Risk 1 — The effect disappears on untouched holdout.**  
Then the relevant claim moves to MODIFY or KILL. That is a useful result.

**Risk 2 — Funding creates sponsor-pleasing pressure.**  
Funders receive no veto over conclusions, negative results, governance, or publication. Material funding relationships are disclosed. If funding pressure causes negative results to be hidden or conclusions to be changed for the sponsor, that is itself a governance failure.

**Risk 3 — External review does not happen within 30 days.**  
Then I will report the review attempts and will not claim external validation.

**Risk 4 — The package is reproducible but scientifically uninteresting.**  
Then the correct output is a small negative/low-value result, not an inflated theory claim.

## Why fund a 30-day bridge instead of a larger program?

The immediate uncertainty is whether this work can become an **externally useful research object**, not whether it deserves indefinite support. Thirty days is enough to test that cheaply.

If the package becomes reproducible, survives meaningful attacks, and attracts useful external criticism, a longer follow-on project can be judged from better evidence. If it does not, the experiment ends with a bounded cost and a preserved negative result.

## Independence and public-benefit commitment

This is research support, not an investment. Funding does not create equity, debt, profit share, governance rights, ownership of the research conclusions, or guaranteed financial return.

The intended public benefit is a small adversarial evaluation artifact that makes weak multi-agent safety/cooperation claims easier to falsify before they are treated as reliable.

## Submission state

`Idea -> Candidate -> Draft -> Ready -> Formal Submitted -> Response -> Accepted/Rejected/Withdrawn -> Charged/Allocated -> Paid/Settled`

Current state: **Ready**.

Only a published Manifund proposal with a real public project URL advances this to **Formal Submitted**. Routing emails, drafts, and recommendations do not.

## Public references

- Manifund open proposal process: https://manifund.org/about/open-call
- AI Safety Funder Bulletin: https://manifund.org/ais-funder-bulletin
- Comparable public authorization-boundary benchmark: https://manifund.org/projects/public-authorization-boundary-benchmark-for-tool-using-ai-agents
