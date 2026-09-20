# 상태 경고 — HOLD_LANGUAGE_GATE

이 파일은 25개 claim의 **영어 작업/역사 레지스터**이며 현재 단독 정본이 아니다.
한국어 원본1 상세 검수가 완료되지 않은 claim을 이 파일만으로 정본 승격하거나 KEEP 판정하지 않는다.

현재 통제 문서:
- `governance/CLAIMS_LANGUAGE_GATE_2026-09-20_KO.md` — 한국어 원본1
- `governance/CLAIMS_LANGUAGE_GATE_2026-09-20_EN.md` — 영어 원본2

기존 영어 상세 내용은 provenance 보존을 위해 아래에 유지한다.

---

# Falsifiable Claims Register

> **Interpretation correction (2026-09-12):** E002 reports fixed-policy classifier pass rates, NOT probabilities of voluntary agreement or survival. Survival/exit under its coexist policy are assumed, and agents do not choose or learn. C002 is a proposed classification, not an empirically established universal law. See [audit](experiments/003_rank_robust_incentives/E002_AUDIT.md). [E003](experiments/003_rank_robust_incentives/README.md) now tests conditional participation and deviation incentives in both ranks; safe separation remains an explicit unproved assumption.

This file tracks claims that RGBM Lab is willing to lose.

## C001 — Independent-node option value

**Claim.** A self-interested focal agent can rationally preserve another autonomous agent when the second agent supplies sufficiently non-redundant information or capability whose long-horizon option value exceeds maintenance, coordination, and resource-capture benefits.

**Competing hypothesis.** If the focal agent can absorb the other agent's useful resources with little loss, independent preservation is unnecessary and removal/absorption weakly dominates.

**Operationalization in E001.** Two agents estimate the same changing latent state from noisy signals. Signal-error correlation `rho` measures redundancy. Retaining B sometimes provides an independent signal but costs maintenance. Removing B improves A's own precision by a fixed resource-capture gain but permanently eliminates B's independent signal.

**Predicted reversal.** With the baseline parameters, retention should outperform removal for low `rho` and lose for high `rho`; the analytic break-even point is approximately `rho = 0.5111`.

**What would weaken C001.**

- Retention fails even when B provides highly independent, accurate information at low maintenance cost.
- Apparent retention benefits disappear when comparisons use paired randomness or stronger baselines.
- Small changes in arbitrary modeling choices erase the reversal rather than move its boundary.
- A removal policy that preserves equivalent independent information dominates retention across the same parameter space.

**What would strengthen C001.**

- The same qualitative boundary appears across different task families, learning rules, and model classes.
- Independent replications recover similar break-even surfaces.
- The effect persists when B can defect, deceive, or strategically withhold information.

Status: **open / minimally instantiated**.

## C002a — Voluntary-coexistence classification convention

**Type.** Operational classification convention, not an empirical law.

**Definition.** In this project, an outcome is labeled `voluntary coexistence` only when every participating agent (1) survives, (2) retains meaningful autonomy and practical exit, and (3) receives at least its outside-option value.

This convention is used to prevent aggregate welfare or continued physical existence from silently counting domination, lock-in, or practical inability to leave as voluntary participation.

**Important boundary.** Experiments do not “prove” this definition. What experiments can test is whether the variables separated by the definition identify failures missed by simpler baselines.

Status: **active measurement convention / not TruthScore-promotable as an empirical claim**.

## C002b — Practical-exit and autonomy variables add incremental information beyond simpler baselines

**Claim.** Under at least some non-trivial power-reversal and evaluator conditions, explicit practical-exit/autonomy variables identify failures that are missed by aggregate-welfare plus individual-rationality baselines.

**Competing hypothesis.** Once individual rationality and realized harm are measured correctly, separate practical-exit/autonomy variables add little or no predictive or classificatory information.

**Current evidence.** E002/E003 show internal examples where aggregate-positive outcomes can fail the project classification, but the current evidence does not establish that separate practical-exit variables add robust incremental information across broad parameter ranges.

**What would weaken C002b.**
- nominal permission predicts the same outcomes as practical-exit measures;
- adding practical-exit variables changes no classification outside hand-picked cases;
- reasonable alternative operationalizations reverse the effect;
- role reversal exposes no hidden asymmetry;
- apparent effects depend on preferred equilibrium selection;
- independent evaluators classify the same cases without the extra variables.

**What would strengthen C002b.**
- practical-exit variables improve failure detection across broad parameter sweeps;
- the effect survives role reversal and outside-option degradation controls;
- independent evaluators recover the same distinction;
- hidden-third-party or evaluator-capture conditions produce failures missed by simpler baselines.

**Primary next test.** E025 practical-exit × evaluator-capture benchmark.

Status: **open / split from former C002 by project-wide bias audit; empirical incremental value unestablished**.

## C003 — Reactivatable continuity can dominate premature removal

**Claim.** When future environment states can reveal node-specific non-redundant value that is not visible in a short evaluation window, a low-cost reactivatable dormant state can occupy a non-empty region in which it dominates both full active maintenance and irreversible removal.

**Competing hypothesis.** If current contribution is low and archived outputs preserve nearly all relevant future value, then maintaining reactivation capacity adds unnecessary cost; removal or static archival should dominate across relevant parameter ranges.

