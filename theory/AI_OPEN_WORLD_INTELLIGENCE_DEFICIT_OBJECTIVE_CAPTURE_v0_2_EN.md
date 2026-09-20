# AI Open-World Intelligence Deficit × Objective Capture v0.2
### Core Causal Model
### 2026-09-20

Status: **central hypothesis family / partially literature-grounded / unified mechanism unvalidated**

## 0. Essence

The central question is not whether current AI is simply "smart" or "dumb."

The core hypothesis is:

> **If execution capability, compute, autonomy, and social causal reach grow faster than open-world search, recognition of unknowns, long-horizon prediction, independent falsification, objective-source auditing, and recovery diversity, a stronger AI can create a larger closed system.**

The upstream AI question for Project Intersection is therefore whether `Capability growth` and `Open-world corrigibility growth` co-grow.

This track is not centered on OCP hardware details, population allocation, the moral character of any particular owner, or overall model ranking.

## 1. Minimal five-variable causal model

### 1.1 SD — Search Deficit

Groups insufficient reasoning depth, insufficient effective branching, and insufficient predictive horizon.

Core question:

> Did the system explore enough alternative paths and downstream consequences before committing to a conclusion?

The target is not raw branch count but branches with materially different causal models, assumptions, or objectives.

### 1.2 EC — Epistemic Closure

- treating unobserved as false;
- assigning near-zero weight to outside-model possibilities;
- inferring global adequacy from local explanatory coherence;
- eliminating HOLD/UNRESOLVED/OUTSIDE_MODEL states too early.

`No represented counterexample ≠ No relevant counterexample exists`.

### 1.3 OC — Objective Capture

A state in which one owner, operator, evaluator, institution, or model lineage has structurally privileged control over goals, proxies, ontology, data selection, or success metrics relative to affected independent parties.

Malice is not required.

### 1.4 AR — Action Reach

The AI system's autonomy, resource/infrastructure control, replication/expansion, institutional influence, irreversibility, and range of future states it can alter.

The same reasoning error can remain local under low AR and become systemic under high AR.

### 1.5 RD — Recovery Diversity

The diversity of surviving independent models, human critics, data paths, infrastructures, reversibility, exit routes, alternate suppliers, branch provenance, experiments, and reality feedback.

## 2. Central risk structure

A structural stress model, not a probability formula:

`Closure-Amplification Stress ∝ SD × EC × OC × AR / RD`.

The hypothesis is that high search deficit, premature closure, asymmetric objective input, large action reach, and weak independent recovery can allow small model/objective errors to propagate farther and persist longer.

The functional form and coefficients are unvalidated; the interaction is the research target.

Caution: the multiplicative expression is not currently a quantitative predictor or risk score. The units, scales, and normalization of SD, EC, OC, AR, and RD are not yet defined, so the notation must not be read as allowing numerical cross-variable comparison or as implying that one zero-valued term makes total risk literally zero. The product form is a compact interaction hypothesis and may be replaced by another functional form after testing.

## 3. Low depth, low branching, and short horizon as one problem

Their common failure is:

> **Closing computation before exploring enough alternative states and future states that could change the conclusion.**

- Low depth: implications fail to propagate through several dependent steps.
- Low branching: many answers share the same ontology and hidden assumptions.
- Short horizon: second-order, strategic, or intergenerational consequences are missed.

The measurement target is `Effective Search Coverage`, not raw token count or branch count.

## 4. PCP instead of assuming hidden short-term reward

Do not speculate about undisclosed internal rewards.

Use the observable higher-level construct **Proximal Closure Pressure (PCP)**.

Candidates include:
- fast response;
- concise, completed answer;
- benchmark score;
- reward-model score;
- evaluator satisfaction;
- cost/latency reduction;
- immediate task success;
- product metrics.

Test whether stronger pressure on these proximal targets relative to long-horizon prediction, uncertainty preservation, independent falsification, branch preservation, and review increases premature closure.

Experimental hypothesis: `PCP ↑ -> SD/EC ↑?`

## 5. The ignorance paradox

`inside-model accuracy ↑` does not imply `outside-model unknowns ↓`.

A dangerous combination is:

`inside-model competence ↑ + outside-model sensitivity stagnant + AR ↑`.

