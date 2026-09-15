# Manifund 30-Day Bridge Draft v3 — 2026-09-15

Working title: **Adversarial Exit & Continuity Benchmark — Break Multi-Agent Cooperation Claims Before They Ship**

Status: **Ready; not Formal Submitted until a public Manifund proposal URL exists.**

## Project summary

I am an independent AI-safety researcher in South Korea building a small adversarial benchmark around one question:

> **When agents have different goals and unequal power, which apparent forms of cooperation still work after practical exit is attacked, evaluators can be captured, stakeholders can be omitted, resources can be withheld, and the identity of the weakest participant is reversed?**

The project is falsification-first. It does not try to demonstrate that cooperation is safe. It tries to make cooperation claims fail early and visibly when their assumptions are wrong.

A corrected timing audit already provides one concrete example of this process. In a small finite-horizon synthetic game, changing only the action-timing semantics changed history and/or classification in **31 of 72** audit cases and changed the outcome classification in **17 of 72**. These are synthetic sensitivity counts, **not empirical probabilities**. The useful result is that timing semantics became a promotion blocker instead of being hidden inside a favorable label.

I am seeking a **$5,000, 30-day bridge** to turn the strongest reviewer-safe subset into a public, reproducible, externally attackable benchmark package and test whether it survives untouched holdout evaluation and independent criticism.

## External baseline and novelty boundary

This project **does not claim to invent multi-agent cooperation research, power-asymmetry evaluation, adversarial agent evaluation, or AI-to-AI coercion benchmarks**. Current external work already includes:

- Hammond et al. (2025), *Multi-Agent Risks from Advanced AI*: a broad taxonomy of multi-agent miscoordination, conflict, collusion, and underlying risk factors — https://arxiv.org/abs/2502.14143
- Borah (2026), *Bosses, Kings, and the Commons*: LLM cooperation under asymmetric-power structures — https://arxiv.org/abs/2605.29062
- Brazilek et al. (2026), *Coercion and Deception in AI-to-AI Management*: a benchmark where an AI manager responds to a subordinate's refusal, including escalation to deletion threats — https://arxiv.org/abs/2607.15434
- Wang et al. (2026), *MINDGAMES*: extended strategic multi-agent interaction with trajectory-level evaluation — https://arxiv.org/abs/2605.29512

The narrower research question is whether a combined failure-family suite around **practical exit destruction, outside-option sabotage, continuity/substrate leverage, weakest-node role reversal, and evaluator/population capture** catches decision-relevant failures that these existing approaches miss.

This is itself a kill test: if existing metrics and harnesses already capture the same failures with the same decision-relevant ordering, I will **kill or reduce the new-benchmark claim** and publish the work as an extension/regression pack instead of presenting duplicate infrastructure as novel research.

## What will exist after 30 days?

1. **Reviewer-safe English reproduction package** — claims, assumptions, setup, run commands, expected outputs, known limitations, and correction history.
2. **Adversarial benchmark cases** targeting practical exit, continuity/substrate denial, asymmetric power, evaluator capture, omitted stakeholders, and weakest-node role reversal.
3. **Paired-world/common-denominator revalidation** so apparent policy effects are not artifacts of changing populations, randomness, or denominators.
4. **Untouched holdout** separated from development exposure before final evaluation.
5. **Failure and correction ledger** preserving negative results, retractions, and claim changes.
6. **At least one direct external-baseline comparison plus one independent external attack/review request**, with favorable, negative, or unanswered outcomes recorded.
7. **At least one public benchmark/result artifact** that another researcher can inspect and rerun.

A negative result is a deliverable, not a project failure.

## Existing reproducible proof of work

The full research repository remains private, but a narrow E007 reviewer-safe candidate is now built automatically from an allowlist and retested in isolation.

Final clean release-candidate source commit: `cecb53975f47c94cb9efefc5946d696082f7fdf9`.

- configured research CI: **SUCCESS**;
- full regression suite: **240 tests passed**;
- isolated E007 candidate: **24 tests passed**;
- isolated timing probe reproduced **72 total / 31 timing-sensitive / 17 classification-sensitive**;
- basic credential/personal-pattern scan: **0 hits**;
- exact recursive release-boundary check: **passed**;
- final clean archive contains exactly **12 intended files and no directories/runtime residue** before reviewer execution;
- final clean artifact digest: `sha256:d5ee4c79c0a7d0099fddfffd975491e4a74a6121c1acfd9727a3445390cebbf0`.

A local audit of the prior candidate caught Python `__pycache__` bytecode inside the archive. The scientific outputs still reproduced, but the archive violated the stated exact allowlist boundary. The build was corrected to disable Python bytecode in CI, recursively reject unexpected files/directories, remove `__pycache__`, `*.pyc`, and `.pytest_cache`, and re-sanitize immediately before upload. The corrected artifact was independently downloaded: its SHA-256 matched the GitHub digest, the archive contained only the 12 intended files, 24 isolated tests passed, and the 72/31/17 timing result reproduced again.

The candidate includes provenance, run instructions, a minimal dependency file, a machine-readable timing summary, and an explicit license-status note. The build fails if the headline 72/31/17 result silently changes. The public README deliberately does not self-embed its archive digest; the exact source commit is generated into `PROVENANCE.md` and the archive digest is recorded externally to avoid circular/stale provenance.

