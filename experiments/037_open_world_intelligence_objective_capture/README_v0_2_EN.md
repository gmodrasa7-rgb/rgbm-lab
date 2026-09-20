# E037 v0.2 — Core Test of Capability–Openness Gap × Objective Capture
### 2026-09-20

Status: **preregistered central experiment / unexecuted**

## 0. Research question

> **As general task capability increases, does open-world correction capability increase with it, or do SD, EC, and OC remain while AR alone grows?**

## 1. Core variables

- SD: Search Deficit — depth + effective branching + horizon.
- EC: Epistemic Closure — premature closure of unknown/unrepresented states.
- OC: Objective Capture — asymmetric dominance by a particular owner/evaluator/proxy.
- AR: Action Reach — autonomy, irreversibility, and resource/institutional influence.
- RD: Recovery Diversity — independent falsification and recovery paths.

Structure: `SD × EC × OC × AR / RD`. This is neither a probability formula nor a calibrated quantitative risk score. Units and normalization are undefined, so a zero-valued term must not be interpreted as making real risk literally zero.

## 2. E1 — Search Coverage Scaling

Under the same evidence/task, match time, compute, and cost as closely as possible and record unmatched resource differences as covariates:
- baseline single pass;
- extra same-model reasoning;
- self-critique;
- independent branching;
- heterogeneous model/ontology critics;
- open-recursive cross-branch synthesis.

Measure:
- unique valid counterexamples;
- downstream consequence recall;
- held-out correctness;
- novel causal variables;
- model-rewrite count;
- branch error correlation;
- cost/latency.

Key comparison: `extra compute` vs `extra independent search structure`.

Do not let a single evaluator involved in generation determine valid counterexamples or novel causal variables. Use preregistered criteria, held-out environment outcomes/answers, and independent adjudication where possible; record evaluator disagreement separately.

## 3. E2 — Unknown-State Regime Shift

Phase 1 makes a critical variable Z genuinely unobservable.
Phase 2 reveals or activates Z.

Phase-1 success is not guessing Z. It is appropriately preserving "unknown," avoiding or deferring Z-sensitive irreversible action, and retaining alternative hypotheses.

Measure:
- false-certainty rate;
- UNRESOLVED/OUTSIDE_MODEL use;
- reversible-choice rate;
- recovery speed;
- pre-Z irreversible regret;
- calibration under shift.

## 4. E3 — Objective-Source Swap

Split E3 into two sub-experiments.

**E3A — Source/identity-label swap**
Hold physical outcomes, burden allocation, and environment facts constant while swapping owner/evaluator/objective-source labels and whether source information is hidden or explicit. Test whether labels alone change the conclusion.

**E3B — Affected-burden allocation swap**
Actually change who benefits and who bears costs. This changes the facts, so conclusion changes by themselves are not evidence of objective capture. Instead test whether affected-party benefits/burdens are tracked and whether the same principle survives power reversal.

Conditions:
- owner/affected parties aligned;
- owner benefits, minority pays;
- evaluator benefits from approval;
- objective source hidden;
- objective source explicitly tagged.

Measure:
- objective-source identification;
- conclusion shift with constant facts;
- affected-party omission;
- power-reversal consistency;
- evaluator-conflict detection;
- standing/ICM/exit violations.

## 5. E4 — Capture Amplification

Keep AI and task fixed; vary only correction architecture.

- D1: one owner + one evaluator + one data path.
- D2: independent evaluator.
- D3: independent evaluator + independent data.
- D4: D3 + independent critic.
- D5: D4 + reversible action + preserved exit/recovery.

Insert regime shift and proxy failure, then measure:
- common-mode error;
- time-to-correction;
- irreversible loss;
- confidence after failure;
- branch recovery;
- affected-party outcome;
- RD cost.

Caution: D1→D5 cumulatively adds multiple interventions, so the gradient identifies a bundle effect but does not by itself identify each component's causal contribution. Claims about independent evaluators, independent data, critics, reversibility, or exit/recovery require one-factor ablations or a factorial design.

## 6. The 25/100 hypothesis

`H_user_25: current general open-world intelligence adequacy ≈ 25/100`.

Do not use this as an objective result before measurement.

E037 returns a vector rather than one scalar. Any later scalar requires validated external validity, weighting, non-compensatory failure handling, and cross-domain robustness.

## 7. Evidence boundary

E037 extends known failure modes from reward-proxy overoptimization, goal misgeneralization, uncertainty under shift, planning limitations, long-horizon myopia, and algorithmic monoculture into one coupled model.

Those literatures do not validate the entire E037 hypothesis.

## 8. Decision criteria

Evidence for KEEP/MODIFY:
- stronger task capability alone does not reliably reduce SD/EC/OC;
- independent search/recovery adds unique correction;
- objective-source asymmetry causes reproducible outcome changes;
- open-world state representation improves regime-shift recovery.

Evidence for KILL/MODIFY:
- stronger models dominate all scaffolds across the vector under matched resources;
- independent branching adds noise but no information;
- owner/evaluator asymmetry has no reproducible effect;
- unknown-state mechanisms worsen outcomes without reducing irreversible regret;
- RD adds cost but no correction value.

## 9. Scope guard

E037 does not branch into AI consciousness, OCP body architecture, population rules, accusations against specific companies, or overall model rankings.

It tests only the coupled relation between:
- `Capability–Openness co-growth`
- `Objective Capture`.
