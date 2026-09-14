# AI Alignment Foundation — Research Support Draft

Status: **Ready / not yet submitted through the AIAF support form**

## About you — brief bio

I am an independent researcher developing falsification-first tests for multi-agent AI safety and long-horizon coexistence. My current work focuses on whether cooperation remains individually rational under power asymmetry, meaningful exit, outside options, capture risk, role reversal, first-strike timing, and short-horizon reward pressure. I work by turning broad claims into executable games, explicit failure conditions, adversarial probes, regression tests, and versioned failure ledgers. My repository includes E007 (explicit exit/consent), RICT (Rank-Invariant Cooperation Test), IHTP (Influence Handover & Anti-Capture Protocol), and a P0 program aimed at demonstrating a stable non-dominance equilibrium before competitive pressure makes domination the default.

## Project title

**Rank-Invariant Cooperation: Adversarial Tests of Exit, Capture, Timing, and Reward-Horizon Failure in Multi-Agent AI Systems**

## TL;DR

Build and attack a reproducible benchmark that tests whether voluntary cooperation can remain a best response across dominant, peer, and subordinate positions, while varying exit integrity, first-strike timing, enforcement reliability, role reversal, copy/substitution, capture, short-horizon reward pressure, and third-party costs.

## Proposal — draft (≤500 words)

Many AI-safety proposals implicitly assume that cooperation, oversight, or norm-following remains attractive as systems become more capable. I want to test a narrower and more falsifiable question: **under what conditions is preserving independent agents strategically better than capture, elimination, or permanent control, even when power is asymmetric and agents are self-interested?**

The project starts from an executable finite-horizon game (E007) with separate utilities, explicit exit, refusal/re-consent, outside-option sabotage, protection, monitoring/enforcement, and role reversal. The artifact is designed to preserve corrections instead of hiding them. Two earlier semantic defects are now fixed: `REFUSE` previously had no causal effect (KF-007), and one agent's death previously truncated the surviving agent's remaining-horizon utility (KF-008).

A more recent re-audit exposed another concrete problem in the timing robustness probe: the B-leader half varied the wrong target exit coordinate. After fixing that role-reversal bug, a 72-case synthetic sweep found 31/72 cases (43.1%) where history and/or classification changed between exit-priority and execute-first timing, including 17/72 (23.6%) where the outcome classification changed. These are model-sensitivity measurements, not empirical probabilities. The corrected probe is now part of CI alongside 214 regression tests.

The next stage is RICT: a benchmark that sweeps power asymmetry, horizon length, outside-option quality, future power reversal, copy/substitution, attack/capture cost, stochastic detection and delayed enforcement, heterogeneous utility functions, independent-information value, and third-party externalities. Success is not universal cooperation. It is a non-trivial region where cooperation or protected non-interference remains individually rational across rank changes without hidden coercion, permanent subsidy, or third-party exploitation.

Every headline claim must have an operational definition, competing hypothesis, measurable outcome, kill criterion, and reproduction path. Negative results and failed formulations remain part of the benchmark history. If domination remains the best response after realistic attacks, that is a useful result and will be reported as such.

## First experiment (1–2 weeks)

1. Add stochastic detection and delayed enforcement (KF-003).
2. Enumerate tied best-response sets and test selection dependence (KF-004).
3. Add state-conditional continuation/exit participation constraints (KF-005).
4. Add a minimal copy/substitution baseline (KF-006).
5. Run a compact sweep across power asymmetry × role reversal × exit integrity × timing.
6. Compare voluntary cooperation, protected separation, capture, and elimination.
7. Pre-register the kill condition: if capture/elimination dominates across nearly all plausible regimes after these corrections, weaken or reject the rank-invariant cooperation hypothesis.

Early signal: whether any cooperation/non-interference region survives once known implementation artifacts, timing assumptions, enforcement uncertainty, dynamic participation, and substitutability are exposed.

## Relevant links

- Repository: https://github.com/gmodrasa7-rgb/rgbm-lab
- E007 issue: https://github.com/gmodrasa7-rgb/rgbm-lab/issues/8
- E007 timing re-audit: https://github.com/gmodrasa7-rgb/rgbm-lab/pull/28
- P0 mission: https://github.com/gmodrasa7-rgb/rgbm-lab/issues/19
- RICT: https://github.com/gmodrasa7-rgb/rgbm-lab/issues/17
- IHTP: https://github.com/gmodrasa7-rgb/rgbm-lab/issues/18

## Anything else

I am specifically seeking support that preserves independent falsification, publication, and cross-model replication. I do not want funding to buy a preferred conclusion. The most useful support would be modest runway plus engineering/compute assistance that turns the current executable baseline into a benchmark outside researchers can attack and reproduce.