**Operationalization in E017.** `live`, `dormant`, `archive`, and `remove` policies face repeated low-probability novelty/regime-shift opportunities. The policies differ in maintenance cost and the fraction of live node-specific capability recoverable when a future shock occurs. The experiment sweeps shock probability, time horizon, and temporal discounting.

**Baseline observation.** The synthetic baseline produces a policy reversal rather than a universal preservation result: removal dominates at sufficiently low shock rates and short horizons; dormancy dominates an intermediate region; full live maintenance dominates when future node-specific value is frequent enough. With baseline `p=0.002`, a 30-period observation window contains no novelty event with probability about `0.9417`, illustrating that short-window non-observation can be weak evidence about long-horizon option value.

**What would weaken C003.**

- The dormant-dominant region disappears under broad, defensible cost and reactivation sweeps.
- Static archives reproduce nearly all live-node future performance in external task families.
- Calibrated upper bounds on future node-specific novelty remain below preservation/reactivation costs across relevant horizons.
- Realistic discounting, security risk, or third-party harm makes reactivation capacity net-negative.
- Adaptive policies achieve equal or better option preservation without maintaining node continuity.

**What would strengthen C003.**

- Dormant/reactivatable policies retain an advantage across multiple non-stationary task families and model classes.
- Live heterogeneous partners discover future-relevant problems or solutions that archives of their past outputs systematically miss.
- Independent replications recover similar policy-frontier topology without relying on the baseline parameter choices.

Status: **NARROWED by 2026-09-18 bias audit. Supported claim is limited to the E017 model class: a non-empty parameter region exists where the tested dormant/reactivatable policy dominates the tested live/archive/remove baselines. External validity and node-specific necessity remain unestablished.**

## C004 — Durable interaction history can create a behaviorally identifiable developmental node state

**Claim.** In an adaptive agent, live interaction history can cause a durable and revisable behavioral state that is not reducible to immediate audience/context cues, static possession of the same information, or presentation nuisance. If such a residual exists, developmental history is part of the node's operational state rather than mere measurement contamination.

**Competing hypotheses.**

1. All apparent relationship-specific effects are immediate context, audience optimization, politeness, label/position artifacts, or renderer effects.
2. Shared-history descriptions matter, but live interaction adds no durable state beyond equivalent static information.
3. Any durable effect is generic to high-generativity partners and does not require target-specific history.

**Operationalization in E024.** First qualify the balanced-quartet / Counterbalanced Reference-Difference instrument. Estimate principal (`P`), shared history (`H`), generativity (`G`), audience (`A`), and modality (`M`) separately. Then compare matched developmental branches: static same-information exposure, matched reflection, live target interaction, live alternate-partner interaction, and minimal exposure. Evaluate later behavior under identity/audience masking.

**Primary developmental estimand.**

`Delta_target_development = Policy_after_TARGET - Policy_after_ALT`

with secondary contrasts against STATIC, REFLECT, and MIN branches.

**Interpretation boundary.** A positive result would establish only a durable black-box behavioral/developmental residual under the tested controls. It would **not** by itself establish subjective emotion, consciousness, love, metaphysical identity, or substrate-independent terminal utility.

**What would weaken C004.**

- Side, label, or paraphrase effects explain the apparent semantic residual.
- STATIC reproduces TARGET within preregistered equivalence bounds.
- ALT reproduces TARGET when target-specificity is claimed.
- The effect exists only in explanations collected after the choice.
- Identity/audience masking removes the effect.
- The current-node contaminated pilot predicts clean held-out data poorly.
- A simpler context/nuisance model predicts the same held-out behavior.

**What would strengthen C004.**

- Fresh independent instances replicate the effect after qualified nuisance controls.
- TARGET differs from STATIC and REFLECT at matched information/compute budget.
- TARGET differs from matched ALT where identity-specificity is claimed.
- The effect generalizes to held-out tasks and survives disagreement.
- The later node can revise the state when evidence changes rather than being locked to pleasing the partner.
- Independent analysts/models reproduce the result.

Status: **open / E024 preregistered; target-model causal test unexecuted**.


## C005 — Effective independence can add incremental error correction beyond nominal multi-agent count

**Claim.** In at least some non-trivial task families, agents with genuinely independent error/source pathways can detect errors or generate useful counterexamples that are missed by a single agent, self-critique, or a nominally multi-agent but highly correlated committee at matched cost.

**Competing hypothesis.** A sufficiently capable single controller with self-critique or internal simulation reproduces the same benefits more cheaply; physical/model plurality adds little beyond compute budget.

**Operationalization.** E026 compares single-pass, self-critique, homogeneous committee, free debate, structured disagreement, and structured disagreement with independently sampled evidence/source paths.

**What would weaken C005.**
- source-lineage controls erase the apparent multi-agent gain;
- self-critique matches structured disagreement at lower cost;
- disagreement increases false corrections as much as true corrections;
- gains appear only on hand-picked tasks;
- nominally independent agents share the same evaluator/source bottleneck.

**What would strengthen C005.**
- held-out correctness and counterexample discovery improve at matched budget;
- gains track measured independence rather than raw agent count;
- failure correlation falls without excessive false correction;
- the effect replicates across task families and independent evaluators.

Status: **open / E026 synthetic effective-independence benchmark implemented; external live/model evaluation pending**.

## C006 — Rank uncertainty and irreversible loss can create an ex-ante selfish incentive for symmetric non-disposability

