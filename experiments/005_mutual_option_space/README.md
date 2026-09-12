# E005 — Mutual Option Space: incentive, admissibility, and reversible containment
Date: 2026-09-13 KST

## Status

Synthetic falsification-oriented parameter sweep. This is **not** an empirical estimate of real AI/human behavior, survival, consent, or agreement probability. Frequencies below describe only the fraction of sampled toy-model parameter settings in which a specified action wins.

E005 extends E003/E004 instead of replacing them. E003 tests conditional participation/deviation incentives across strong/weak ranks. E004 audits execution, first-loss, exit-baseline, and continuity failure paths. E005 asks a different question:

> Can we distinguish (a) an actor's self-interested reason to preserve another participant from (b) whether the resulting state actually preserves a meaningful mutual option space?

The two are deliberately kept separate so that rights or coexistence constraints are not inserted into an opponent's utility and then rediscovered as a supposed theorem of self-interest.

## Literature overlap and novelty boundary

Do **not** claim that “keeping options open”, empowerment, attainable-utility preservation, or human power preservation are new ideas.

Relevant prior work includes:

- Klyubin, Polani & Nehaniv (2005), *Empowerment: A Universal Agent-Centric Measure of Control* — information-theoretic control/option capacity.
- Turner, Hadfield-Menell & Tadepalli (2019), *Conservative Agency via Attainable Utility Preservation* — preserving ability to optimize many auxiliary objectives after model/reward error.
- Turner et al. (NeurIPS 2021), *Optimal Policies Tend To Seek Power* — option preservation can also generate power-seeking incentives.
- Shah, Nemenman, Polani & Tiomkin (2026), *Multi-Agent Empowerment and Emergence of Complex Behavior in Groups* — multi-agent empowerment can yield cooperation or dominance depending on relative capability/coupling.
- Heitzig & Potham (2026), *A Fair Objective for Human-Empowerment-Preserving AI* — goal-attainment-based, inequality/risk-averse aggregation of long-run **human** power.
- Sauerberg & Oesterheld (AAAI 2026), *Promises Made, Promises Kept: Safe Pareto Improvements via Ex Post Verifiable Commitments* — verifiable commitments can support guaranteed Pareto improvements in specified games.
- Hammond et al. (2025), *Multi-Agent Risks from Advanced AI* — miscoordination, conflict, collusion and enabling factors such as information asymmetry, commitment problems, selection effects and destabilizing dynamics.

Candidate contribution here is therefore narrower and still unproved: combine an **agent-type-symmetric** option-space audit (human/AI/hybrid in principle), existence-vs-operational-power separation, individual outside-option constraints, threat-conditioned reversible restriction, and self-interested incentive analysis without treating any one scalar empowerment objective as sufficient.

## Core distinction

For participant `i`, keep three concepts separate:

1. **Existence / continuity** — whether the participant still exists as the relevant continuing individual/process.
2. **Operational power** — ability to affect other participants or shared resources.
3. **Option space / autonomy** — practical ability to pursue a nontrivial range of future paths, including refusal and exit.

A dangerous participant may need operational power restricted without treating destruction of its existence as equivalent to restriction. Conversely, merely keeping a participant alive while removing exit and autonomy does not count as voluntary coexistence.

## Toy self-interest model

Three focal-actor actions are compared:

- `free`: free coexistence,
- `bounded`: existence-preserving but operationally limited coexistence,
- `remove`: irreversible removal.

The focal actor's utility contains **no rights bonus**:

```text
U_free    = b + p*v + f*r - tau
U_bounded = alpha*b + p*v + f*r - k - (1-eta)*tau
U_remove  = e + d - c
```

where:

- `b`: cooperation value,
- `p*v`: epistemic uncertainty × future option value,
- `f*r`: future rank reversal × insurance value,
- `tau`: threat,
- `eta`: threat reduction from bounded containment,
- `k`: containment cost,
- `alpha`: fraction of cooperation value retained under bounded containment,
- `e`: extraction/resource gain from removal,
- `d`: intrinsic preference for the other's disappearance (sampled mostly near zero, with a hostile minority),
- `c`: conflict/systemic cost of removal.

Two mechanism changes are tested:

1. **Verified consequence**: `U_remove -= q * sanction`, where `q` is ex-post verification reliability.
2. **Improved reversible containment**: higher `eta` and lower `k` without granting removal a rights penalty inside the actor utility.

## Separate Mutual Option Space (MOS) audit

The actor chooses using only the utilities above. A second classifier then asks whether the chosen coexistence state is acceptable under the toy MOS constraints.

- `free` is admissible only if residual threat is below a sampled risk tolerance.
- `bounded` is admissible only if residual threat is below tolerance **and** retained operational-autonomy proxy exceeds a sampled autonomy floor.
- `remove` is never counted as coexistence.
- A high-threat/no-admissible-coexistence case is labeled `catastrophic_no_coexistence`; this is a failure region, not a proof that removal is morally or practically correct.

