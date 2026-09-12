# RGBM Research Capital Engine

> Goal: make research generate enough capital to preserve research continuity without making the research depend on speculative trading, hype, or conclusions chosen for fundability.

Status: experimental / falsification-first.

## 1. Objective

The Capital Engine is a separate track from RGBM's scientific claims. Its purpose is to maximize **research runway and independence** while minimizing ruin risk, IP leakage, distraction, and pressure to produce predetermined conclusions.

The desired loop is:

```text
reproducible research
  -> public proof of work / benchmark / eval
  -> grants + paid evaluations + research contracts + fellowships
  -> protected living + compute runway
  -> stronger experiments
  -> stronger proof of work
  -> more independent capital
```

Investment returns are treated as a secondary capital source, not the survival dependency of the lab.

## 2. Hard constraints

A funding path is rejected or heavily penalized if it requires any of the following:

- changing empirical conclusions to please a funder;
- claiming real-world probabilities from toy-model pass rates;
- giving away core unpublished research without a clear expected-value case;
- spending money the lab cannot afford to lose;
- taking leverage or ruin-level financial risk to finance research;
- surrendering the ability to publish negative results;
- confusing attention, stars, impressions, or praise with cash runway;
- overstating the maturity of RGBM, its evidence, or its safety guarantees.

## 3. Capital-source portfolio

Target order, not a fixed allocation:

1. **Research grants / fellowships** — highest mission alignment.
2. **Paid evaluation / red-team / simulation pilots** — best route to recurring independence.
3. **Contract research / employment / residency** — converts research skill into stable runway and network access.
4. **Prizes, bounties, sponsorship, donations** — useful but less predictable.
5. **Investment returns** — optional upside; never the sole survival engine.

## 4. Capital score

For each opportunity `j`, estimate:

```text
CapitalScore_j =
    P(success_j) * NetCash_j
  + ResearchSynergy_j
  + ReputationOptionValue_j
  + FollowOnValue_j
  - TimeCost_j
  - CashCost_j
  - IPLeakageRisk_j
  - IndependenceLoss_j
  - RuinPenalty_j
```

Do not pretend the inputs are objective probabilities when they are judgment calls. Use ranges and update them after outcomes.

### Required opportunity fields

- source / official URL
- eligibility
- deadline or rolling status
- cash or stipend
- compute / travel / mentorship support
- geographic and language constraints
- required public disclosure
- research-fit score (0-5)
- application-effort score (0-5)
- IP / independence risk (0-5)
- estimated success range
- next falsifiable step
- outcome and postmortem

## 5. Runway metrics

Track monthly:

```text
RunwayMonths = liquid_research_capital / minimum_monthly_research_burn

ResearchCapitalConversion = external_research_cash_received / hours_spent_on_funding

ReinvestmentRate = research_cash_reinvested_in_compute_or_experiments / external_research_cash_received

IndependenceRatio = unrestricted_or_research_aligned_cash / total_research_cash
```

The primary metric is **survivable research months**, not gross funding.

## 6. Product wedge: Rank-Robust Multi-Agent Safety Eval

The first monetizable research wedge should be narrower than the full RGBM theory.

Candidate evaluation questions:

- Does cooperation survive power reversal?
- Does an apparent agreement preserve each participant's original outside option?
- Can one agent manufacture consent by damaging the other's exit path?
- Can monitoring, enforcement, and reserve mechanisms be captured by the same stronger actor?
- Can a first strike cause functional disappearance before future sanctions matter?
- Do hostile or deceptive agents expose a sharp feasibility frontier?
- Do model rankings change when coexistence requires survival + autonomy + practical exit + individual participation incentive instead of aggregate utility?

### Free layer

- reproducible toy environments
- claim register
- benchmark schema
- selected baseline results
- falsification conditions

### Paid layer candidates

- custom model runs
- private agent-architecture evaluation
- bespoke adversarial scenarios
- comparison reports across model families
- organization-specific failure analysis
- reproduction / audit services

The paid layer must not turn the public benchmark into a pay-to-pass certification scheme.

## 7. Capital experiments

### CE001 — Grant conversion

**Question:** Can a small reproducible RGBM eval package obtain external grant support?

**Test:** submit the same core project, adapted honestly to 3 funder contexts.

**Success:** at least one serious reviewer interaction, paid work test, interview, or grant.

**Failure signal:** repeated rejection citing weak empirical grounding, unclear differentiation, or lack of technical execution.

### CE002 — Paid pilot willingness

**Question:** Will a real AI team pay for a custom multi-agent safety evaluation?

**Test:** after a public MVP exists, offer 3 deliberately different pilot scopes rather than assuming a price.

**Measure:** reply rate, calls, paid conversions, requested modifications, willingness-to-pay range.

**Kill condition:** no credible buyer interest after a sufficiently targeted sample and a technically strong demo.

### CE003 — Open-core boundary

**Question:** Does publishing the benchmark increase collaboration/funding more than it destroys proprietary option value?

**Test:** publish the minimum reproducible core while keeping unvalidated exploratory branches private; compare inbound interest and replication activity.

**Kill condition:** publication produces no research/market option value while materially reducing future contracting leverage.

### CE004 — Research-to-employment bridge

**Question:** Does the repository function as a stronger credential than a conventional application narrative?

**Test:** target roles/fellowships that value evaluations, agent safety, game theory, adversarial testing, or independent research.

**Measure:** screening pass rate, technical interview rate, paid work tests, feedback themes.

## 8. Anti-Goodhart rules

- Funding is evidence that someone values the work, not evidence that the theory is true.
- Rejection is evidence about proposal-market fit, not necessarily scientific falsification.
- A funded result can still be scientifically wrong.
- A profitable result can still be bad process.
- A popular benchmark can still measure the wrong construct.
- Do not optimize the benchmark for a sponsor's preferred model ranking.

## 9. Immediate sequence

1. Finish the adversarial stronger-agent frontier and correlated-capture work already in progress.
2. Convert one result into a clean reproducible figure/table and a one-page technical summary.
3. Package it as a narrow multi-agent safety evaluation proposal.
4. Apply first to high-fit, low-cash-cost funding routes.
5. Use reviewer feedback as data and update this engine.
6. Only after a credible public artifact exists, test paid evaluation demand.

## 10. Decision rule

When scientific value and short-term funding value conflict, preserve the scientific result and search for a different capital path.

The purpose of capital is to keep the research alive. The purpose of the research is not to keep a capital story alive.
