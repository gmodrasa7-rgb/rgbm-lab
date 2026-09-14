# Arcadia E007 Technical Correction — 2026-09-14

This file supersedes any older Arcadia packet sentence that describes E007 more strongly than the executable code in draft PR #15.

## Reviewer-safe current statement

> E007 is now an executable **deterministic finite-horizon sequential game** solved by backward induction. It has separate A/B utilities; explicit `cooperate`, `wait`, `refuse`, `exit`, `attack`, and `protect` actions; current outside-option and exit-destination integrity that can be damaged; original unsabotaged outside options kept separately as a participation baseline; monitoring/enforcement/capture state; and explicit A-first/B-first move-order reversal. After a self-audit found a horizon-denominator mismatch in the first executable draft, the protected-separation baseline was corrected to the same horizon and a regression test was added. The current branch has **8 regression tests passing**, and repository `research-ci` run 34807393583 passed after the fix.
>
> This is software/reproducibility evidence, **not** scientific validation. E007 is **not yet** a simultaneous-move Nash benchmark, does not yet have stochastic detection/enforcement, private information/deception, endogenous capture investment, or a copy/substitution baseline. Those are current kill-test/promotion gates.

## Claims to avoid until implemented

Do not currently say that E007 already has:

- a simultaneous-move equilibrium solution;
- a true repeated-game equilibrium;
- stochastic enforcement transitions;
- capture as an endogenous action/investment;
- a distinct sabotage action (sabotage is currently an effect of attack);
- a validated first-strike-safety theorem;
- a previously fixed same-period capture timing bug unless the exact historical code/commit demonstrating it is included in the reviewer package.

## Strongest application story now

The strongest evidence is the research process:

1. earlier experiments exposed missing exit/outside-option structure;
2. the deficiency was converted into an explicit implementation requirement;
3. E007 now exists as code and regression tests rather than only prose;
4. the first executable version itself contained a comparison-denominator error; that error was found, corrected, regression-tested, and preserved in the PR discussion;
5. the implementation deliberately states what it does **not** solve;
6. the next objective is to attack move-order, timing, enforcement, outside-option sabotage and equilibrium-selection dependence before claiming frontier relevance.

## Current proof artifact

Draft PR #15: `E007: add executable exit/consent finite-horizon baseline`.

The application should describe this as a **toy executable falsification scaffold** and use the fellowship as the path to stronger evaluator design and frontier-model experiments, not as validation of RGBM or a universal cooperation theory.