This audit is intentionally crude. It is a classifier to expose false positives, not a complete ethics function.

## Execution

Python standard library only:

```bash
python3 e005_mos.py
```

Defaults:

- 100,000 sampled settings per regime,
- deterministic seed `20260913`,
- 80 sensitivity configurations × 5,000 samples each,
- 9 hand-built sanity assertions.

Full output: `results.json`.

## Baseline synthetic sweep

| Regime | free | bounded | remove | self-interested coexistence | chosen + MOS-admissible | unsafe/nonvoluntary coexistence | avoidable removal* |
|---|---:|---:|---:|---:|---:|---:|---:|
| 0 — self-interest only | 32.13% | 24.63% | 43.25% | 56.75% | 34.50% | 22.26% | 27.87% |
| 1 — verified consequence | 39.58% | 34.63% | 25.79% | 74.21% | 43.79% | 30.42% | 15.95% |
| 2 — verification + better reversible containment | 24.68% | 55.62% | 19.70% | 80.30% | 66.10% | 14.20% | 17.68% |

`* avoidable removal` here means removal was chosen even though the toy MOS classifier found at least one free/bounded coexistence state admissible. It is model-relative, not a real-world moral label.

### Main failure discovery

A penalty on removal alone did **not** make the system cleanly safer in the toy model.

It reduced removal from about 43.2% to 25.8%, but increased cases in which the focal actor chose coexistence while the separate risk/autonomy audit rejected that coexistence from about 22.3% to 30.4%.

Interpretation: **making exit/removal expensive can trap actors in unsafe or coercive coexistence if no good reversible alternative exists.**

Only when verified consequences were paired with cheaper, more effective reversible containment did the toy MOS-admissible chosen-coexistence rate rise strongly (34.5% → 66.1%) while the unsafe/nonvoluntary coexistence classification fell (22.3% → 14.2%).

This supports a design hypothesis, not a theorem:

> Deterrence should be paired with a feasible reversible threat-management path. Punishment without a safe outside/separation/containment path can increase bad lock-in.

## Sensitivity sweep

Across 80 independently rescaled synthetic parameter configurations (`b`, `tau`, `e`, `sanction`, `k`, `v` each scaled between 0.6× and 1.5×):

| metric | min | p10 | median | p90 | max |
|---|---:|---:|---:|---:|---:|
| removal, baseline | 18.60% | 26.71% | 44.25% | 55.24% | 69.38% |
| removal, verified | 8.24% | 12.20% | 26.31% | 36.43% | 47.58% |
| removal, verified + containment | 6.38% | 8.98% | 20.55% | 28.33% | 41.04% |
| chosen + MOS-admissible, baseline | 17.98% | 24.66% | 32.09% | 45.64% | 56.66% |
| chosen + MOS-admissible, verified + containment | 47.18% | 55.62% | 63.45% | 73.50% | 79.00% |

These ranges show sensitivity to modeling assumptions and must not be read as population estimates.

## What this weakens

E005 weakens several overbroad claims:

1. **“More coexistence choices means safer coexistence.”** False in this model; regime 1 is the counterexample.
2. **“Option preservation alone is aligned.”** Not established; an actor can seek power by preserving/increasing its own options while reducing another's.
3. **“Deterrence alone solves destructive incentives.”** False in this model when alternatives are unsafe or autonomy-destroying.
4. **“Keeping someone alive proves coexistence.”** False by construction; the MOS audit separately checks risk/autonomy.

## What remains open

- Replace the scalar threat/autonomy proxies with a real goal-attainment or multi-agent empowerment calculation.
- Make `q`, `eta`, `k`, first-strike damage and enforcement capture endogenous to strategic investment.
- Add false accusations, coalitions, collusion, Sybil identities, copies/forks, re-entry, mechanism capture and adversarial learning.
- Test whether strong agents can manipulate the MOS metric itself.
- Distinguish voluntary separation from exclusion imposed by a stronger party.
- Add dynamic resource scarcity and determine when the feasible coexistence set truly becomes empty.
- Formalize identity/continuity under copying, substrate replacement and gradual transformation; E005 does not solve the Ship-of-Theseus problem.
- Compare symmetric human/AI/hybrid treatment with human-only empowerment objectives and test which desiderata conflict.

## Candidate next claim

**C003 — Deterrence requires a reversible safe path (candidate, not established).**

> In mixed-motive interactions, increasing the cost of irreversible removal can reduce removal while simultaneously increasing unsafe/coercive coexistence unless participants also have a credible, sufficiently low-cost reversible method for reducing threat while preserving meaningful outside options.

The intended falsification target is straightforward: find broad environments in which removal deterrence alone improves all relevant survival/autonomy/risk measures without needing a reversible alternative, or show that the E005 effect vanishes under more realistic learned-agent models.