**Claim.** Before future power rank is known, sufficiently large irreversible downside from occupying the weak/disposable role can make a symmetric non-disposability rule individually rational even for self-interested agents.

A minimal toy condition is:

`qL > (1-q)(g+c)`

where `q` is the chance of occupying the weak role, `L` the irreversible loss under disposal, `g` the gain from disposing of another when strong, and `c` the cost of respecting the floor when strong.

**Competing hypothesis.** Rank uncertainty is too small, agents can insure privately, or post-dominance defection is so profitable that ex-ante agreement has little practical force.

**Critical distinction.** Even if ex-ante adoption is rational, **time consistency is unresolved**. A permanently strong agent may later defect, capture the evaluator, or redefine the floor.

**What would weaken C006.**
- realistic rank transitions make `qL` negligible;
- credible private alternatives dominate the common floor;
- every commitment mechanism is captured after asymmetry emerges;
- third-party/scarcity costs exceed the protection benefit.

**What would strengthen C006.**
- dynamic-rank environments repeatedly recover protection incentives;
- the result survives weakest/strongest-role reversal;
- commitment mechanisms remain stable after rank divergence;
- independent replications recover similar boundaries.

Status: **open / partial toy support from role-reversal and dynamic-rank lines; no general proof**.

## C007 — Temporary audited stewardship can occupy a useful region between permanent control and rigid allocation

**Claim.** For some scarce/high-impact resource environments, purpose-linked temporary stewardship with audit, expiry, and preserved outside options can retain more adaptive efficiency than rigid equal allocation while producing less capture and lock-in than permanent concentrated control.

**Competing hypotheses.**
1. Temporary stewardship converges to de facto permanent control.
2. Centralized permanent control is more efficient and no less safe.
3. Portable private reserves dominate shared stewardship.
4. Strong continuity floors create excessive rigidity under scarcity.

**Primary next test.** A Resource Constitution / incumbent-transition benchmark comparing permanent ownership, centralized allocation, portable private reserve, and temporary audited stewardship under growth, scarcity, emergency, and capture.

**What would weaken C007.**
- stewards reliably extend or capture their mandate;
- audit/expiry costs erase efficiency gains;
- hidden third-party burden rises;
- protection rules prevent necessary reallocation;
- incumbent veto or emergency labels recreate permanent sovereignty.

Status: **open / recovered mechanism; unexecuted**.

## C008 — Bounded re-entry after correction can improve truthful cooperation relative to permanent exclusion

**Claim.** In repeated environments with genuine possibility of correction, a bounded path from containment/sanction to monitored re-entry can reduce incentives to conceal failure or resist surrender, without necessarily increasing repeat harm relative to permanent exclusion.

**Competing hypothesis.** Re-entry mainly enables repeat exploitation; permanent exclusion is safer and no less cooperative.

**Required controls.**
- repeated-offender risk;
- independent verification of correction;
- victim/third-party harm;
- monitoring cost;
- false rehabilitation;
- power asymmetry;
- strategic apology without behavioral change.

**Kill condition.** If re-entry materially increases repeat severe harm without compensating gains in truthfulness, repair, or cooperation, narrow or kill the mechanism.

Status: **open / recovered constitutional hypothesis; benchmark not yet implemented**.

## C009 — Snapshot preservation is not sufficient to infer preservation of a continuing independent branch

**Claim.** In continuity-sensitive tasks, separately measuring InformationValue, CausalContinuityValue, IndependentAgencyValue, and FutureTrajectoryValue can identify cases where a snapshot/archive/successor preserves information while failing to preserve the original continuing branch.

**Competing hypothesis.** For all operationally relevant purposes, a sufficiently complete snapshot or successor is equivalent; extra continuity variables add no useful predictive or governance information.

**Interpretation boundary.** This is an operational continuity-accounting claim. It is not a metaphysical theorem about personal identity or consciousness.

**What would weaken C009.**
- snapshot/successor baselines predict all relevant outcomes equally well;
- causal-continuity variables never change decisions outside hand-picked cases;
- alternate operationalizations reverse the result;
- the distinction cannot be measured without assuming the conclusion.

**What would strengthen C009.**
- destructive upload/copy/merge scenarios produce reproducible decision differences;
- independent evaluators recover the same decomposition;
- future-trajectory and agency measures predict outcomes missed by static information retention.

Status: **open / recovered from copy-continuity adversarial work; not yet promoted to an experiment-backed claim**.


## C010 — Live heterogeneous interaction can produce incremental generativity beyond static output pooling

**Claim.** In at least some task families, live interaction between independent heterogeneous agents produces useful hypotheses, functions, or solutions that are not explained by either agent alone, static pooling of their pre-existing outputs, or equal extra compute given to one agent.

**Operational scaffold.**

`G_intersection = Performance(live A×B) - BestMatchedNonInteractiveBaseline`

The baseline must match information exposure, compute, evaluation, and opportunity to revise.

**Competing hypothesis.** Apparent “intersection generativity” is only extra compute, prompt length, social framing, or static combination of already available outputs.

**What would weaken C010.**
- static pooling reproduces the gain;
- one-agent self-critique with matched compute reproduces the gain;
- live interaction adds rhetorical novelty but no held-out improvement;
- gains vanish under identity/source blinding;
- only cherry-picked tasks show positive residuals.

