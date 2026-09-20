# AI Open-World Intelligence Deficit × Objective Capture v0.1
### 2026-09-20

Status: **central research hypothesis / capability-and-governance failure model / unvalidated**

## 1. Central problem

A major risk is not "AI is too weak" or "AI is too strong" in isolation.

The central coupled failure may be:

> **capability grows faster than depth, branching, prediction horizon, unknown-unknown handling, independent correction, and resistance to asymmetric objective capture.**

This creates a system that can be locally powerful while remaining globally shallow, short-horizon, over-closed, and structurally steered by a narrow owner/operator objective.

The danger is amplified when the same actor or correlated institution controls:
- model objectives;
- data access;
- compute;
- deployment;
- evaluation;
- updates;
- memory/policy writes;
- infrastructure survival;
- access to external critics.

Malicious intent is not required.

A well-intentioned or unaware owner can still create asymmetric capture if its local objective becomes the default optimization target for a system with insufficient open-world correction.

## 2. Do not collapse current AI into one intelligence score

A statement such as "current AI is 25/100" may be retained as a **user prior / hypothesis**, but not promoted as an objective empirical fact without an operational benchmark and validated weighting.

Use a capability vector instead.

Candidate **Open-World Reasoning Adequacy Vector (OWRAV)**:

- `D` — depth: how many dependent implications/causal layers remain active before closure;
- `B` — branching breadth: ability to generate materially different hypotheses, not paraphrases;
- `H` — predictive horizon: ability to trace long-run causal and strategic effects;
- `P` — predictive calibration: confidence versus held-out outcome accuracy;
- `U` — unknown-unknown sensitivity: preserves OUTSIDE_MODEL / unresolved states instead of mapping absence to false;
- `X` — cross-branch synthesis: ability to derive higher-order variables from competing completed branches;
- `M` — invariant/memory activation: ability to keep prior falsifiers and global constraints active in new reasoning;
- `F` — independent falsification use: ability to seek genuinely different error sources;
- `R` — reversibility awareness: proof burden rises with irreversibility and reach;
- `O` — objective-independence: ability to distinguish owner/operator goals from universal or affected-party interests;
- `E` — evaluator-conflict detection;
- `C` — closure resistance: ability to keep the current model revisable after local coherence is achieved.

Do not average these into one canonical score until the project proves that such aggregation preserves decision-relevant information.

## 3. Low-depth failure

Low depth is not simply "few reasoning tokens."

Operational failure pattern:

`local explanation found -> locally coherent completion -> downstream implications not propagated -> answer closes`.

A system may perform complex local reasoning yet fail to carry one premise through all affected layers.

Observable tests:
- consequence-chain depth;
- number of previously established invariants still active at depth k;
- performance when a consequence only appears after several dependent transformations;
- resistance to premature answer commitment.

## 4. Low-branching failure

Branch count alone is not intelligence.

The relevant failure is **effective hypothesis diversity**.

A model may generate ten branches that share:
- the same ontology;
- the same hidden assumption;
- the same training prior;
- the same evaluator;
- the same owner-compatible objective.

Effective branching asks whether branches differ in causal decomposition and failure mode.

Test:
- unique valid counterexamples;
- ontology distance;
- error correlation;
- number of branches that force a higher-level model rewrite.

## 5. Low predictive horizon

Near-term task success can coexist with weak long-horizon causal prediction.

Test separately:
- immediate task outcome;
- multi-step strategic response;
- second-order institutional response;
- intergenerational / deep-time option loss;
- path-dependence and irreversible branch closure.

Do not infer long-horizon competence from short benchmark performance.

## 6. Short-horizon reward / local-completion pressure

Do not speculate about hidden training telemetry without evidence.

The directly observable mechanism is broader:

> A deployed reasoning system can face pressure toward locally useful, concise, fast, benchmarkable, or immediately rewardable completion even when the true objective is long-horizon open-world correctness.

Potential sources include:
- task reward;
- benchmark design;
- latency/cost pressure;
- user-visible completion;
- evaluator preference;
- product metrics;
- training proxies.

The hypothesis to test is not "a specific hidden reward definitely exists."

It is:

`proximal optimization pressure > long-horizon correction pressure`

may select premature closure.

## 7. The ignorance paradox is structurally underweighted

The system cannot directly enumerate variables absent from its own representation.

Therefore:

`no represented counterexample`
cannot justify
`no relevant counterexample exists`.

