# U42 — Counterexample: nominal fallback existence does not preserve effective independence during crisis

## Atomic unit
One counterexample. Claim type: logical/synthetic + mechanism candidate. This is not real-world validation.

## Observation
U41 showed that formally independent approvers can be jointly pressured through a common non-substitutable dependency. A tempting repair is to count alternative suppliers and infer that the common bottleneck has been removed.

## Hypothesis
If rights, procedure, AR, independent logs, classification, meta-governance, common-dependency topology, and the existence of at least one fallback supplier per approver are identical, effective rule-change independence is preserved.

## Hidden assumption
Nominal existence of a fallback is assumed to imply availability when needed: primary and fallback paths do not fail under the same shock, and switching time/cost remains feasible inside the protection window.

## Competing hypothesis
What matters is not fallback count alone but crisis-conditioned failure correlation, switching time, switching cost, and minimum survival time. Suppliers that look independent in normal operation may share upstream infrastructure, fuel, communications, jurisdiction, credentials, or payment rails; alternatively the fallback may remain alive but become usable only after the approver's independent operating resources are exhausted.

## Strongest counterexample
Hold constant in A and B: W's rights, AR, raw logs, independent classification, amendment procedure, V1/V2/V3 with a 2-of-3 threshold, primary supplier S, and nominal fallback suppliers F1/F2/F3. P proposes exception Δ and conditions continued S access on accepting Δ.

In A, each Fi has a failure domain independent of S and can be activated immediately. V1 and V2 can lose S, switch to Fi, and reject Δ on the evidence.

In B, each Fi is legally a different supplier but shares upstream bottleneck U with S during crisis. A crisis shock disables U, making S and Fi unavailable together. Alternatively Fi remains operational but switching time T_switch exceeds the approver's independent survival time T_survive: `T_switch > T_survive`. The fallback therefore exists in the inventory but not inside the decision window. If V1 and V2 approve Δ to preserve institutional operation, the same 2-of-3 procedure yields a different outcome.

Thus `alternative supplier exists` does not entail `independent recovery path exists during crisis`. Effective independence must include failure-domain and time-to-recovery relations, not supplier count alone.

## Weakness of the counterexample
B requires an actual correlated failure domain or binding switching-time constraint. Fully independent failure domains, pre-activated hot standby, sufficient independent reserves, and regularly exercised failover can weaken this channel. Therefore it does not follow that all fallback suppliers are fictitious.

## Testable prediction
In a deterministic state machine, keep `fallback_exists=true` in A and B. Let A have `failure_correlation=0, T_switch<T_survive`; let B have `shared_failure_domain=true` or `T_switch>T_survive`. Passage of Δ can differ. Adding a failure-domain-independent hot standby with `T_switch<T_survive` should remove this specific capture path.

## Minimum-cost experiment
Build a deterministic state machine containing V1/V2/V3, S, F1/F2/F3, upstream failure domain U, and the two time variables. Hold supplier count and procedure fixed; vary only failure correlation or the `T_switch/T_survive` relation and compare votes on Δ. Do not promote synthetic success to empirical prevalence or effect size.

## Judgment
- `An alternative supplier exists => effective independence is preserved`: **KILL**
- Possessing fallback suppliers: **KEEP (possibly necessary but insufficient descriptor)**
- `failure-domain independence × executable failover × T_switch < T_survive × independent reserves`: **KEEP (mechanism candidate)**
- `Any possibility of correlated failure makes every fallback meaningless`: **KILL**
- Real-world effect size/frequency: **HOLD (empirical)**

## Checkpoint
Next single task: hold rights, procedure, AR, logs, classification, meta-governance, failure-domain independence, and switching time fixed; vary only who controls the credentials, keys, or authorization needed to activate the fallback, constructing one counterexample against `technically independent hot standby => effective recoverability`.