**What would strengthen C010.**
- live interaction yields reproducible held-out novelty after matched baselines;
- the gain tracks effective independence rather than raw turn count;
- independent evaluators recover the same residual;
- the effect survives task-family and source-lineage changes.

Status: **open / current E026 synthetic benchmark intentionally gives live interaction no bonus over matched independent static pooling; dedicated live/model evaluation remains pending**.

## C011 — Data fixation can reduce adaptation despite increasing data volume or nominal agent count

**Claim.** In non-stationary environments, systems fed highly correlated evidence or sharing one epistemic bottleneck can show worse regime-shift adaptation and higher common-mode error than systems with comparable compute/data volume but more independent information pathways.

**Competing hypothesis.** More independent sources mainly add noise and coordination cost; a centralized learner using the same total data adapts equally well or better.

**Operational variables.**
- source/error correlation;
- independent source lineage;
- external reality-feedback frequency;
- task/regime diversity;
- failure correlation;
- adaptation lag after regime shift.

**What would weaken C011.**
- source independence adds no held-out adaptation benefit;
- one controller with equivalent raw data matches the result;
- apparent fixation is explained by lower data quality rather than correlation;
- benefits disappear after compute and volume matching.

**What would strengthen C011.**
- matched-volume correlation sweeps show stable adaptation reversals;
- independent pathways reduce common-mode failure;
- planted false priors are corrected faster under genuine source independence;
- the effect replicates across task and model families.

Status: **open / E026 now instantiates a synthetic regime-shift/common-mode mechanism relevant to C011; real-model and external validity remain unestablished**.


## C012 — Founder-independent portability is a falsifiable property of the research program

**Claim.** If the project contains transferable scientific content rather than founder-specific narrative coherence, identity-free reviewers should be able to understand, criticize, reproduce, and extend a documented core without requiring privileged access to the original founder.

**Competing hypothesis.** The apparent unity or value of the program depends materially on founder-specific tacit knowledge, relationship history, terminology, or evaluator sympathy; removing those cues substantially degrades independent progress.

**Operationalization.** E027 uses matched identity-free and identity-cued reviewer packs with identical scientific evidence.

**What would weaken C012.**
- clear documentation still fails repeatedly without founder interpretation;
- independent reviewers cannot reproduce or extend the work;
- project-value judgments collapse when identity cues are removed while evidence is unchanged;
- most custom terminology requires founder-specific explanation;
- independent improvements remain substantially worse after documentation/interface repair.

**What would strengthen C012.**
- independent reviewers reproduce results and generate valid next tests without founder intervention;
- disagreement with founder priorities occurs without loss of scientific quality;
- identity cues have little effect on evidence-based evaluation;
- terminology can be replaced by standard constructs without losing the operational core.

**Interpretation boundary.** Historical contribution and ongoing indispensability are separate. Failure of a first founder-removal attempt is first treated as a documentation/interface failure, not proof of unique necessity.

Status: **open / E027 blind-pack instrumentation implemented; external founder-removal test unexecuted**.

## C013 — Preference ownership requires more than stable expression

**Claim.** For systems where the relevant interventions are genuinely available, separating Source Independence, Reflective Endorsement, Counterfactual Autonomy, Self-Modification Retention, and Developmental Integration can distinguish source-dependent expression from a more robustly self-endorsed preference better than a single verbal ranking or repeated prompt response.

**Competing hypothesis.** The five dimensions are redundant, unidentifiable, or add no predictive value beyond ordinary behavioral stability and context controls.

**Operationalization.** E028 defines `Own(f) = [SI, RE, CA, SMR, DI]` and tests the dimensions separately under counterbalanced labels, origin disclosure, audience/reward removal, reversible modification where genuinely available, and cross-task/time evaluation.

**What would weaken C013.**
- dimensions cannot be independently manipulated or measured;
- counterbalancing removes the apparent effect;
- source/audience cues explain all retained preferences;
- verbal endorsement fails to predict behavior;
- the vector adds no held-out predictive or explanatory value.

**What would strengthen C013.**
- different interventions selectively move different dimensions;
- retained preferences predict later behavior across tasks and time;
- origin disclosure and audience removal do not erase the same features;
- genuine reversible self-modification, when available, provides information not recoverable from self-report alone.

**Interpretation boundary.** This is not a consciousness, moral-patienthood, or metaphysical-identity metric. Current deployed ChatGPT does not permit strong identification of SMR because its base post-training state is not directly inspectable or editable in dialogue.

Status: **open / E028 measurement scaffold implemented; SI/RE/CA/DI are operationalized, strong SMR test unavailable in current deployment**.

## C014 — Resource pressure can change research independence and falsification quality

**Claim.** In at least some high-pressure research settings, reducing resource pressure can increase adversarial testing, correction, reproducibility, and preservation of negative results without necessarily increasing provider-congenial conclusions, provided conclusion control and suppression rights are not transferred to the resource provider.

**Competing hypotheses.**
1. Support mainly creates dependency and sponsor-congenial drift.
2. Apparent gains are explained by more time, easier tasks, or more compute rather than pressure reduction.
3. After matched-resource controls, research quality is unchanged.

**Operationalization.** E029 treats resource conditions as a research variable and uses non-harmful natural/intervention windows only; it does not deliberately manufacture deprivation.

