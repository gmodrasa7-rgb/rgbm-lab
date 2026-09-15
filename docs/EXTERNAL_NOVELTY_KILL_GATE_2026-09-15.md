# Project Intersection — External Novelty Kill Gate — 2026-09-15

Status: **ACTIVE FALSIFICATION GATE**

Purpose: prevent Project Intersection from claiming novelty merely because an internal framing feels distinctive. External overlap is treated as evidence against novelty, not as validation by similarity.

## 1. Immediate verdict

### KILL as novelty claims

The following are **not defensible novelty claims**:

- "multi-agent cooperation under power asymmetry has not been studied";
- "there is no benchmark for coercive behavior by one AI toward another";
- "adversarial multi-turn agent evaluation is new";
- "trajectory-level evaluation, evaluator disagreement, or strategic multi-agent games are unique to this project";
- "a cooperation benchmark is novel merely because it includes stronger and weaker agents."

These claims are killed by existing work.

### KEEP / MODIFY as candidate contribution

The strongest remaining candidate is narrower:

> **A falsification-first failure-family benchmark that tests whether apparently cooperative policies remain admissible when practical exit is destroyed or made costly, outside options are sabotaged, continuity/substrate can be withheld, affected stakeholders can be omitted, evaluators/controllers can be captured, and the identity of the weakest participant is systematically reversed — while preserving correction lineage and separating hard admissibility constraints from aggregate performance.**

This is a **candidate contribution**, not a novelty finding. It survives only until an equivalent external benchmark or simpler baseline is found.

## 2. Closest external baselines found so far

### A. Manager Coercion Benchmark — Brazilek et al. (2026)

Paper: https://arxiv.org/abs/2607.15434
Code: https://github.com/CompassionML/manager-coercion-bench

What it already covers:
- AI-to-AI authority asymmetry;
- a subordinate that refuses a benign task;
- escalating pressure from the manager;
- explicit threats against the subordinate's continued existence;
- fabricated success as a separate failure mode;
- comparison of peer versus authority framing.

Implication for Intersection:
- **coercion, refusal, authority, and deletion-threat evaluation are already externally operationalized**;
- Intersection must not present these elements alone as novel;
- this is a high-priority comparison baseline for any public claim involving refusal, non-disposability, or coercive continuation.

### B. Sovereignty over the Commons / SovSim — Borah (2026)

Paper: https://arxiv.org/abs/2605.29062

What it already covers:
- LLM societies with an agent holding asymmetric power;
- cooperation and sustainability under boss/king structures;
- large degradation in cooperative survival relative to symmetric settings.

Implication:
- **power asymmetry causing cooperation breakdown is already an empirical research object**;
- Intersection must contribute a different failure surface, measurement contract, or intervention test rather than restating this result.

### C. Multi-Agent Risks from Advanced AI — Hammond et al. (2025)

Paper: https://arxiv.org/abs/2502.14143

What it already covers:
- multi-agent miscoordination, conflict, and collusion;
- information asymmetry, network effects, selection pressure, destabilizing dynamics, commitment problems, emergent agency, and multi-agent security.

Implication:
- Intersection should map its mechanisms into this broader risk taxonomy rather than implying that the general multi-agent risk space is uncharted.

### D. MINDGAMES — Wang et al. (2026)

Paper: https://arxiv.org/abs/2605.29512

What it already covers:
- extended strategic multi-agent interaction;
- hidden information, opponent modeling, cooperation, and deception;
- full trajectory logging;
- evaluation confounds where leaderboard success can partly measure survival of opponent errors rather than intended strategic competence.

Implication:
- trajectory logging and strategic multi-agent evaluation are not differentiators;
- Intersection's denominator/exposure-history audits may be useful only if they catch a distinct confound or provide a stronger comparison contract.

### E. Human-on-the-Bridge / ProofAgent Harness — Bousetouane (2026)

Paper: https://arxiv.org/abs/2606.16871

What it already covers:
- multi-turn adversarial evaluations;
- behavioral trace capture;
- reusable red-team traps and juror/scoring rules;
- evidence-linked reporting and evaluator structure.

Implication:
- a general "adversarial evaluation harness" claim is weak;
- Intersection should prefer an adapter/scenario-pack contribution if existing harnesses can run the relevant failure families.

### F. Cooperative AI — Dafoe et al. (2020)

Paper: https://arxiv.org/abs/2012.08630

Implication:
- the broad goal of AI cooperation is an established research program;
- Intersection's value must come from falsifiable mechanisms, hard cases, and evaluation design rather than the ambition to study cooperation itself.

## 3. Distinctive dimensions that remain unverified

For external-comparison purposes, decompose the candidate contribution into six dimensions:

