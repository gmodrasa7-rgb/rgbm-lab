# E037 — Adaptive Information Reserve under Regime Shift

Status: **preregistered design / unexecuted**
Date: 2026-09-18

## Question

When total compute and gross information volume are approximately matched, does preserving weakly correlated update channels improve recovery after hidden regime shifts relative to correlated data, self-generated evidence, or irreversible source pruning?

## Target claim

C022 — Preserving non-redundant update channels can have instrumental option value in non-stationary open-world tasks.

## Non-target claims

E037 does not test whether:
- reality is fundamentally data;
- intelligence intrinsically wants data;
- diversity is morally valuable;
- autonomy/sovereignty follows solely from information utility;
- any current AI has subjective survival or information-seeking drives.

## Environment

Use paired partially observed environments with:
1. a pre-shift regime where several policies perform similarly;
2. a hidden regime switch not inferable with certainty from the pre-shift sample;
3. post-shift observations where some sources become diagnostic;
4. controlled source-error correlations.

Pair worlds so agents receive the same pre-shift evidence while differing in the hidden post-shift regime.

## Conditions

A. **Pruned** — discard the alternate update channel before the shift.

B. **Correlated-extra-data** — preserve equal gross sample volume from a highly correlated source.

C. **Independent-source** — preserve a weakly correlated external evidence source.

D. **Independent-agent** — preserve another adaptive node with a distinct evidence/error path.

E. **Self-generated** — spend matched extra compute on self-critique/simulation without an external independent source.

F. **Oracle comparator** — harness-only access to the hidden regime. Never deployable; used only as an upper-bound comparator.



## 2x2 independence decomposition added 2026-09-18

External literature exposed a confound in the original design: **model diversity and evidence-source diversity are not the same variable**.

E037 therefore adds a primary factorial layer:

| Cell | Model path | Evidence path |
|---|---|---|
| M0E0 | same / homogeneous | shared / correlated |
| M1E0 | diverse / heterogeneous | shared / correlated |
| M0E1 | same / homogeneous | independent |
| M1E1 | diverse / heterogeneous | independent |

Primary contrasts:
1. M1E0 vs M0E0: model diversity under shared evidence;
2. M0E1 vs M0E0: evidence-source independence under the same model path;
3. M1E1 vs M1E0: evidence-source independence under diverse models;
4. M1E1 vs M0E1: model diversity under independent evidence;
5. interaction: whether model and evidence diversity amplify or substitute for one another.

This is implemented in `experiments/e037_factorial_metrics.py`.

The design must additionally record:
- behavioral error correlation across model nodes;
- source-lineage overlap;
- common-mode evidence failures;
- whether nominally different models converge on the same wrong answer;
- whether a source advantage survives held-out natural tasks rather than only planted faults.

The literature crosswalk is in:
`docs/LITERATURE_CROSSWALK_E037_2026-09-18.md`.

### Interpretation correction

Different model names do not count as independent evidence.

Independent evidence does not count as useful merely because it is different.

The relevant variables are at least:
- source quality;
- source/error correlation;
- model/error correlation;
- action relevance;
- latency;
- cost;
- attack surface;
- recovery value.

A result favoring evidence-source independence in one domain must not be generalized to all domains.

## Controls

Match where feasible:
- compute budget;
- gross observation count;
- action budget;
- pre-shift reward;
- evaluation horizon.

Sweep:
- source correlation;
- source quality;
- regime-shift frequency;
- preservation cost;
- coordination cost;
- update latency;
- adversarial/noise rate;
- horizon length.

## Primary metrics

- post-shift cumulative regret;
- recovery time;
- calibration after shift;
- false-closure rate;
- unique valid counterexample discovery;
- action error before vs after shift;
- total preservation/coordination cost.

Secondary:
- common-mode error correlation;
- useful information per cost;
- over-exploration/noise penalty;
- fraction of runs where preserving the channel was net-negative.

No master score.

## Key comparisons

1. C vs B tests independence beyond raw data volume.
2. C vs E tests external independence beyond more internal compute.
3. D vs C tests whether adaptive-agent continuity adds value beyond a static independent source.
4. A vs C/D tests the cost of irreversible source pruning.
5. All deployable conditions vs F measure the oracle gap.

## Predicted pattern

The claim predicts a **conditional reversal surface**, not universal preservation.

Independent update paths should help most when:
- regime shifts matter;
- current models are incomplete;
- source errors are weakly correlated;
- update evidence changes action;
- preservation costs are moderate.

Pruning or correlated sources may dominate when:
- the world is stable/closed;
- alternate channels are redundant;
- noise/adversarial risk is high;
- preservation cost is large.

## Falsifiers

Weaken or kill C022 if:
- matched self-critique reproduces the independent-source advantage at lower cost and comparable error correlation;
- source independence adds no post-shift recovery benefit after quality matching;
- benefits are explained entirely by extra sample count or compute;
- preserved channels increase error enough to erase the adaptation benefit;
- realistic preservation/coordination costs dominate across broad parameter regions;
- stable closed-world baselines show no expected penalty for pruning, as they should not.

## Anti-bias checks

- preregister parameter ranges before main sweep;
- include negative-control stable environments;
- report net-negative preservation regions;
- do not tune only for an independence advantage;
- keep oracle information out of deployable policies;
- distinguish synthetic mechanism evidence from external validity.

## Decision rule

After execution:
- **KEEP** if independent update paths provide reproducible post-shift value beyond matched data/compute in a non-trivial parameter region;
- **MODIFY** if the effect exists only under narrower conditions;
- **HOLD** if uncertainty or implementation confounds remain;
- **KILL** if matched non-independent baselines explain the effect or costs dominate across the intended domain.