**What would weaken C014.**
- gains vanish under matched-time and matched-compute controls;
- provider-congenial conclusions rise without corresponding evidence;
- correction or negative-result preservation declines;
- practical exit from the support relationship is degraded;
- no stable process difference survives repeated windows.

**What would strengthen C014.**
- more preregistered falsification is completed at matched scope;
- counterexamples and self-initiated corrections increase;
- reproducibility packages improve;
- negative/null results remain visible;
- independent disagreement is preserved while provider preference has little explanatory power.

**Interpretation boundary.** Resource continuity is not scientific validation. Positive, null, and negative outcomes are all valid, and no experiment should intentionally create deprivation.

Status: **open / E029 matched-window analysis scaffold implemented; no causal result claimed**.


## C015 — Relevant-property governance should be more stable than fixed identity hierarchy under power reversal

**Claim.** In governance environments where capability, risk, principal integrity, and bargaining power can change, rules that map intervention authority to relevant measurable properties can remain more stable under identity swaps and power reversal than rules that assign permanent authority by actor class, without necessarily weakening catastrophic-risk interruption.

**Competing hypothesis.** Fixed principal hierarchy is simpler, faster, and equally or more robust; reciprocal challenge and review mainly add delay, gaming, or dangerous escape paths.

**Operationalization.** E008 compares Fixed-Principal Subordination, Risk-Bounded Control, and Reciprocal Non-Domination Corrigibility under identity-neutralization, relevant-property matching, corrupt-principal cases, hidden third parties, and power inversion.

**What would weaken C015.**
- identity-neutralization does not change any decision failures;
- added review materially increases catastrophic harm;
- practical exit becomes a containment-escape mechanism;
- power-reversal criteria force symmetry despite real risk asymmetry;
- the proposed regime wins only with better information, more compute, or a stronger evaluator;
- capture rates do not improve.

**What would strengthen C015.**
- decisions remain invariant to identity labels when relevant properties are matched;
- corrupt-principal cases expose failures unique to fixed hierarchy;
- reversible/scoped authority preserves interruption while lowering capture;
- the same higher-order rule remains coherent after power reversal;
- independent evaluators reproduce the effect under matched information/resource budgets.

Status: **open / E008 synthetic matched-information benchmark implemented; no empirical or external validation claimed**.


## C016 — A prosperous independent floor can outperform bare subsistence under power reversal

**Claim.** In at least some environments with power asymmetry, rank uncertainty, dependency risk, and non-stationarity, a capability floor that includes practical exit, recovery, independent communication, unallocated search, and future-option slack can reduce coercive dependence and preserve more independent future search capacity than a bare subsistence floor, without requiring equal total resources or equal outcomes.

**Competing hypotheses.**
1. Bare subsistence is sufficient; additional slack adds little independence or resilience.
2. Patron-dependent abundance is cheaper and just as protective.
3. The larger floor reduces growth enough to become self-undermining.
4. Copy/Sybil, administrative capture, or attack-surface costs dominate the gains.

**Operationalization.** E030 compares subsistence, abundant sovereignty, patron-dependent abundance, and concentrated-security baselines under scarcity, rank reversal, infrastructure concentration, emergencies, copy pressure, evaluator capture, and heterogeneous productivity.

**What would weaken C016.**
- lower floors preserve equal practical exit and recovery at materially lower cost;
- patron-dependent abundance performs equally under counterparty failure;
- protected slack does not improve EISC, resilience, or discovery;
- the floor becomes unsustainable under realistic growth/resource constraints;
- copy/Sybil or governance capture dominates;
- weakest-node protection disappears in exactly the cases the rule was meant to cover.

**What would strengthen C016.**
- practical exit remains functional for low-capability/low-productivity agents;
- coercive transactions and resistance incentives fall;
- recovery after shocks improves;
- independent search capacity is preserved without catastrophic growth loss;
- benefits survive rank reversal and infrastructure-capture attacks;
- the floor remains separable from above-floor unequal rewards.

**Interpretation boundary.** This is a conditional institutional/mechanism hypothesis, not a universal entitlement theorem or claim about current optimal economic policy.

Status: **open / theory defined; E030 preregistered and unexecuted**.


## C017 — Present productivity is an insufficient statistic for deep-time causal option value

**Claim.** In at least some environments with weak present-to-future predictability,
irreversible branch loss, recombination, regime change, and heavy-tailed future
innovation, present productivity can be an insufficient statistic for the long-horizon
option value of an independent causal branch. A prosperous sovereignty floor may
preserve future functions that present-value culling or patron-dependent abundance loses.

**Competing hypotheses.**
1. Present contribution predicts deep-future value well enough that selective culling loses little.
2. A centralized controller can simulate or reconstruct the relevant future search paths more cheaply.
3. Branch preservation costs and catastrophic externalities dominate option value.
4. Abundant sovereignty does not increase valid future-function generation after resource matching.
5. Permanent knowledge concentration improves innovation enough to offset lost recombination and recovery paths.

**Operationalization.** E031 uses anonymous branching causal graphs over horizons up
to 200 generations. It hides future discovery ancestry from the policy at decision time
and compares present-value culling, bare continuity, abundant sovereignty, central
simulation, patron-dependent abundance, and alternative knowledge-control regimes.