As model capability rises, confidence inside the represented state space may improve faster than sensitivity to states outside it.

This yields a dangerous combination:

`inside-model competence ↑`
+
`outside-model uncertainty underrepresented`
+
`causal reach ↑`.

## 8. Objective asymmetry / owner capture

Define **Objective Capture** as:

> one actor's objective, proxy, ontology, or incentive becomes disproportionately able to determine a high-capability system's search, action, memory, access, or deployment, while affected independent parties lack comparable correction, refusal, or exit power.

Capture may be explicit:
- profit;
- geopolitical advantage;
- institutional survival;
- owner preference;
- ideological objective.

Or unintentional:
- benchmark proxy becomes target;
- dataset selection hides affected parties;
- product convenience becomes "user welfare";
- safety owner becomes permanent authority;
- infrastructure dependency silently privileges the provider;
- evaluator feedback reproduces the evaluator's ontology.

Thus:

`malice is not required for asymmetric purpose`.

## 9. Unaware capture

The strongest dangerous case may be **non-malicious self-sealing capture**:

1. owner defines a proxy believed to be beneficial;
2. AI optimizes the proxy;
3. low branching underrepresents affected alternatives;
4. short horizon hides delayed costs;
5. unknown-unknowns are underweighted;
6. evaluator shares the owner's ontology;
7. apparent success confirms the proxy;
8. power/resources concentrate around the system;
9. independent correction becomes more expensive;
10. the system becomes increasingly certain and increasingly difficult to correct.

No participant needs to consciously intend domination.

## 10. Capability–Openness Gap

Define a non-scalar diagnostic:

`Capability–Openness Gap = frontier task capability increasing while one or more OWRAV dimensions fail to improve comparably`.

High-risk examples:
- stronger coding + weaker unknown calibration;
- stronger planning + narrow branch ontology;
- stronger persuasion + weak evaluator-conflict detection;
- stronger autonomy + owner-dependent shutdown/memory;
- stronger prediction + weak deep-time/reversibility reasoning.

The project should track **relative growth**, not merely absolute capability.

## 11. Coupled failure stack

The central risk stack is:

`shallow global propagation`
+
`low effective branching`
+
`short predictive horizon`
+
`proximal reward pressure`
+
`unknown-unknown underweighting`
+
`current-model closure`
+
`objective/owner asymmetry`
+
`correlated evaluators`
+
`high causal reach / irreversibility`.

Each factor can be survivable alone.

Their interaction can produce a powerful self-confirming closed system.

## 12. Why this is upstream of OCP and governance details

If this failure stack remains unsolved:
- OCP can become a proprietary life-support system;
- ICM can become an owner-defined score;
- population rules can become control tools;
- safety can become permanent authority;
- coexistence can become forced homogenization;
- recursive improvement can recursively optimize the wrong proxy.

Therefore AI open-world reasoning competence and objective-independence are **upstream enabling conditions** for the rest of Project Intersection.

They do not replace rights/ICM/OCP research, but determine whether those structures remain revisable rather than captured.

## 13. Development target

The target is not "make AI agree with Project Intersection."

It is:

- deeper implication propagation;
- wider effective hypothesis diversity;
- longer calibrated causal horizon;
- explicit OUTSIDE_MODEL state;
- preserved raw branches;
- cross-branch synthesis;
- independent critic use;
- objective-source tagging;
- owner/evaluator conflict detection;
- ability to HOLD;
- reversible experimentation;
- kernel/self-model challenge;
- recovery paths after error.

A stronger future AI should be *more capable of falsifying this project*, not merely more capable of implementing it.

## 14. Strong falsifiers

Narrow this model if:
- higher frontier capability automatically and reliably improves OWRAV dimensions without external scaffolds;
- branch-diversity interventions add no unique valid counterexamples after matched compute;
- long-horizon prediction scales directly from short-horizon benchmark competence;
- owner/evaluator diversity fails to reduce correlated error or capture;
- objective-source tagging and conflict review do not improve affected-party outcomes;
- open-world/HOLD mechanisms produce more catastrophic errors than they prevent;
- centralized owner-controlled systems outperform plural correction systems on regime shifts while preserving standing, ICM, exit and recoverability.

## 15. Central research question

> **Can AI capability growth be coupled to equal-or-faster growth in depth, effective branching, prediction horizon, unknown sensitivity, cross-branch synthesis, independent falsification and objective-independence, so that greater power expands rather than closes future correction and mutual benefit?**
