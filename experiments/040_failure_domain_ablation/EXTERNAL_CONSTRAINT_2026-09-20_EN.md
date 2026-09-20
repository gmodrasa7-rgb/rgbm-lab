# E040 external constraint — independence must be measured, not inferred

Date: 2026-09-20
Decision: NARROW
Evidence type: adjacent empirical software-reliability evidence; not empirical AI-agent evidence

## Attack

E040 stipulates independent failure domains for D/E. The dangerous extrapolation is:

`separate agents/controllers/development processes -> independent failures`.

That implication is empirically unsafe.

## External constraint

Knight & Leveson (IEEE TSE, 1986) independently developed 27 program versions from the same specification and tested them on one million inputs. Coincident failures occurred substantially more often than expected under statistical independence. Later analysis found both equivalent logical mistakes and different faults that nevertheless failed on the same difficult input regions.

Littlewood & Miller (IEEE TSE, 1989) modeled this dependence and argued that deliberately diverse methodologies can reduce coincident failures, but independence is not obtained merely by separate development.

The broader design-diversity review by Littlewood, Popov & Strigini (ACM Computing Surveys, 2001) concludes that reliability gains from diversity can exist while failure-independence assumptions remain untenable and actual dependence is difficult to assess.

Primary references:
- Knight, J. C. & Leveson, N. G. (1986), "An Experimental Evaluation of the Assumption of Independence in Multiversion Programming", IEEE Transactions on Software Engineering, SE-12(1), 96-109. DOI: 10.1109/TSE.1986.6312924.
- Littlewood, B. & Miller, D. R. (1989), "Conceptual Modeling of Coincident Failures in Multiversion Software", IEEE Transactions on Software Engineering 15; NASA NTRS 19900036555.
- Littlewood, B., Popov, P. & Strigini, L. (2001), "Modeling software design diversity: a review", ACM Computing Surveys 33(2), 177-208. DOI: 10.1145/384192.384195.

## Consequence for Project Intersection

E040 remains a valid synthetic causal ablation: *if* failure domains are independent, nominal controller plurality is unnecessary in that model. It does **not** establish that either multiple agents or isolated branches actually instantiate independent failure domains.

Therefore replace the latent shortcut `plurality -> independence` with measured quantities:

1. marginal failure rate per branch;
2. pairwise and higher-order coincident-failure rate;
3. shared specification/objective lineage;
4. shared evidence lineage;
5. shared evaluator/update/infrastructure lineage;
6. recovery after common-mode perturbation.

A system counts as effectively independent only to the extent these measurements support it. Nominal labels such as `multi-agent`, `different model`, `different developer`, or `isolated branch` are not sufficient.

## Strongest competing explanation

Observed multi-agent recovery gains may be caused by partial methodological/evidence diversity rather than agency. Conversely, observed failures of a multi-agent system may arise from common specifications, evaluators, evidence, or difficult input regions rather than evidence that plurality has no value.

## Smallest decisive next test

Construct matched live/model treatments with equal task/evidence/compute budget:

- same model + same evidence lineage;
- different models + same evidence lineage;
- same model + independently acquired evidence;
- different models + independently acquired evidence.

Inject held-out common-mode perturbations at specification, evidence, evaluator, and update layers. Measure coincident failure and recovery directly. Do not assign an independence label before observing those rates.

### Kill rule

If nominally heterogeneous/multi-agent treatments do not reduce measured common-mode failure or improve held-out recovery after matching budget and evidence quality, kill the claim that nominal plurality supplies correction value in that tested regime.

If a centralized treatment matches the measured failure-dependence and recovery profile of the best heterogeneous treatment, keep agency necessity killed/narrowed and attribute the benefit to effective failure-path diversity.

## Interpretation boundary

This constraint does not prove centralized equivalence, independent-agency value, or coexistence. It removes an invalid proxy: organizational/model plurality cannot stand in for measured failure independence.
