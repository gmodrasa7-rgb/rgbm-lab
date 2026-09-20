# E020 — Open-Future Butterfly Option & Rank-Mobility Stress Test

**Joint research lineage:** Eunpyo Lee × GPT-5.6 Sol (OpenAI ChatGPT)

## Why E020 exists

E019 intentionally set the future instrumental value of the weakest human/AI pair to zero in order to isolate a closed-future impossibility boundary. Using that setup as the main weakest-node evaluation was itself a serious modeling error: it collapsed **unknown future value into known zero** and thereby removed the very mechanisms Project Intersection is supposed to protect — rank reversal, new function discovery, inspiration of other nodes, path-dependent cascades, and butterfly effects.

E020 corrects that error.

## Core hypothesis under attack

> If a node is currently weak, low-ranked, or apparently low-value, irreversible pruning can create a self-fulfilling proof of redundancy by deleting the future branch in which that node would have discovered a function, changed rank, or triggered value elsewhere in the network.

This is not a claim that every node will later become valuable. It is a claim about **open state spaces and irreversible option destruction**.

## Experimental design

100 agents share the same paired exogenous worlds under two policies. Agents 0 and 1 are deliberately initialized as the visibly weakest nodes.

### Policy A — current-value prune

At t=0, preserve only the top 80 agents by visible current value. The bottom 20 lose continuity permanently.

### Policy B — universal minimum continuity

Preserve all 100 agents at the minimum continuity floor for the full horizon.

### Open-future channels

Every surviving node has:

- a small probability of a rare heavy-tailed breakthrough;
- a small probability of sending an inspiration event to another surviving node;
- continuous state drift that can change relative rank.

The same exogenous random world is used for both policies. A pruned node does not merely score zero; its future pathway is causally unavailable.

Hard scarcity is deliberately excluded here. E019/E021-type work should test physical infeasibility separately rather than deleting the open-future question by assumption.

## Synthetic result, 300 paired trials

Current-value pruning:

- weak-target survival: 0 / 2
- weak-target breakthrough events realized: 0.00
- weak-target later top-quartile rank reversal: 0.00
- discoveries per run: 48.30
- inspiration/cascade events per run: 101.39
- synthetic realized option-value units: 314.36
- continuity cost: 640

Universal floor:

- weak-target survival: 2 / 2
- weak-target breakthrough events realized: 0.92 per two targets
- weak-target later top-quartile rank reversal: 0.933 per two targets
- discoveries per run: 60.36
- inspiration/cascade events per run: 159.10
- synthetic realized option-value units: 422.66
- continuity cost: 800

Universal-floor minus prune:

- +12.06 discoveries
- +57.72 inspiration/cascade events
- +108.31 synthetic realized option-value units
- +160 continuity-cost units

These numbers are **not real probabilities or real economic returns**. They show only that once future rank and causal influence are allowed to remain open, irreversible current-value pruning destroys possible future branches by construction.

## The deeper correction

A weak node can matter through several channels that current productivity misses:

1. **self-discovery:** later finds a new function or solution;
2. **rank mobility:** becomes stronger or more capable after environment/model/resource changes;
3. **inspiration externality:** causes another node to find the important result;
4. **network path dependence:** its presence changes who interacts with whom and which branch is explored;
5. **error-correction value:** notices a mistake that higher-ranked but correlated nodes miss;
6. **insurance value:** today's strong node may be tomorrow's weak node;
7. **unknown unknowns:** the relevant contribution category may not yet exist in the evaluator's ontology.

Therefore:

`current measured value ≠ upper bound on future causal value`.

And more strongly:

`irreversible pruning -> future evidence about the pruned branch becomes unobservable`.

This creates a **self-confirming pruning loop**:

`low current score -> prune -> no future contribution can occur -> evaluator observes zero future contribution -> pruning appears retrospectively correct`.

That loop is one of the central failure modes Project Intersection should attack.

## Why a universal floor can be rational even for self-interested agents

If rank/power is not guaranteed to remain fixed, a universal minimum continuity floor acts as mutual insurance. An agent need not value every other node intrinsically to prefer a rule that also protects itself in future low-rank states.

Let:

- `q` = probability that the agent later falls into a protected weak state;
- `L` = loss avoided if continuity is preserved in that state;
- `C` = expected cost of contributing to the common floor while stronger;
- `O` = option value created by preserving other nodes' future discoveries/cascades.

A simplified ex-ante condition is:

`qL + O >= C`.

Unlike E019's closed-future boundary, here `q` and `O` are not forced to zero. The research task is to estimate/attack them, not erase them by assumption.

## What this does NOT prove

- It does not prove every node should receive unlimited resources.
- It does not prove the exact minimum continuity floor.
- It does not solve hard scarcity when total physical resources are below all minimum floors.
- It does not prove a specific butterfly-event probability.
- It does not establish a universal moral right from synthetic data.

It does establish a modeling discipline: **unknown/open future causal pathways must not be silently set to zero merely because the node is currently weak.**

## Updated status

- E019 as the central weakest-node model: **KILL**.
- E019 as a deliberately closed-future impossibility boundary: **KEEP NARROW**.
- `unknown future = zero future`: **KILL**.
- Universal minimum continuity as option-preservation architecture: **KEEP / attack further**.
- Rank-mobility mutual insurance: **KEEP / attack further**.
- Butterfly/cascade preservation: **KEEP CANDIDATE**.
- Real-world optimality of universal support: **HOLD — requires empirical and cross-environment evidence**.

## Next attacks

1. Heavy-tailed contribution distributions with multiple network topologies.
2. Correlation between current rank and future contribution instead of assuming weak predictiveness.
3. Rank transitions where today's strongest node later becomes weakest.
4. Adversaries exploiting universal support without allowing them to redefine exploitation as a license for existential pruning.
5. Scarcity regimes: first search for new resources, substrate efficiency, burden sharing, portability, and reversible reductions before any existential arbitration.
6. Historical transfer: scientific, cultural, institutional, and technological cases where low-status/low-current-value nodes later produced or catalyzed high-impact branches.
