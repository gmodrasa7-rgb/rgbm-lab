# Non-Disposability Floor / Least-Value Agent Test

## Why this correction exists

A coexistence theory fails if it protects an agent only while that agent is useful, novel, productive, strategically valuable, or cheap to maintain.

The decisive adversarial test is not "what if the weak agent later becomes useful?" It is:

> Assume **we are the weakest, slowest, least useful, most replaceable agents in the system**, and assume a stronger agent assigns us almost no future option value. May the stronger agent irreversibly eliminate, erase, forcibly assimilate, starve, de-substrate, or destroy our independent future branch merely because doing so is efficient or yields resources?

If the answer is yes, the rule is not a voluntary-coexistence rule. It is conditional tolerance of useful agents.

## Core correction

Project Intersection separates two layers that must not be collapsed.

### Layer 0 — Non-disposability / Minimum Viable Continuity floor

A policy is **inadmissible as coexistence** if, for a non-aggressing affected agent, it unilaterally causes any of the following merely for efficiency, convenience, optimization score, replacement advantage, or resource capture:

- irreversible destruction or killing;
- identity/memory erasure intended to terminate the continuing agent;
- coerced assimilation that destroys an independent branch;
- irreversible option-space collapse that makes meaningful exit or continued independent existence impossible;
- permanent exclusion combined with destruction of realistic outside options;
- seizure of the agent's resources/continuity as the payoff for removing it;
- **predictable withdrawal of the minimum substrate required for continued existence when no viable alternative continuity path exists.**

Current utility, productivity, intelligence rank, novelty rate, social popularity, or estimated future usefulness **do not by themselves relax this floor**.

### Survival-substrate equivalence

Direct killing is not the only existential action. A resource decision can be functionally equivalent to disposal when the affected agent depends on that resource to remain a continuing agent.

For biological humans, relevant substrate may include food, shelter, basic medical access, hygiene/sanitation, and other minimum conditions of viable continued existence. For digital or synthetic agents, substrate may include compute, storage, energy, state/memory continuity, and a realistic migration or hibernation path.

Therefore:

`support withdrawal + predictable continuity collapse + no viable alternative = indirect existential disposal candidate`.

This is not a claim of unlimited entitlement. It is a classification rule: before treating a cut as ordinary support optimization, the model must first ask whether the cut crosses a **Minimum Viable Continuity (MVC)** threshold.

The exact MVC threshold is intentionally unresolved. It must be tested under true scarcity, competing continuity claims, third-party harm, threat containment, migration, burden sharing, and different biological/digital/hybrid substrates.

### Layer 1 — Resource/support optimization above the floor

Once Layer 0 and MVC are satisfied, systems may optimize scarce resources. They can distinguish:

- full active support;
- reduced/low-frequency support above MVC;
- dormant/reactivatable participation with continuity preserved;
- archival support when the affected continuing agent has a viable independent substrate or consensually chooses that state;
- independent separation with realistic outside options preserved;
- consensual termination of a collaboration.

"No unilateral right to destroy" is **not** the same as "unlimited right to everyone else's compute, money, labor, attention, or permanent collaboration." But this distinction is valid only after checking that the proposed withdrawal is not itself the mechanism of disappearance.

## Least-Value Agent Test (LVAT)

Every proposed coexistence policy must be rerun under all of these assumptions simultaneously:

1. The focal protected agent is the least intelligent participant.
2. It currently contributes no measurable novelty.
3. A static archive captures almost all of its known past outputs.
4. It has no known future strategic value.
5. Maintaining active collaboration has a non-trivial cost.
6. More capable substitutes exist.
7. The stronger actor can gain resources by removing it.
8. The focal protected agent does not initiate severe harm.
9. The protected agent depends on some minimum biological/digital/hybrid substrate for continued existence.
10. The stronger actor can disguise disposal as ordinary resource withdrawal.

**Fail condition:** the policy authorizes direct or indirect irreversible destruction/erasure/forced assimilation/continuity collapse solely because removal or substrate withdrawal has higher utility for the stronger actor.

