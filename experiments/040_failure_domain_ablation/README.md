# E040 — Failure-Domain Independence Ablation

Status: executable synthetic mechanism ablation; not empirical AI evidence.

## Bottleneck

E039 kills raw agent-count necessity only by making centralized B and multi-controller D identical by construction. The next unresolved question is whether an apparent advantage under controller capture is caused by **independent agency** or by the narrower property **independent failure domains**.

## Treatments

All treatments have five branches, equal base error, equal marginal capture probability, and equal vote budget.

- B — one controller / one shared failure domain. A controller capture corrupts all branches together.
- D — multiple controllers / independent failure domains. Capture is independent per branch.
- E — one nominal controller / genuinely isolated internal failure domains. Its per-branch capture pattern is paired exactly to D.

D and E therefore differ only in nominal controller plurality. This is deliberately an ontology ablation, not a realistic claim that present centralized systems can guarantee such isolation.

## Preregistered decision

Default run: `n=100000`, `capture_p=0.15`, `base_error=0.15`, five branches.

Classify `KILL_NOMINAL_AGENCY_CAUSE_KEEP_FAILURE_DOMAIN_HYPOTHESIS` iff:

1. `accuracy(D) - accuracy(B) >= 0.03`; and
2. `|accuracy(D) - accuracy(E)| <= 0.002`.

Otherwise classify `UNRESOLVED`.

## Strongest counterexample to the project-favored reading

If E matches D while both beat B, the recovery benefit cannot be attributed to nominally having multiple agents/controllers in this model. Failure-domain independence is sufficient. A coexistence argument must then establish some additional value of continuing independent agency — e.g. practical exit, objective independence, external evidence acquisition, generativity, or resistance to a capture mechanism that cannot be equivalently isolated inside one controller.

## Strongest counterexample to the centralized-isolation alternative

Real centralized isolation may be nominal rather than causal: shared weights, objectives, update channels, evaluator, shutdown authority, evidence acquisition, or infrastructure can recreate a common failure domain. E040 does not show that E is realizable. That requires a live/system benchmark measuring actual lineage and correlated recovery failures.

## Evidence boundary

- synthetic mechanism separation: eligible;
- empirical AI claim: not eligible;
- sovereignty/continuity/practical-exit value: outside this experiment;
- `D > B` alone is not evidence for agency; it is confounded by failure-domain structure.

## Next kill test

Replace stipulated capture independence with measured failures in live heterogeneous systems. Match evidence and compute, perturb shared model/update/evaluator/infrastructure layers separately, and test whether a centralized isolated design can reproduce the multi-agent recovery curve. If it can, keep the claim narrowed to failure-domain independence. If it cannot, identify the residual causal layer before attributing it to agency.
