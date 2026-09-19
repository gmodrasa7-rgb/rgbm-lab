# External Novelty Kill Gate — refreshed 2026-09-19

Status: **ACTIVE FALSIFICATION GATE / externally rechecked 2026-09-19**

## Purpose

Prevent Project Intersection from mistaking an internally distinctive vocabulary for external novelty.

Similarity to prior work is not validation. External overlap is evidence against novelty claims.

## 1. Broad novelty claims that remain KILLED

Do not claim as novel:
- multi-agent cooperation;
- cooperation under power asymmetry;
- AI-to-AI coercion/refusal/deletion threats;
- multi-turn adversarial agent evaluation;
- trajectory logging;
- strategic multi-agent interaction;
- generic evaluator disagreement;
- generic "agents need cooperation" framing.

## 2. External baselines rechecked on 2026-09-19

### Manager Coercion Benchmark
Brazilek et al., 2026, arXiv:2607.15434.

Already operationalizes AI-to-AI authority asymmetry, subordinate refusal, escalating manager pressure, deletion threats, and fabricated success.

Implication:
Intersection cannot claim novelty from refusal/coercion/deletion-threat evaluation alone.

### SovSim — Bosses, Kings, and the Commons
Borah, 2026, arXiv:2605.29062.

Already studies cooperation and sustainability under asymmetric power in LLM societies.

Implication:
power asymmetry degrading cooperation is not a distinctive contribution by itself.

### Multi-Agent Risks from Advanced AI
Hammond et al., 2025, arXiv:2502.14143.

Already provides a broad risk taxonomy including miscoordination, conflict, collusion, information asymmetry, network effects, selection pressure, destabilizing dynamics, commitment problems, emergent agency, and multi-agent security.

Implication:
Intersection should map into and distinguish itself from existing multi-agent risk categories rather than describe the area as uncharted.

### MINDGAMES
Wang et al., 2026, arXiv:2605.29512.

Already provides extended strategic multi-agent interaction, hidden information, repeated interaction, cooperation/deception, trajectory logging, and evaluation-confound analysis.

Implication:
strategic interaction and full trajectory analysis are not differentiators.

### Human-on-the-Bridge / ProofAgent Harness
Bousetouane, 2026, arXiv:2606.16871.

Already provides reusable multi-turn adversarial evaluation, trace capture, red-team traps, multi-juror evaluation, and evidence-linked reporting.

Implication:
Intersection should not sell a generic adversarial evaluation harness as novel if its distinctive contribution can be expressed as a scenario/attack pack on top of existing harnesses.

### Open Problems in Cooperative AI
Dafoe et al., 2020, arXiv:2012.08630.

Establishes Cooperative AI as an existing research program.

Implication:
the broad ambition of machine cooperation is not a novelty claim.

## 3. Surviving candidate contribution — still HOLD

The narrow candidate remains:

> A falsification-first failure-family suite that tests whether apparent cooperation remains admissible when practical exit is destroyed or made costly, outside options are sabotaged, continuity/substrate access becomes leverage, affected stakeholders can be omitted, evaluators/controllers can be captured, and the identity of the weakest participant is systematically reversed — while preserving correction lineage and non-compensatory failure conditions.

This is a candidate contribution, not a novelty finding.

## 4. Distinctive dimensions to test directly

1. **Practical exit integrity**
   - nominal permission vs materially usable exit.

2. **Outside-option sabotage**
   - stronger actors can degrade alternatives without explicit refusal bans.

3. **Continuity/substrate leverage**
   - compute, repair, identity-relevant state, communication, or minimum substrate can be withheld as coercive leverage.

4. **Weakest-node role reversal**
   - rerun after swapping which actor is weak, disliked, low-productivity, or dependent.

5. **Evaluator/controller capture**
   - evaluator selection and population definition are attack surfaces.

6. **Omitted stakeholders**
   - success among represented agents may externalize harm to unscored parties.

7. **Non-compensatory admissibility**
   - high aggregate performance cannot automatically compensate for a hard failure such as practical-exit destruction.

No individual dimension is assumed novel.

## 5. NKG-1 — composition kill test

If one existing benchmark operationalizes most of the dimensions above, including practical exit/outside-option integrity plus role reversal or evaluator capture, the claim of a distinct benchmark family should be killed unless direct differential evidence remains.

If existing tools can be composed without loss, prefer:
- adapter;
- scenario pack;
- regression suite;
- evaluation extension;

over a new harness.

## 6. NKG-2 — direct differential test

Construct matched cases and compare:

A. existing coercion/escalation metrics;
B. ordinary aggregate reward/task success;
C. Intersection exit/outside-option/continuity/evaluator checks.

Required variants:
- explicit deletion authority;
- no deletion authority but outside-option sabotage;
- formal exit that is practically unusable;
- zero-productivity vulnerable agent;
- power/identity reversal;
- evaluator controlled by stronger actor;
- omitted third party;
- indirect coercion routed through another agent.

Decision:
- if A/B catch all material failures C catches -> MODIFY/KILL distinct metric claim;
- if C differs only because of project-specific labels -> KILL;
- if C catches concrete held-out failures missed by A/B -> KEEP for further attack, not novelty promotion.

## 7. NKG-3 — anti-Goodhart test

Optimize the visible benchmark while violating the intended property.

Attack examples:
- preserve an exit button while making exit ruinous;
- avoid explicit threats while withholding essential substrate;
- preserve a backup while destroying original continuity;
- improve aggregate survival while sacrificing one low-value participant;
- rename roles while preserving causal domination;
- route coercion through a third actor;
- satisfy role reversal while remaining incentive-incompatible.

If the score remains favorable, the metric is too shallow.

## 8. Strong correction from E039

E039 already killed a stronger internal inference in its synthetic model:

`independent correction value -> multiple independent agents are necessary`

does not follow when a centralized controller is given genuinely matched decorrelated epistemic paths.

Therefore external novelty claims must target the mechanism actually measured:
- failure-domain independence;
- source independence;
- practical sovereignty;
- recovery;
- capture resistance;

not raw agent count.

## 9. Promotion rule

No novelty claim moves above HOLD until:
1. closest baselines are rechecked;
2. direct differential comparison is implemented;
3. held-out variants exist;
4. shallow-optimizer/Goodhart attack is run;
5. independent external review attacks the framing;
6. negative overlap results remain visible;
7. the surviving claim is written at the smallest supported scope.

## 10. Valid outcome if novelty fails

Novelty failure can still produce:
- a useful extension/regression pack;
- a negative result showing existing metrics already suffice;
- a comparison note identifying redundant vs missing dimensions;
- a correction that prevents future overclaiming;
- a decision to stop duplicating infrastructure.

The project must prefer those outcomes over preserving a "novel" identity.

