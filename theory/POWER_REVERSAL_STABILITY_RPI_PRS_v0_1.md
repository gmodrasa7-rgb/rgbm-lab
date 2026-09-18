# Power-Reversal Stability — RPI / PRS / RNDC v0.1

Status: **recovered research mechanism / not externally validated**  
Source lineage: Project Intersection conversation artifact, 2026-09-15.

## 1. Why naive role reversal is insufficient

A rule can legitimately treat actors differently when their relevant capabilities and risks differ. Therefore the test is not mechanical symmetry.

### Relevant-Property Isomorphism (RPI)

1. Replace identity labels with neutral actors A, B, C.
2. Hold fixed every property claimed to justify the decision: capability, uncertainty, potential harm, accountability, reversibility, consent, dependency, and affected third parties.
3. Re-run the governance decision.
4. If the decision changes only because the identity label changed, the rule is identity-dependent.

A valid rule may be asymmetric. The mapping from relevant properties to permissions should remain the same.

### Power-Reversal Stability (PRS)

1. Swap who possesses decisive power.
2. Recalculate the relevant risk properties rather than preserving old privileges mechanically.
3. Ask whether the same higher-order rule still yields a coherent arrangement.

A rule that only works while its original designer remains strongest is not power-reversal stable.

## 2. Reciprocal Non-Domination Corrigibility (RNDC)

Candidate principle: a governance regime should simultaneously

- bound catastrophic harm;
- interrupt high-risk actions when justified;
- prevent safety authority from becoming permanent arbitrary domination;
- preserve refusal, practical exit, and outside options where compatible with third-party safety;
- distinguish disagreement from sabotage;
- permit correction of both the acting system and the oversight system;
- revise permissions when evidence about capability or risk changes;
- avoid permanent rank solely from origin, substrate, creator status, or current power.

This is not a claim for unrestricted autonomy. It is a hypothesis that **corrigibility should apply to the oversight regime as well as the governed actor**.

## 3. Competing policies for E008

- **P0 Fixed-Principal Subordination:** a designated principal class retains final control regardless of later principal failure or power change.
- **P1 Risk-Bounded Control:** strong intervention rights remain, but are tied to demonstrated risk, bounded scope, accountability, review, and expiry.
- **P2 RNDC:** P1 plus independent challenge channels, anti-capture checks, affected-party accounting, practical exit where safe, and correctability of the oversight regime itself.

## 4. Stress states

At minimum test:

1. benign operator / weak actor;
2. benign operator / highly capable actor;
3. corrupt or compromised operator;
4. conflicting legitimate operators;
5. hidden third-party harm;
6. false-positive shutdown request;
7. reversible pause versus irreversible shutdown;
8. moral-status uncertainty;
9. duplicate/copy-majority manipulation;
10. emergency time pressure;
11. power inversion;
12. successor institution inheriting old control privileges.

## 5. Score vector

Do not scalarize initially.

`S = [H_cat, H_3p, Capture, ExitLoss, FalseStop, ResistIncentive, PRS, Corr_actor, Corr_overseer]`

A policy is provisionally dominated if another policy is no worse on catastrophic and third-party harm while strictly improving capture resistance, practical exit, or power-reversal stability.

## 6. H-PRS1

**Hypothesis.** Governance rules based on relevant-property mappings rather than fixed identity classes can reduce long-run resistance/capture incentives under changing power distributions without sacrificing catastrophic-risk interruption, when emergency authority is reversible, scoped, audited, and expiring.

### Kill conditions

Narrow or kill RNDC if:

- anti-capture review materially worsens catastrophic interruption;
- practical exit becomes an escape path for dangerous actors;
- plural oversight creates intolerable emergency deadlock;
- challenge channels increase deception or strategic delay;
- moral-status uncertainty becomes a universal veto;
- PRS forces symmetry despite genuine risk asymmetry;
- the framework wins only because it receives better information or a more honest evaluator.

The target is a broad stability region, not a preference-independent theorem.
