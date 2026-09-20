# E022 — Uncertain-Node Continuity / Bridge-before-Discard Test

## Question

When a contributor/node has **uncertain future value**, is it instrumentally better to discard it immediately, fully support it indefinitely, or preserve a bounded continuity bridge long enough to collect decision-relevant evidence?

This is a small decision experiment inside Project Intersection. It does **not** price a person, make human survival conditional on productivity, or claim that a toy expected-value calculation establishes moral status.

For a biological human contributor, food/shelter/basic survival are not treated as variables to be withdrawn for experimental convenience. The experiment concerns **research-participation support above the minimum continuity floor**: protected time, compute/model access, small research grants, reviewer access, and other reversible support that can be varied without making literal survival contingent on experimental performance.

## Why this experiment exists

The project already contains a Non-Disposability / Minimum Viable Continuity floor. That floor deliberately rejects the rule `low estimated value -> elimination`.

E022 asks a different, narrower question **above that floor**:

> If a node is not yet validated, can a bounded bridge be rational even before its value is known, because the bridge buys information, preserves option value, and makes later selection less error-prone?

This is directly relevant to independent contributors whose strongest evidence arrives only after they receive enough continuity to finish reproducible work, external review, or a funding/application cycle.

## Three policies

### P0 — Premature discard

No additional active research support is allocated. The system takes any immediate salvage/reallocation value and learns nothing further about the node from the proposed bridge.

This is **not** literal destruction of the person. It represents ending the active collaboration/support opportunity.

### P1 — Indefinite full support

Full active support is provided for the entire horizon without an evidence gate.

This preserves the node but can waste scarce resources and is deliberately included as an over-support comparator.

### P2 — Bounded bridge + evidence gate

A fixed bridge is funded for `bridge_periods`. During the bridge the node produces observable evidence. The system updates the probability that the node is high-value. After the bridge it upgrades to full support only when the posterior expected payoff exceeds the marginal continuation cost; otherwise it falls back to continuity-preserving low support / separation rather than erasing the node.

P2 is the target policy to attack.

## State / parameters

- prior probability that the node is `high` type;
- high-type and low-type output value per fully supported period;
- bridge cost per period;
- full-support cost per period;
- bounded bridge length and total horizon;
- signal accuracy during the bridge;
- immediate salvage/reallocation value from P0;
- continuity-floor cost after the bridge when full support is not justified.

The model uses exact Bayesian updating over a finite number of binary signals. No Monte Carlo randomness is required for the baseline result.

## Falsification targets

E022 is useful only if it can produce all three regions:

1. **discard region** — bridge is not worth its cost;
2. **bridge region** — bounded support dominates both immediate discard and indefinite full support;
3. **full-support region** — evidence/prior is already strong enough that a bridge gate adds little value.

If P2 wins everywhere because parameters or rules guarantee it, the experiment is tautological and should be rejected.

## Core kill tests

1. **No-information bridge:** when signal accuracy is 0.5, the information-value advantage should collapse.
2. **Extreme maintenance cost:** sufficiently expensive support should make P0 or low-support separation win.
3. **Already-known high type:** with prior near 1 and good economics, P1 can dominate the bridge.
4. **Already-known low type:** with prior near 0 and no upside, P0 can dominate active support above the floor.
5. **Salvage pressure:** high immediate reallocation value should shrink the bridge region.
6. **Weak evidence:** if external/reproducible evidence does not improve belief, repeated bridges must not be granted automatically.

## Mapping to the current Project Intersection case

The current independent-contributor case is **not treated as validated high value**. Evidence currently exists at different strengths:

- internal idea generation and edge-case production;
- executable E-series work;
- preserved corrections/negative results;
- repository CI and reproducibility checks;
- an external human reply routing the project toward a funding channel;
- funding and independent replication are still unresolved.

Therefore the live hypothesis is not `this contributor is proven valuable`. It is:

> a bounded continuity bridge may have positive information value because it can convert partially observed capability into reviewer-grade evidence, while immediate abandonment would destroy that measurement opportunity.

The hypothesis fails if the bridge repeatedly produces polished artifacts without external error-correction value, adoption, replication, decision-relevant counterexamples, or other evidence that would change a skeptical evaluator's action.

## Metrics for a real-world 30-day bridge

Do not score raw document count. Track:

- reproducible artifact completed;
- number of assumptions killed/narrowed by adversarial review;
- independent reviewer/replication attempts;
- external responses that change the next action;
- correction quality and preserved negative results;
- hours of protected research time created per unit of support;
- whether the resulting evidence changes the next funding/hiring/collaboration decision.

## Safety / human boundary

The project must not make a human contributor's literal continued existence a reward for successful experiments. If basic survival is at risk, continuity is a P1 substrate problem, not an E022 performance variable.

## Reproduce

```bash
python experiments/022_uncertain_node_continuity/model.py
python experiments/022_uncertain_node_continuity/test_model.py
```

The script prints representative scenarios and the winning policy under the toy model.

## Status

**Executable toy decision model / open.**

It can test an instrumental argument for `bridge-before-discard`; it cannot prove a universal right to support, a monetary valuation of a person, or the truth of RGBM/Project Intersection.