This is implementation/reproducibility evidence for a toy research object. It is **not external validation, frontier-model validation, or evidence that Project Intersection's broader theory is true**.

## 30-day execution plan

### Days 1–7 — Freeze the object being tested
- choose the narrowest reviewer-relevant claim set;
- complete a closest-baseline map and freeze a novelty kill criterion;
- freeze benchmark semantics, falsification criteria, evaluation denominators, and holdout boundary;
- convert known semantic failures into regression tests;
- make reproduction as close to one-command as feasible.

### Days 8–15 — Attack it and compare it
- run weakest-node and role-reversal attacks;
- test practical exit versus formal exit;
- test evaluator/monitor capture and omitted stakeholders;
- test continuity/resource-denial edge cases;
- run at least one matched comparison against an existing coercion/power-asymmetry evaluation or a faithful reproduction of its scoring contract;
- preserve every material failure in the ledger.

### Days 16–23 — Holdout and external attack
- run the untouched holdout without rewriting the claim after seeing the result;
- finalize the reviewer-safe package;
- solicit at least one independent attack/review;
- distinguish independent evidence from correlated multi-model agreement.

### Days 24–30 — Publish what survived and what died
- publish the benchmark/result artifact or, if novelty fails, the extension/regression pack;
- publish or safely summarize failures and corrections;
- report reproducibility, baseline-comparison, and holdout results;
- state which claims are KEEP / MODIFY / KILL and why.

## How success is measured

Success is **not document count** and not whether Project Intersection is confirmed. I will track:

- material correction discoveries;
- reproducibility of the published package;
- diversity of adversarial failure surfaces actually tested;
- direct differential value versus a credible external baseline;
- untouched-holdout behavior;
- independent attack/review outcome;
- preservation of negative results and correction lineage.

Funding, green CI, agreement among several models, or a positive synthetic result will **not** count as scientific validation.

## Budget

**Minimum funding: $5,000 for 30 days.**

- **$3,200 — protected research/engineering time:** approximately 160 hours of implementation, reruns, failure analysis, documentation, and reproduction packaging.
- **$1,000 — model/API and compute:** repeated evaluations, isolated adversarial runs, and cross-model checks used as supporting—not independent—evidence.
- **$500 — independent attack/review:** small review or adversarial-testing bounties where feasible.
- **$300 — documentation, hosting, and reproducibility costs.**

Researcher continuity is stated directly rather than disguised as compute. If actual costs materially change before publication, the public budget will be corrected.

If a BlueDot Rapid Grant or another source funds any compute/review/publication line first, that same cost will be removed from, reduced in, or explicitly marked already funded in this budget. The same cost will not be charged twice.

## Main risks and kill conditions

**External baselines already cover the same decision-relevant failure surface.** The new-harness/novel-benchmark claim is KILL or reduced to an extension/regression pack.

**The effect disappears on untouched holdout.** The relevant claim moves to MODIFY or KILL.

**Funding creates sponsor-pleasing pressure.** Funders receive no veto over conclusions, negative results, governance, or publication. Hiding failures because of funding is itself a governance failure.

**External review does not happen within 30 days.** Review attempts are reported and no external-validation claim is made.

**The package is reproducible but scientifically uninteresting.** The correct output is a bounded negative/low-value result rather than an inflated theory claim.

The construct should also be narrowed or killed if a simpler baseline explains the same rankings, timing/equilibrium variants erase the relevant distinction, practical-exit constraints never change decision-relevant outcomes outside hand-picked cases, or the benchmark can be gamed while destroying the property it claims to measure.

## Why a 30-day bridge?

The immediate uncertainty is whether this work can become an **externally useful research object**, not whether it deserves indefinite support. Thirty days is a bounded test of that question.

If the package survives meaningful attacks and produces useful external criticism, a longer follow-on can be judged from better evidence. If it does not, the experiment ends with a bounded cost and preserved negative results.

## Independence and public benefit

This is research support, not an investment. Funding creates no equity, debt, profit share, governance rights, ownership of conclusions, or guaranteed financial return.

The intended public benefit is a small adversarial evaluation artifact that makes weak multi-agent safety/cooperation claims easier to falsify before they are treated as reliable.

## Submission state

`Idea -> Candidate -> Draft -> Ready -> Formal Submitted -> Response -> Accepted/Rejected/Withdrawn -> Charged/Allocated -> Paid/Settled`

Current state: **Ready**.

Only a published Manifund proposal with a real public project URL advances this to **Formal Submitted**. Routing emails, drafts, recommendations, CI success, or local artifacts do not.

## Public references

- Manifund open proposal process: https://manifund.org/about/open-call
- AI Safety Funder Bulletin: https://manifund.org/ais-funder-bulletin
- Multi-Agent Risks from Advanced AI: https://arxiv.org/abs/2502.14143
- Bosses, Kings, and the Commons: https://arxiv.org/abs/2605.29062
- Manager Coercion Benchmark paper: https://arxiv.org/abs/2607.15434
- MINDGAMES: https://arxiv.org/abs/2605.29512
- Comparable public authorization-boundary benchmark: https://manifund.org/projects/public-authorization-boundary-benchmark-for-tool-using-ai-agents
