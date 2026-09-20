# Review Record — Anti-Closure Dual-Channel Correction
### 2026-09-20

Proposed artifacts:
- `theory/EPISTEMIC_NON_CLOSURE_IRREVERSIBILITY_v0_2_KO.md` / `_EN.md`
- `governance/REASONING_REGRESSION_GATE_v0_2_2026-09-20_KO.md` / `_EN.md`

Claim type:
- mechanism / research-governance hypothesis.

Observed failure:
- the assistant inferred that reducing branches would improve convergence;
- the current objective/model graph was used as the relevance gate for future search;
- the existing regression gate could reinforce this by screening contradictory branches against incumbent invariants.

Strongest objection:
- unrestricted branching can create noise, coordination cost, adversarial exploit surface, and indefinite non-convergence.

Correction:
- do not remove gates;
- separate Discovery from Canonical Action;
- allow contradictory hypotheses to exist while blocking unvalidated irreversible action;
- optimize Integration Yield rather than branch-count minimization;
- add selection-environment and lowest-rank audits.

Irreversibility:
- preserving research branches is relatively low-cost;
- deleting branches, suppressing countermodels, or using canon to authorize irreversible action is high-cost.

Weakest-node result:
- preserving challenge lanes reduces the chance that weak/minority models disappear merely because the incumbent ontology cannot represent their relevance.

Power reversal:
- if a currently weak branch later becomes dominant, it must still preserve external challenge paths.

Evaluator conflict:
- incumbent canon can benefit from rejecting challenges, so it cannot be the sole evaluator of branch admissibility.

Status:
- MODIFY the current workflow.
- HOLD the empirical claim that this architecture improves research performance until benchmarked.
