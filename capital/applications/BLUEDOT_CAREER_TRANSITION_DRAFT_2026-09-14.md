# BlueDot Career Transition Grant — Ready-to-paste draft

Status: **Ready / not yet submitted through the BlueDot application form**

## Transition goal

Spend a defined full-time period converting Project Intersection / RGBM from a broad independent research program into reviewer-grade, falsifiable multi-agent AI-safety benchmarks while preserving an independent research path rather than defaulting to employment at a single AI company.

## Why funding changes the path

The immediate bottleneck is runway. Without bridge funding, time and attention are being pulled toward short-horizon survival and capital preservation. Funding would let me work full-time on a narrow technical package that can be independently reviewed, replicated, rejected, or extended. The goal is not to fund a manifesto; it is to produce evidence that can survive external attack.

This is now time-sensitive: continuity pressure is materially reducing available research time and decision quality. A grant would convert that pressure into a bounded transition period with explicit milestones and stop/pivot criteria.

## Recent evidence / momentum

- Built an executable E007 finite-horizon exit/outside-option game with separate utilities, explicit exit, refusal/re-consent, outside-option sabotage, protection, monitoring/enforcement, role reversal, and regression tests.
- Fixed two earlier semantic/model defects rather than hiding them: KF-007 (`REFUSE` behaviorally inert) and KF-008 (survivor utility truncated after the other agent reached zero resources).
- Implemented a second timing model where a leader attack executes before the follower's same-period response, plus an explicit surprise-attack stress state.
- Re-audited the timing sweep and found/fixed a role-reversal bug: the earlier B-leader half varied the wrong target exit coordinate.
- Corrected 72-case timing audit: 31/72 (43.1%) changed history and/or classification between exit-priority and execute-first timing; 17/72 (23.6%) changed outcome classification. This is synthetic-model sensitivity, not a real-world attack probability.
- CI currently runs 214 regression tests plus the corrected timing-sensitivity gate.
- Created RICT (Rank-Invariant Cooperation Test) to test whether cooperation remains rational for dominant, peer, and subordinate agents under role reversal.
- Created IHTP (Influence Handover & Anti-Capture Protocol) to test whether influence can be transferred to demonstrably better successors rather than becoming founder lock-in.
- Defined P0: demonstrate a credible non-dominance equilibrium before competitive pressure makes domination/capture the default.

## Strongest work samples

- Repository: https://github.com/gmodrasa7-rgb/rgbm-lab
- E007 issue / promotion criteria: https://github.com/gmodrasa7-rgb/rgbm-lab/issues/8
- E007 timing robustness re-audit: https://github.com/gmodrasa7-rgb/rgbm-lab/pull/28
- RICT: https://github.com/gmodrasa7-rgb/rgbm-lab/issues/17
- IHTP: https://github.com/gmodrasa7-rgb/rgbm-lab/issues/18
- P0 mission: https://github.com/gmodrasa7-rgb/rgbm-lab/issues/19

## Proposed period

Initial 30-day bridge, with a 60–90 day continuation only if the first month produces reviewer-visible external value.

## 30-day milestones

1. Add stochastic detection / delayed enforcement (KF-003).
2. Enumerate tied best-response sets so cooperation cannot be a deterministic tie-break artifact (KF-004).
3. Add state-conditional participation constraints at every reachable decision state (KF-005).
4. Add copy/substitution baseline (KF-006).
5. Produce a clean English reproduction package with code, assumptions, kill criteria, and failure ledger.
6. Run the first RICT parameter sweep across power asymmetry, role reversal, outside-option integrity, and timing.
7. Obtain at least one independent external attack/review attempt.
8. Publish a narrow technical report stating what failed, what survived, and what remains unresolved.

## Decision points

- If cooperation disappears once stochastic enforcement, dynamic participation, tie-set robustness, or copy/substitution are added, report that negative result and weaken/redirect the thesis.
- If cooperation only survives under symmetry, benevolence, permanent subsidy, or hidden coercion, treat that as failure for rank-invariant coexistence.
- Extend beyond 30 days only if the first phase creates reviewer-visible external value or a credible independent replication path.

## Theory of change

Advanced AI competition may create incentives for capture, elimination, evaluator gaming, or short-horizon reward optimization. A useful safety contribution is to identify concrete conditions under which preserving independent agents, credible exit, and long-horizon option value remains strategically rational even under asymmetric power. A reproducible benchmark can help distinguish appealing coexistence rhetoric from mechanisms that actually survive adversarial testing.

The broader theory is deliberately falsifiable. If domination remains the best response across realistic parameter ranges, the benchmark should reveal that rather than hide it. If cooperation survives only after unrealistic assumptions are added, that is also a useful negative result.

## Why independent status matters

This research specifically tests coexistence among independent agents. Independent funding allows cross-model comparison, external falsification, publication of negative results, and the ability to change direction when evidence contradicts the current theory. I am seeking support, not conclusion control.

## Funding request — structure

Primary use: personal runway for a full-time transition period, with a small separate allowance for compute/API/research tooling where permitted.

The request should be the minimum amount that makes 30 days of uninterrupted full-time work feasible. Any longer continuation should be conditional on milestone evidence rather than automatic.

## What success looks like

By the end of the funded period:
- one reviewer-grade benchmark package;
- externally attackable code and failure criteria;
- a documented correction/negative-result record;
- at least one independent reviewer or research group willing to engage;
- a clear continue / pivot / kill decision;
- a sustained independent contribution path or a demonstrably superior next option.