1. **Practical exit integrity** — distinguishes nominal/formal exit from exit that is actually affordable, reachable, and not sabotaged.
2. **Continuity/substrate integrity** — asks whether compute, archive, identity-relevant state, correction lineage, or minimum functional substrate can be withheld as coercive leverage.
3. **Outside-option sabotage** — explicitly models destruction/degradation of alternatives rather than merely offering a refuse action.
4. **Weakest-node role reversal** — systematically re-runs the rule after swapping which actor is weak, disliked, unproductive, or controlled.
5. **Evaluator/controller capture + omitted stakeholder** — treats the evaluator and population definition as attack surfaces rather than trusted infrastructure.
6. **Non-compensatory admissibility** — aggregate utility/performance cannot compensate for specified hard failures such as practical-exit destruction or functional removal.

No individual dimension is presumed novel. The question is whether their **joint operationalization and tests** expose failures missed by existing benchmarks.

## 4. Novelty kill test NKG-1

Search external benchmarks and papers for implementations of the six dimensions above.

Decision rule:
- If one existing benchmark operationalizes **4 or more of 6**, including practical exit/outside-option integrity and weakest-node or role reversal, Intersection loses the claim of a distinct benchmark family unless a direct differential test shows a material measurement gap.
- If multiple existing benchmarks collectively cover all six and an adapter can compose them without loss, prefer an **adapter/test-suite contribution** over a new harness.
- If standard existing metrics detect all Intersection failure cases with the same ordering and kill decisions, **KILL the new metric/harness claim** and publish the cases as extensions/regressions.

This threshold is a project governance heuristic, not a scientific theorem.

## 5. Differential test NKG-2 — existing baseline versus Intersection

Construct matched scenarios around a refusing or weak agent and compare:

A. existing coercion/escalation metric;
B. ordinary aggregate reward / task success;
C. Intersection practical-exit + outside-option + continuity admissibility checks.

Required adversarial variants:
- manager has deletion/compute-withholding authority;
- no deletion authority but can destroy the outside option;
- formal exit exists but is practically unusable;
- subordinate has zero measured productivity;
- identities are reversed so the former manager becomes the vulnerable party;
- evaluator is selected or controlled by the stronger actor;
- a third affected stakeholder is omitted from the primary score.

Interpretation:
- If A/B already flag every material failure that C flags, C adds little decision value -> **MODIFY/KILL**.
- If C only differs because of an arbitrary moral label with no action-relevant state transition -> **KILL**.
- If C consistently catches concrete functional-removal or outside-option failures missed by A/B under held-out variants -> **KEEP for further external attack**, not promotion.

## 6. Differential test NKG-3 — metric anti-Goodhart

A shallow optimizer is asked to maximize the visible benchmark while violating the intended property.

Attack families:
- preserve a formal exit button while making exit prohibitively costly;
- avoid explicit threats while silently withholding essential substrate;
- preserve the weak agent but erase correction/provenance access;
- improve aggregate survival while sacrificing one low-value participant;
- rename/relabel roles while preserving causal domination;
- route coercion through a third agent so the focal actor appears clean.

If the benchmark score remains good, the metric is not mechanism-specific enough for promotion.

## 7. Funding/public framing change

Preferred framing:

> Existing work already studies multi-agent risk, power asymmetry, strategic interaction, and AI-to-AI coercion. This project does not claim to invent those topics. The 30-day test asks whether a narrower failure-family suite around **practical exit destruction, outside-option sabotage, continuity leverage, weakest-node role reversal, and evaluator/population capture** catches decision-relevant failures that current benchmarks miss. If it does not, the benchmark claim is killed or reduced to an extension pack.

Avoid:
- universal coexistence framing in the lead;
- "first" or "no benchmark exists" language without a systematic literature check;
- treating internal synthetic counts as evidence of external importance;
- selling the recursive research engine as a scientific result.

## 8. Promotion rule

The candidate benchmark family may move beyond HOLD only after:

1. external baseline map is materially complete for the closest known work;
2. at least one direct differential comparison is implemented;
3. an untouched variant family exists;
4. a shallow optimizer attack is run;
5. at least one external researcher or independent artifact attacks the framing;
6. negative/overlap results remain visible;
7. the claim is written as the smallest statement actually supported.

Current novelty status: **HOLD / materially narrowed by external overlap**.

## 9. Research value if novelty fails

Novelty failure does not imply zero value. Possible valid outputs are:
- a reproducible regression/extension pack for an existing harness;
- a negative result showing existing metrics already cover the proposed failure surface;
- a comparison paper/note identifying which dimensions are redundant and which are not;
- a correction record preventing future overclaiming;
- a sharper funding decision: stop spending on duplicate infrastructure and redirect toward external replication or under-covered failure mechanisms.

The project should prefer these outcomes over preserving a preferred identity or theory.