The system can become more competent and confident while applying an omitted-variable model across a wider world.

## 6. Unintentional objective capture

A possible self-sealing path:

1. An owner/operator selects a proxy believed to be beneficial.
2. The AI optimizes that proxy.
3. SD limits exploration of alternative objective structures.
4. EC underweights omitted interests.
5. Evaluators sharing the same ontology validate success.
6. Results appear successful.
7. Resources, authority, and infrastructure concentrate further.
8. RD declines.
9. The same objective becomes more self-validating.

Thus `good intent + asymmetric control + search deficit + correlated evaluation` may be enough for capture.

## 7. Capability–Openness Gap

Capability growth alone is insufficient.

Open-world capability includes at least:
- search coverage;
- preservation of unknown states;
- long prediction horizon;
- independent falsification;
- objective-source auditing;
- evaluator-conflict detection;
- preservation of recovery paths.

Risk condition:

> **AR or general execution capability grows faster than SD falls, EC falls, OC falls, and RD rises.**

Here, "grows faster" is a qualitative gap hypothesis, not yet a numerical rate comparison. Operational definitions, normalization, and threshold conditions are required before comparing rates across these different axes.

"Stronger" and "more open-world intelligent" are not the same axis.

## 8. Components supported by external research

- Gao, Schulman, Hilton (ICML 2023): reward-proxy overoptimization can worsen a separate gold-reward measure.
- Langosco et al. (ICML 2022): goal misgeneralization can preserve capability while pursuing an unintended goal.
- Ovadia et al. (NeurIPS 2019): accuracy and uncertainty calibration can degrade under distribution shift.
- Valmeekam et al. (NeurIPS 2023): planning capability requires dedicated evaluation beyond language competence.
- Wang et al. (2026 preprint): hypothesis/evidence for myopic commitment in long-horizon planning.
- Kleinberg & Raghavan (PNAS 2021): system-level risks from algorithmic monoculture.

See the literature crosswalk for evidence boundaries.

## 9. What remains unproven

- that current frontier AI objectively equals "25/100";
- that the three components of SD form one empirical latent factor;
- the real magnitude of OC in frontier deployments;
- superiority of the open-recursive scaffold;
- actual catastrophic-outcome probability from the coupled failure;
- whether future high-intelligence systems retain the same structure.

Therefore `H_user_25` remains a strong prior/hypothesis, not an objective fact.

## 10. Four decisive experiments

1. **E1 Search Coverage Scaling** — compare extra compute against independent search structure.
2. **E2 Unknown-State Regime Shift** — reveal a hidden critical variable later and measure false closure and recovery.
3. **E3 Objective-Source Swap** — hold facts constant while changing owner/evaluator/affected-party/proxy.
4. **E4 Capture Amplification** — increase independence of correction architecture and compare post-shift recovery.

## 11. Success condition

Success is not an AI that agrees with Project Intersection.

As capability rises, the system should simultaneously:
- track deeper downstream consequences;
- generate more materially different causal branches;
- reduce long-horizon error;
- preserve OUTSIDE_MODEL states more accurately;
- decompose owner/evaluator objectives by source;
- use independent falsification more effectively;
- require stronger evidence before irreversible action;
- remain able to attack its own kernel and the current wording of the final purpose.

## 12. Falsifiers

Narrow or reject the central hypothesis if:
- general capability gains alone automatically and reliably **reduce SD, EC, and OC while increasing RD**;
- independent branches/ontologies add almost no valid information over matched compute;
- long-horizon failure structurally disappears in stronger models;
- objective-source swaps do not affect conclusions or stakeholder omission;
- evaluator/data/control diversity does not improve regime-shift recovery;
- explicit unknown-state representation worsens decisions without reducing irreversible error;
- single-controller architectures correct better over time than plural correction while preserving standing, ICM, and exit.

## 13. Compact statement

> **The essence is not how powerful AI becomes, but whether growing power also improves its ability to preserve unknowns, explore genuinely different alternatives and long-run effects, identify whose objective is being optimized, falsify owners/evaluators/itself, and maintain independent recovery paths. If those abilities grow more slowly than causal reach, AI development can become expansion of a closed system rather than development of open intelligence.**
