# Arcadia reviewer-safe proof package

Status: internal preparation only. This is the minimum technical story to expose; unrelated private RGBM work stays private.

## 1. Research behavior demonstrated

The strongest evidence is not a positive coexistence result. It is a sequence of self-falsification steps that repeatedly weakened the claim.

### Step A — execution/survival audit

`experiments/004_execution_and_survival_audit/README.md` separated incentive compatibility from execution and survivability.

It showed concrete cases where an earlier incentive-style condition could pass while a new failure test rejected the case, including:

- first-loss increase causing negative survival-resource margin;
- long enforcement delay causing negative margin;
- survival-floor resource capture;
- damaging an outside option before offering a deal;
- false-accusation resource loss;
- copying output without preserving the original participant's continuity.

The audit explicitly states that these tests are finite-range failure detectors, not a proof of real freedom or survival.

### Step B — E007 explicit game

PR #9 introduced an exact finite-horizon toy game with:

- explicit cooperate / wait / refuse / exit / attack / sabotage / capture actions;
- separate utilities for A and B;
- destructible practical exit;
- first-strike elimination;
- backward induction;
- both A-first and B-first commitment/observation orders;
- strict separation of voluntary cooperation, aggressive survival, and elimination.

### Step C — timing self-audit

The first E007 implementation allowed same-period capture to retroactively reduce enforcement on a same-period attack. This was corrected so a newly selected capture affects only the next state. A regression check guards the timing rule.

### Step D — protected-separation self-audit

A later audit found that cumulative finite-horizon utility was compared against a fixed outside-option scalar and a successful exit could receive overlapping value from both an outside-option lump sum and terminal survival.

The corrected variant `e007_protected_separation.py` generates a horizon-matched protected-separation value on the same utility scale:

```text
V_sep_i(t) = remaining_periods * survival_flow_i
             + terminal_survival_i
             - exit_cost_i
```

Under the default parameters the immediate protected-separation baseline is 1.8 for each actor.

The same 48 toy order-specific cells changed as follows:

| accounting | voluntary cooperation | survival with aggression | elimination |
|---|---:|---:|---:|
| first E007 | 20 | 16 | 12 |
| protected separation | 16 | 16 | 16 |

These are grid counts, not empirical probabilities.

The weaker result is the point: the original numerical split was not robust, so the claim was narrowed rather than rescued.

## 2. What I can defend

- I can turn broad concepts into executable toy environments.
- I can identify structural assumptions that make a result look stronger than it is.
- I preserve negative updates and regression-test discovered bugs.
- I distinguish toy-grid outcomes from empirical probabilities.
- I can state which assumptions still prevent a frontier-relevant claim.

## 3. What I cannot yet defend

- that E007 predicts real AI behavior;
- that voluntary coexistence is universally rational;
- that a 16/16/16 or 20/16/12 grid split is a real-world frequency;
- that expected enforcement penalties are an adequate model of detection and sanctions;
- that one hostile tie-break gives the full equilibrium set;
- that attack-before-exit is the uniquely correct timing convention;
- that this private toy environment is already a frontier-model benchmark.

## 4. Next falsification milestones

1. enumerate tied best-response/equilibrium continuations or report set-valued frontiers;
2. replace expected penalties with explicit stochastic detection/enforcement state transitions;
3. compare attack-before-exit with alternative timing;
4. add simultaneous or hidden-action selection;
5. only after these survive, wrap selected scenarios around learned LLM/RL agents.

## 5. Short reviewer pitch

I am interested in evaluation methods that make apparently cooperative behavior fail visibly when it depends on coercion, destroyed exit options, first-strike vulnerability, or captured enforcement. My current work is deliberately small and has already failed several of its own assumptions. I use those failures to narrow the construct and add regression tests. I want to learn whether this falsification-first workflow can be transferred from toy games to strong empirical alignment evaluations—or whether stronger experiments should kill the idea entirely.

## 6. Safe sharing scope

Reviewer-facing material should contain only:

- this proof package;
- the E004 audit excerpt needed to show prior failure discovery;
- E007 corrected code and audit;
- one compact result table;
- a minimal run command;
- an explicit AI-assistance disclosure.

Do not include personal financial data, stock work, long-horizon consciousness/organic-body speculation, or unrelated private branches.