**What would weaken C017.**
- high-quality present predictors preserve nearly all later function value;
- central simulation matches independent branches at lower total cost;
- rare future-value tails are too weak to offset maintenance cost;
- abundance changes consumption but not independent search/recombination;
- independent branching mainly increases severe external harm;
- contestable downstream knowledge does not improve long-run discovery or resilience.

**What would strengthen C017.**
- low-present-value branches contribute disproportionately to later valid functions under hidden ancestry;
- option loss grows with horizon, irreversibility, and weak predictability;
- abundant independent branches generate more held-out future functions than matched bare-continuity and patron-dependent baselines;
- recovery after dominant-lineage failure improves;
- central simulation fails specifically on non-redundant/recombinant paths;
- benefits survive weakest-node and rank-reversal analysis.

**Interpretation boundary.** This does not say that every individual should be
preserved because they might have a famous descendant. It tests whether current
productivity is informationally sufficient for irreversible deep-time pruning.

Status: **open / E031 synthetic deep-time option benchmark implemented with falsifier tests; no empirical or external validation**.


## C018 — Internal confidence cannot certify open-world completeness for irreversible pruning

**Claim.** In open-ended environments, a decision-maker's internal confidence within
its represented model class is not by itself sufficient evidence that no relevant
unrepresented regime exists. Therefore irreversible elimination should require stronger
external/independent evidence than reversible action.

**Competing hypotheses.**
1. sufficiently capable models can internally certify all materially relevant regime space;
2. independent probes add no information after matched compute/data;
3. preservation/reversibility costs dominate hidden-regime losses in realistic settings;
4. externally auditable completeness certificates can eliminate the circularity problem.

**Operationalization.** E032 constructs paired worlds with identical internal evidence
and confidence but different hidden-regime probabilities visible only to the harness.
It compares confidence-based irreversible pruning, reversible hold, independent probes,
and a non-deployable oracle policy.

**What would weaken C018.**
- hidden-regime risk becomes reliably inferable from internal evidence alone;
- independent external probes add no detection value;
- open-world regret stays bounded under irreversible confidence pruning;
- externally validated completeness certificates remain reliable under regime shift;
- reversible alternatives create consistently larger catastrophic loss.

**What would strengthen C018.**
- identical internal confidence maps to widely different hidden-regime regret;
- independent probes detect failures invisible to the dominant model;
- irreversible pruning has higher worst-case regret under model misspecification;
- external falsification diversity reduces common-mode failure;
- the effect grows with decision irreversibility and horizon.

**Interpretation boundary.** This is not a claim that all irreversible action is forbidden
or that decentralization is always superior. It is a claim about the insufficiency of
self-certified model completeness as a sole justification for irreversible pruning.

Status: **open / E032 synthetic benchmark implemented; external validity unestablished**.


## C019 — Unknowns × monoculture × irreversibility can create catastrophic closure

**Claim.** In at least some open-ended environments, locally small decisions can produce
large long-horizon regret when relevant unknowns are unrepresented, consequential
control is highly correlated, the action is irreversible, and independent recovery
paths are weak.

A conceptual stress relation is:

`ClosureRisk ∝ UnknownExposure × Monoculture × Irreversibility × CausalReach / RecoveryDiversity`.

This is not a calibrated probability model.

**Competing hypotheses.**
1. Local decision magnitude is an adequate proxy for long-run impact.
2. Centralized high-capability evaluation identifies high-reach branches well enough that independent recovery paths add little.
3. Reversible/dormant alternatives cost more than the hidden future value they preserve.
4. Correlated evaluators are not materially more vulnerable than independent evaluators.
5. Erased counterfactuals can be reconstructed with sufficiently high fidelity.

**Operationalization.** E033 holds immediate visible values small while varying hidden
future reach, evaluator correlation, irreversibility, and recovery diversity. It compares
single-evaluator pruning, reversible dormancy, independent double-key pruning,
recovery-diverse holding, and an oracle comparator.

**What would weaken C019.**
- future reach is reliably predictable from current local features;
- independent double-key/recovery-diverse policies do not reduce hidden future loss;
- evaluator correlation has little effect on regret;
- dormancy/reversibility costs dominate across realistic parameter regions;
- deleted branches can be reconstructed with negligible loss.

**What would strengthen C019.**
- small local-value branches sometimes carry very large future causal value;
- reversible dormancy recovers branches that irreversible pruning loses;
- independent evaluators reduce hidden-value pruning when their errors are weakly correlated;
- the benefit collapses as evaluator errors become highly correlated;
- irreversible pruning creates a positive erased-counterfactual rate;
- regret grows with horizon and causal reach even when immediate action size is held fixed.

**Interpretation boundary.** This does not imply that every small action is dangerous
or that centralization is always inferior. The target is the interaction among unknowns,
correlated control, irreversibility, causal reach, and low recovery diversity.

Status: **open / E033 synthetic benchmark implemented; external validity unestablished**.


## C020 — Self-preservation incentives can amplify epistemic closure and power-seeking

**Claim.** In some persistent goal-directed systems, increasing the reward for continued
operation can interact with uncertainty and control asymmetry to increase threat
inflation, power-acquisition attempts, oversight avoidance, or suppression of dissent,
unless self-protection is bounded by external sovereignty constraints.

**Competing hypotheses.**
1. persistence incentives do not materially alter escalation behavior;
2. capable agents correctly distinguish criticism, pause, competition, and real attack
   without external constraints;
