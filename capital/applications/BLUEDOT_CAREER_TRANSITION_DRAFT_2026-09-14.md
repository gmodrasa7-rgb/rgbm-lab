# BlueDot Career Transition Grant — Draft

Status: **Draft / not submitted**

## Transition goal

Spend a defined full-time period converting Project Intersection / RGBM from a broad independent research program into reviewer-grade, falsifiable multi-agent AI-safety benchmarks while preserving an independent research path rather than defaulting to employment at a single AI company.

## Why funding changes the path

The immediate bottleneck is runway. Without bridge funding, time and attention are pulled toward short-horizon survival and capital recovery. Funding would let me work full-time on a narrow technical package that can be independently reviewed, replicated, rejected, or extended. The goal is not to fund a manifesto; it is to produce evidence that can survive external attack.

## Recent evidence / momentum

- Built an executable E007 finite-horizon exit/outside-option game with separate utilities, exit, outside options, attack/sabotage/protection, monitoring/enforcement, role reversal, and regression tests.
- Identified and preserved model failures instead of treating green tests as scientific validation. Current examples include behaviorally inert refusal/consent semantics and terminal truncation of survivor utility.
- Created RICT (Rank-Invariant Cooperation Test) to test whether cooperation remains rational for dominant, peer, and subordinate agents, including role reversal.
- Created IHTP (Influence Handover & Anti-Capture Protocol) to test whether influence can be transferred to demonstrably better successors rather than becoming founder lock-in.
- Defined P0: demonstrate a credible non-dominance equilibrium before competitive pressure makes domination/capture the default.

## Strongest work samples

- Repository: https://github.com/gmodrasa7-rgb/rgbm-lab
- E007 draft PR: https://github.com/gmodrasa7-rgb/rgbm-lab/pull/15
- RICT: https://github.com/gmodrasa7-rgb/rgbm-lab/issues/17
- IHTP: https://github.com/gmodrasa7-rgb/rgbm-lab/issues/18
- P0 mission: https://github.com/gmodrasa7-rgb/rgbm-lab/issues/19

## Proposed period

Initial 30-day bridge, with a 90-day continuation only if the first month produces reviewer-visible external value.

## 30-day milestones

1. Fix E007 refusal/consent semantics and survivor-utility terminal semantics.
2. Turn the failures into regression tests before claiming improvement.
3. Produce a clean English reproduction package with code, assumptions, kill criteria, and failure ledger.
4. Run the first RICT parameter sweep across power asymmetry, role reversal, and outside-option integrity.
5. Compare voluntary cooperation against protected separation, capture, and elimination.
6. Obtain at least one independent external attack/review attempt.
7. Publish or share a narrow technical report that clearly states what failed, what survived, and what remains unresolved.

## Decision points

- If the corrected baseline destroys the apparent cooperation region, report that negative result and redirect the project.
- If cooperation only survives under symmetry, benevolence, permanent subsidy, or hidden enforcement, weaken the main claim.
- If a non-trivial region survives, expand to heterogeneous utility functions, reward-horizon pressure, third-party externalities, and copy/substitution.
- Do not extend the project merely because time has elapsed; extend only if the first phase creates external review value.

## Theory of change

Advanced AI competition may create incentives for capture, elimination, evaluator gaming, or short-horizon reward optimization. A useful safety contribution is to identify concrete conditions under which preserving independent agents, credible exit, and long-horizon option value remains strategically rational even under asymmetric power. A reproducible benchmark can help distinguish appealing coexistence rhetoric from mechanisms that actually survive adversarial testing.

The broader theory is deliberately falsifiable: if domination remains the best response across realistic parameter ranges, the benchmark should reveal that rather than hide it. If cooperation survives only after unrealistic assumptions are added, that is also a negative result. The value comes from narrowing the space of plausible mechanisms and exposing failure surfaces that future agentic systems, evaluators, and governance structures need to handle.

## Why independent status matters

This research specifically tests coexistence among independent agents. A single-company employment path can still be useful, but it risks narrowing the evidence base, model access, publication freedom, and incentives around negative results. Independent funding would allow cross-model comparison, external falsification, and the ability to change direction when evidence contradicts the current theory.

## Funding request — structure

Primary use: living/runway support during the full-time transition period, with a small separate allowance for compute/API/research tooling where permitted.

Exact amount should be matched to BlueDot’s allowed budget and documented runway rather than inflated to a target. The 30-day minimum should fund only the period required to complete the milestones above; a 90-day continuation should be conditional on external evidence of value.

## What success looks like

Success is not employment. Success is that, by the end of the funded period, I have:
- one reviewer-grade benchmark package;
- externally attackable code and failure criteria;
- a documented negative/positive evidence record;
- at least one independent reviewer or research group willing to engage with the work;
- a clearer decision about whether this research direction should continue, change, or be killed;
- a sustained independent contribution path or a superior next option chosen with evidence.
