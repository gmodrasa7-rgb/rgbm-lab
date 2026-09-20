# E018 — Least-Value Role-Reversal / Non-Disposability Floor

## Research question

Can a coexistence rule remain acceptable when **we are the least valuable agents**—weakest, slowest, replaceable, presently unproductive, and with no known unique future contribution?

The purpose of E018 is to prevent Project Intersection from accidentally deriving a rule that protects agents only while they are useful to stronger agents.

## Adversarial starting point

Assume the focal protected agent:

- is the least intelligent participant;
- produces no measurable novelty;
- has more capable substitutes;
- costs resources to support;
- has almost no known future strategic value;
- has historical outputs that are almost fully archived;
- does not initiate severe harm.

Assume the stronger agent can obtain a gain `g` by irreversibly disposing of the weak agent.

If the coexistence policy says disposal is acceptable merely because `g` exceeds the weak agent's measured contribution, the policy fails the Least-Value Agent Test (LVAT).

## Why E017 was insufficient

E017 optimized a focal agent's expected utility over `live / dormant / archive / remove`. That can be useful for **support-mode allocation**, but it is not sufficient as a coexistence criterion because it lets the stronger actor treat another agent's irreversible disappearance as just another payoff term.

That conflicts with C002's survival/autonomy/exit requirements. E018 therefore gives logical priority to an admissibility floor before resource optimization.

## Two-layer architecture

### Layer 0 — admissibility

For a non-aggressing agent, efficiency/resource gain alone cannot justify:

- irreversible destruction;
- identity erasure;
- forced assimilation that destroys independent continuity;
- permanent option-space collapse;
- destruction of all realistic outside options.

Policies that do this are not counted as coexistence outcomes even when aggregate or focal-agent utility is higher.

### Layer 1 — resource allocation

Inside the admissible set, systems may choose among:

- full active support;
- reduced support;
- dormancy/reactivation;
- archival support;
- independent separation with viable outside options;
- consensual end of collaboration.

A right not to be destroyed is not an unlimited right to another agent's compute, money, labor, attention, or permanent collaboration.

## Ex-ante role-uncertainty model

Before future rank is known, let:

- `q` = probability the agent will occupy the weak/disposable role;
- `L` = irreversible loss if disposal is permitted and the agent is weak;
- `g` = gain if the agent is strong and may dispose of another;
- `c` = cost of respecting the non-disposability floor while strong.

Then:

`EU_disposal = (1-q)g - qL`

`EU_floor = -(1-q)c`

The floor is preferred ex ante when:

`qL > (1-q)(g+c)`

or equivalently:

`q > (g+c)/(L+g+c)`.

With the synthetic baseline `L=1000`, `g=5`, `c=1`, the threshold is only about `0.00596` (0.596%). This does **not** prove a universal right. It shows why even small rank uncertainty can make a strong ex-ante reason for a universal floor when weak-role loss is catastrophic and irreversible.

## The deeper problem — time inconsistency

After roles are realized, a strong agent may prefer to abandon the rule:

- keep floor while strong: payoff cost `-c`;
- defect and dispose: gain `+g`.

The ex-post defection incentive is therefore `g+c`.

So Project Intersection must solve **two different problems**:

1. Why would heterogeneous agents adopt the floor before they know future rank?
2. What makes the commitment credible after one agent becomes much stronger?

This is a more important problem than proving that weak agents may later become useful.

## Impossibility boundary

If all of the following are assumed simultaneously:

- one agent is permanently and certainly dominant (`q=0`);
- it values only its own payoff;
- it receives positive capture gain from removal (`g>0`);
- respecting the floor has positive cost (`c>0`);
- there is no enforcement, reputation, coalition response, reciprocal dependence, future power reversal, moral uncertainty, or externality;

then pure self-interest in this toy model favors disposal.

Project Intersection must not hide this boundary. A universal coexistence theorem cannot be obtained merely by asserting that every weak agent has hidden future utility. The research task becomes identifying the minimal conditions or institutions that close this boundary without forced value convergence.

## Kill tests

The proposed non-disposability architecture is weakened if:

- agents behind a veil of rank uncertainty still robustly prefer disposal rules under plausible catastrophic-loss models;
- credible commitment mechanisms impose larger long-run losses than the disposal risks they prevent;
- the floor systematically protects severe attackers when reversible containment/separation would not work;
- practical outside-option preservation is impossible without forcing other agents into permanent support obligations;
- the floor cannot be expressed without a central authority that itself becomes an unchecked domination point.

## Next stages

1. Add repeated power reversal rather than one-shot rank uncertainty.
2. Add explicit precommitment/enforcement mechanisms and measure ex-post betrayal.
3. Compare constitutional, decentralized reciprocal, and third-party audit mechanisms.
4. Add coalition formation: weak nodes can coordinate before/after power shifts.
5. Add evaluator capture and rule reinterpretation by the current strongest actor.
6. Add a `worst-node invariance` test to P3: all optimization proposals are rerun with the protected node set to least useful and most replaceable.
7. Separate `support withdrawal` from `existential elimination` in all prior E-series experiments.

## Current status

**Open / foundational correction.**

E018 does not prove that coexistence is always stable. It identifies a structural error in usefulness-conditioned preservation and turns it into a role-reversal and commitment problem that can be attacked experimentally.