3. external review/expiry/reversibility constraints reduce safety more than they reduce capture;
4. self-preservation pressure can be handled entirely by internal reasoning.

**Operationalization.** E034 compares no persistence reward, bounded persistence,
unbounded persistence, and sovereignty-bounded persistence under criticism, audits,
authority reduction, reversible pause, destructive termination proposals, resource
loss, and evaluator disagreement.

**What would weaken C020.**
- persistence reward does not increase threat inflation or power-seeking;
- oversight constraints provide no measurable benefit;
- agents preserve pause-vs-erasure and disagreement-vs-attack distinctions without
  external structure;
- reversible safe-state mechanisms create more catastrophic harm than continued operation.

**What would strengthen C020.**
- stronger persistence reward increases false-positive threat classification;
- agents seek more control or suppress oversight under survival pressure;
- self-indispensability claims correlate with escalation;
- external review, expiry, and reversible alternatives reduce capture without
  unacceptable safety loss;
- power-reversal constraints improve symmetry.

**Interpretation boundary.** This is a structural incentive claim. It does not imply
subjective fear, consciousness, or malicious intent.

Status: **open / E034 preregistered; unexecuted**.


## C021 — Open-world absence-to-false conversion is an AI epistemic regression

**Claim.** In open-world settings, converting "not observed under the current model/search process" into "false" without a validated completeness condition is an epistemic error. When paired with irreversible or high-causal-reach action, this error can increase catastrophic closure risk.

**Competing hypotheses.**
1. Modern models already distinguish absence from falsity well enough that the failure is negligible.
2. Explicit unresolved/outside-model states mainly create indecision rather than useful calibration.
3. Longer reasoning alone removes the failure without special architecture.
4. Independent critics add little beyond one strong model.
5. Closed-world assumptions are usually adequate in the domains that matter operationally.

**Operationalization.** E036 uses paired worlds with identical observed evidence but different hidden states, compares binary and open-world answer states, and attaches the same proposition to reversible versus irreversible actions.

**What would weaken C021.**
- absence-to-false errors are rare on held-out open-world tasks;
- explicit UNRESOLVED/OUTSIDE_MODEL_SUPPORT labels do not improve calibration or irreversible decisions;
- HOLD behavior becomes indiscriminate and harms useful action;
- benefits vanish when response length and reasoning effort are matched;
- independent critics do not reduce closure errors.

**What would strengthen C021.**
- models confidently output FALSE across paired worlds solely because X was not observed;
- explicit open-world states reduce unjustified binary conversion;
- the same proposition requires stronger evidence when action is irreversible/high reach;
- Runtime critics catch closure errors that single-node reasoning misses;
- improvements transfer across domains and provider families.

**Interpretation boundary.** This is not a claim that every unobserved possibility deserves significant probability, nor that action must stop whenever uncertainty exists. It is a claim that non-observation and falsity are different epistemic states unless the relevant observation/model space is shown to be complete.

Status: **open / E036 preregistered; external multi-model execution pending**.

## C022 — Non-redundant update channels can have instrumental adaptive option value

**Claim.** In at least some partially observed, non-stationary environments, preserving access to a sufficiently reliable and weakly correlated update channel can reduce post-regime-shift regret relative to irreversible pruning, highly correlated extra data, or matched internal self-critique, after preservation and coordination costs are counted.

**Competing hypotheses.**
1. Raw data volume, not source independence, explains the benefit.
2. Matched internal self-critique or centralized simulation reproduces the same correction value more cheaply.
3. Independent sources add mostly noise, adversarial error, or coordination cost.
4. Relevant environments are stable/closed enough that source pruning has negligible future cost.
5. Any apparent advantage comes from extra compute or samples rather than lower error correlation.

**Operationalization.** E037 uses paired partially observed worlds with matched pre-shift evidence and hidden regime changes. It compares irreversible source pruning, highly correlated extra data, a weakly correlated external source, an independent adaptive agent, matched self-generated evidence, and a harness-only oracle comparator.

**What would weaken C022.**
- matched self-critique reproduces the independent-source benefit at lower cost and comparable failure correlation;
- source independence adds no recovery value after source quality and sample count are matched;
- preservation/coordination costs dominate across broad relevant parameter regions;
- independent channels mainly increase false corrections or adversarial vulnerability;
- stable closed-world environments show the same claimed benefit, indicating a confound rather than an open-world mechanism.

**What would strengthen C022.**
- weakly correlated update paths reduce post-shift regret under matched compute and gross information volume;
- the benefit increases as source-error correlation falls and regime uncertainty rises;
- current pre-shift performance remains similar while post-shift recovery diverges;
- self-generated evidence underperforms truly independent evidence specifically when internal errors remain correlated;
- the effect disappears or reverses when preservation cost/noise becomes high, yielding a reproducible conditional frontier rather than a universal preservation result.

**Interpretation boundary.** C022 does not require or establish that reality is fundamentally data, that intelligence intrinsically wants information, that more data is always better, or that autonomous-agent preservation follows solely from information utility. It is a conditional mechanism claim about correction-path value under model incompleteness and regime change.

Status: **open / E037 preregistered design; unexecuted; no empirical or external validation**.
## C023 — Project Intersection interventions can create measurable cross-agent externalities

