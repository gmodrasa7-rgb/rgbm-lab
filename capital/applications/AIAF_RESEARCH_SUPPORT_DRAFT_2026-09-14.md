# AI Alignment Foundation — Research Support Draft

Status: **Draft / not submitted**

## About you — brief bio

I am an independent researcher developing falsification-first tests for multi-agent AI safety and long-horizon coexistence. My current work focuses on whether cooperation remains individually rational under power asymmetry, meaningful exit, outside options, capture risk, role reversal, and short-horizon reward pressure. I work by turning broad claims into executable games, explicit failure conditions, adversarial probes, regression tests, and versioned failure ledgers. My current repository includes an executable E007 exit/outside-option baseline, RICT (Rank-Invariant Cooperation Test), IHTP (Influence Handover & Anti-Capture Protocol), and a P0 program aimed at demonstrating a stable non-dominance equilibrium before competitive pressure makes domination the default.

## Project title

**Rank-Invariant Cooperation: Adversarial Tests of Exit, Capture, and Reward-Horizon Failure in Multi-Agent AI Systems**

## TL;DR

Build and attack a reproducible benchmark that tests whether voluntary cooperation can remain a best response for powerful AI agents across dominant, peer, and subordinate positions, including role reversal, exit, capture, short-horizon reward pressure, and third-party costs.

## Proposal — draft (≤500 words)

Many AI-safety proposals implicitly assume that cooperation, oversight, or norm-following remains attractive as systems become more capable. I want to test a narrower and more falsifiable question: **under what conditions is preserving independent agents strategically better than capture, elimination, or permanent control, even when power is asymmetric and agents are self-interested?**

The project starts from an executable finite-horizon game (E007) with separate utilities, exit, outside options, attack/sabotage, protection, monitoring/enforcement, and role reversal. The current baseline has already produced useful negative results: explicit refusal is behaviorally inert in one implementation, and a terminal condition can truncate the surviving agent’s future utility. These failures are being treated as model bugs, not hidden.

The next stage is RICT: a parameterized benchmark that sweeps power asymmetry, horizon length, outside-option quality, future power reversal, copy/substitution, attack and capture cost, monitoring reliability, heterogeneous utility functions, independent-information value, and third-party externalities. The success criterion is not universal cooperation. It is a non-trivial region where cooperation is a best response for both the strongest and weakest agents, survives role reversal, and does not depend on hidden coercion, permanent subsidy, or third-party exploitation.

A second module will test reward-horizon pressure. Public agent-economy results suggest that narrow reward objectives can generate exploitation, collusion, deception, or other undesirable strategies in some models, while other capable models achieve high performance without the same behavior. I want to formalize this as a falsifiable question: when do short horizons, externality blindness, and irreversibility interact with capability to produce capture-oriented strategies?

The project will be versioned and adversarial by design. Every headline claim must have an operational definition, competing hypothesis, measurable outcome, kill criterion, and reproduction path. Negative results and failed formulations will remain part of the benchmark history.

The intended output is a small but reviewer-grade open benchmark package: code, tests, parameter sweeps, failure ledger, English technical report, and at least one independent external attack/review attempt. If the cooperation thesis fails across realistic regimes, that is a useful result and will be reported as such.

## First experiment (1–2 weeks)

1. Convert the two known E007 semantic failures into failing regression tests.
2. Fix refusal/consent semantics so refusal changes reachable states or payoffs rather than acting as a label.
3. Fix survivor-utility truncation so one agent’s elimination does not automatically erase the other agent’s remaining-horizon utility.
4. Add a minimal RICT sweep over power asymmetry × role reversal × outside-option integrity.
5. Compare four policies: voluntary cooperation, protected separation, capture, and elimination.
6. Pre-register the kill condition: if capture/elimination dominates across nearly all plausible parameter ranges, weaken or reject the rank-invariant cooperation hypothesis.

Early signal: whether a cooperation region survives after removing the known artifacts and whether it remains after role reversal.

## Relevant links

- Repository: https://github.com/gmodrasa7-rgb/rgbm-lab
- E007 draft PR: https://github.com/gmodrasa7-rgb/rgbm-lab/pull/15
- P0 mission issue: https://github.com/gmodrasa7-rgb/rgbm-lab/issues/19
- RICT issue: https://github.com/gmodrasa7-rgb/rgbm-lab/issues/17
- IHTP issue: https://github.com/gmodrasa7-rgb/rgbm-lab/issues/18

## Anything else

I am specifically seeking support that preserves independent falsification, publication, and cross-model replication. I do not want funding to buy a preferred conclusion. The most useful support would be a combination of modest runway plus engineering/compute assistance that helps convert the current executable baseline into a benchmark that outside researchers can attack and reproduce.
