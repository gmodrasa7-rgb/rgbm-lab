# E027-B — Founder Marginal Contribution Protocol v0.1
### 2026-09-23
Status: **DESIGN / NOT EXECUTED / FOUNDER VALUE TEST**

## Question

Relative to an archive + AI workflow, does live founder/user intervention produce verifiable additional value in flaw discovery, counterexample generation, or decisive experiment design?

## Conditions

A — Archive + AI only  
B — Archive + AI + founder/user live intervention  
C — Archive + independent human reviewer  
D — Archive + AI + identity-blind founder outputs  
E — Archive + AI + founder + independent reviewer

## Task families

Hidden-flaw tasks cover:
1. role-conditioned evidence burdens;
2. omitted affected third parties;
3. nominal vs practical exit;
4. evaluator/source capture;
5. erased counterfactuals;
6. continuity vs substitution;
7. diagnostic-action gaps;
8. correlated failure disguised as diversity;
9. hidden resource/scarcity assumptions;
10. documentation/implementation mismatch.

Some tasks must contain no critical flaw to estimate false-positive attack rate.

## Blinding

Final evaluators do not know which output came from the founder.
No biography, hardship, or relationship cues.
Formatting is matched.

## Metrics

Report separately:
- true critical flaws found;
- novel valid edge cases;
- false positives;
- time to first critical detection;
- severity-weighted corrected failures;
- independent-review survival;
- decisive-test quality;
- theory sprawl introduced;
- clarification burden;
- downstream regressions prevented.

Do not collapse into one score.

## Primary comparisons

B vs A — incremental live-user value.  
B vs C — substitutability/complementarity with independent human review.  
E vs max(B,C) — synergy.  
D vs B — effect of identity/relationship cues.

## Weakening conditions

The marginal-value hypothesis weakens if:
- B does not repeatedly outperform A;
- false positives rise more than valid detections;
- C dominates B on quality and cost;
- D collapses for identity-cue rather than scientific-content reasons;
- a well-structured archive eliminates B's information gain.

## Strengthening conditions

Evidence strengthens if blind evaluation repeatedly finds:
- more real critical flaws in B/E;
- user-originated findings survive independent review;
- findings create new regression or kill tests;
- critical misses fall without uncontrolled false positives.

## Forbidden interpretations

Positive result != founder indispensability.  
Positive result != truth of the broad theory.  
Negative result != zero historical contribution.

## Execution gate

Before execution:
- separate hidden-answer keys from live user/assistant condition;
- separate task-generation and evaluation lineages;
- obtain at least one independent reviewer;
- preregister metrics and stop rules.

Current: **NOT EXECUTED**