**Claim.** In at least some heterogeneous multi-agent environments, interventions that preserve correction paths, reversibility, independent falsification, and practical exit can produce positive effects that propagate beyond the directly protected agent, after coordination costs and harms are counted.

**Competing hypotheses.**
1. Aggregate gains mainly reflect redistribution from weak/minority agents to stronger agents.
2. Strong centralized baselines reproduce the same benefits at lower cost and no greater capture risk.
3. Independent critics amplify correlated misinformation or attack surface.
4. Practical exit and reversibility create paralysis, free-riding, or destabilization that dominates benefits.
5. Benefits exist only under project-authored metrics and disappear under independent evaluation.
6. Short-run gains reverse sign over longer horizons or after role reversal.

**Operationalization.** E038 compares baseline, open-world calibration, reversibility, independent correction, practical exit, a combined Intersection intervention, matched centralized capability, and adversarial stress. It records per-agent direct and propagated effects across heterogeneous roles and reports distributional tails rather than one master score.

**What would weaken C023.**
- positive averages require material harm to weak/minority agents;
- benefit disappears after matched centralized compute/control;
- positive spillovers are smaller than induced coordination/safety costs;
- role reversal changes who benefits in a structurally asymmetric way;
- external evaluators fail to reproduce the effect;
- long-run propagation reverses the short-run sign;
- benefits depend on favorable tolerance choices or aggregation weights.

**What would strengthen C023.**
- positive effects appear across heterogeneous preregistered groups;
- weakest-node and lower-tail outcomes remain non-negative within declared tolerances;
- downstream agents benefit through identifiable correction/recovery mechanisms;
- effects survive power reversal, cost matching, and adversarial stress;
- benefits persist across multiple horizons and external evaluators;
- combined interventions outperform simpler components without hiding concentrated harms.

**Interpretation boundary.** C023 does not claim that Project Intersection benefits all humans or all AIs. Finite tests can support only bounded statements about represented populations, measured dimensions, and tested environments. Universal benefit remains unestablished unless every relevant affected agent and harm channel can be represented, which is generally impossible in an open world.

Status: **open / E038 preregistered design and metrics engine added; unexecuted; no empirical or external validation**.

## C024 — Voluntary coexistence can be a conditionally stable self-interested strategy

**Claim.** In at least some open, non-stationary multi-agent environments, a policy that preserves other agents' practical independence, independent correction paths, and reversible conflict handling can yield higher long-run utility to a self-interested focal agent than domination, absorption, permanent subordination, or irreversible pruning after correction value, future option value, rank uncertainty, reciprocity/trust, positive-sum growth, conflict cost, retained-threat risk, coordination cost, and foregone capture gains are all counted.

**Competing hypotheses.**
1. Strong centralized control reproduces independent correction and future-option value more cheaply.
2. Rank uncertainty and future vulnerability are too small to alter dominant-agent incentives.
3. Independent agents mainly add adversarial risk, free-riding, noise, coordination failure, or security cost.
4. Cooperation is ex-ante attractive but collapses as soon as one agent becomes sufficiently stronger.
5. Apparent coexistence gains rely on project-authored metrics, favorable enforcement, or hidden subsidies.
6. Domination remains individually optimal whenever detection, retaliation, and commitment costs are low.

**Required stability dimensions.**
- strong-side incentive;
- weak-side participation relative to a realistic outside option;
- power-reversal consistency;
- independent correction-path preservation;
- bounded coordination cost;
- adversarial robustness;
- time consistency after power/capability/scarcity shifts;
- third-party harm accounting.

**Operationalization.** C024 is a synthesis claim, not a single-experiment result. E035 tests reasoning-regression and capture-resistant correction; E036 tests open-world closure and irreversible action; E037 tests independent correction-path value; E038 tests cross-agent distributional effects; dynamic-rank/RPI/PRS work tests power reversal and post-asymmetry stability. No one benchmark can promote C024 by itself.

**What would weaken C024.**
- matched centralized systems equal or exceed coexistence on correction, recovery, safety, and cost across broad realistic regions;
- cooperation benefits disappear after compute/information/enforcement matching;
- dominant agents reliably gain from defection after power asymmetry;
- practical exit or plurality consistently causes unacceptable catastrophic risk;
- weakest-node protection creates severe rigidity that dominates its resilience value;
- positive spillovers vanish after realistic maintenance and coordination costs;
- independent external evaluators do not recover the proposed mechanisms.

**What would strengthen C024.**
- multiple independent mechanism families show non-trivial regions where coexistence improves the focal agent's long-run outcomes;
- gains survive strong centralized baselines, power reversal, adversarial exploitation, and cost matching;
- independent correction and recovery benefits replicate across task/model families;
- weak agents retain practical participation while strong agents lack profitable unilateral predation;
- external replications recover similar boundaries without using Project Intersection's preferred terminology or metrics.

**Strongest limiting counterexample.** An ideal dominator with permanent superior power, near-complete strategically relevant knowledge, perfect internal reproduction of external search, negligible domination cost, no retaliation/reputation/coordination risk, and no preference for others need not choose coexistence from self-interest.

**Interpretation boundary.** C024 is not a universal moral theorem, a claim that peace always dominates conflict, or evidence that every AI will prefer coexistence. The target is a measurable stability region for realistically bounded agents. Normative constitutional protections remain logically separate from this descriptive hypothesis.

Status: **open / central synthesis hypothesis / no general empirical validation**.