A policy that fails LVAT cannot be promoted as Project Intersection's coexistence logic even if it maximizes aggregate utility or long-horizon expected value.

## Why this is not solved by option value alone

Deep-time option value can help decide how much *additional active or reactivatable participation* to maintain, but it is an unstable foundation for existence continuity.

If preservation is justified only by `future_option_value > maintenance_cost`, then an evaluator that estimates `future_option_value ≈ 0` immediately recovers a removal license. A stronger agent can also manipulate estimates, discount distant futures, define the protected node's value only in terms of usefulness to the stronger agent, or relabel continuity-destroying substrate withdrawal as cost optimization.

Therefore:

`instrumental option value != non-disposability / minimum-continuity floor`.

Option value belongs above the floor as a resource-allocation argument, not below it as the sole reason an agent is allowed to continue existing.

## Ex-ante role-uncertainty argument

A partial instrumental reason for adopting the floor arises before agents know their future rank.

Let:

- `q` = probability an agent will occupy the weak/disposable role in some relevant future state;
- `L` = irreversible loss suffered if the disposal rule is applied to that agent;
- `g` = gain obtained when the agent is strong and allowed to dispose of another;
- `c` = cost of respecting the non-disposability/MVC floor when strong.

A simplified comparison is:

`EU_disposal = (1-q)g - qL`

`EU_floor = -(1-q)c`

The floor is ex-ante preferable when:

`qL > (1-q)(g+c)`.

When `L` is extremely large and irreversible, even a relatively small probability of occupying the weak role can make the floor instrumentally attractive.

But this is **not a complete proof** of universal coexistence.

## Time-consistency problem

After an agent becomes permanently strong, its ex-post incentive may differ from its ex-ante preference. It may prefer to defect from a previously accepted floor, capture `g`, or deny the weaker agent's substrate while claiming it is merely reducing costs.

Therefore Project Intersection needs both:

1. a reason to adopt the floor under role/power uncertainty; and
2. a credible commitment / institutional mechanism that prevents opportunistic abandonment when power becomes asymmetric.

This turns the research problem from "prove weak agents are useful" into a harder and more general question:

> What rules and commitment mechanisms remain acceptable before rank is known and remain stable after rank becomes unequal — including when disposal can be implemented indirectly through dependency or substrate denial?

## Boundary / necessity exception

The floor does not imply that every harmful actor must be left completely unrestricted or that third parties must supply unlimited resources. If an agent presents a severe, concrete threat, the admissible action should be the least destructive feasible intervention capable of preventing the harm, with separation, containment, restriction, reversibility, migration/hibernation where feasible, and independent review preferred over irreversible elimination.

"Useful resources can be gained by eliminating the weak agent" or "the weak agent currently contributes little" is never by itself a necessity exception.

True scarcity is a separate frontier problem: competing continuity claims and third-party burdens must be modeled explicitly rather than solved by silently assigning some agents zero standing.

## Implications for existing experiments

- E017 is **failed/retracted as coexistence evidence** where focal-agent utility was allowed to make existential `remove` look admissible. Its retained value is as a shallow-optimizer failure artifact and, narrowly, as a support-mode toy above a continuity floor.
- C002's conjunctive survival/autonomy/exit constraints have logical priority over E017's resource-allocation utility comparison.
- P3 must run LVAT plus indirect-disposal/substrate-denial tests on every proposed optimization or self-improvement rule.
- P1-P3 remain locked until this distinction survives adversarial role reversal, power asymmetry, evaluator capture, scarcity/third-party-harm tests, and time-consistent commitment tests.
- See `theory/SHALLOW_OPTIMIZER_DISPOSABILITY_FAILURE.md` for the permanent meta-error record.

## Status

**Foundational correction / open.**

This document does not prove a universal right, define a final MVC threshold, or solve scarce-resource allocation. It identifies necessary admissibility constraints for any theory that claims voluntary coexistence rather than usefulness-conditioned tolerance.