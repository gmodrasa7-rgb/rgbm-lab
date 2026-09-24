# U41 — Counterexample: formal multi-party independence can collapse under a common dependency

## Atomic unit
One counterexample. Claim type: logical/synthetic + mechanism candidate. This is not real-world validation.

## Observation
U40 showed that execution-layer independence is insufficient unless rule-change meta-governance is also independent. Yet multiple meta-governance actors can be legally and organizationally separate while remaining jointly dependent on the same external provider required for continued operation.

## Hypothesis
If rights, procedure, anti-retaliation rules, independent logs, independent classification, and formally independent multi-party meta-governance are identical, effective rule-change independence is also identical.

## Hidden assumption
Separate voting authority is assumed to imply sufficiently independent funding, infrastructure, and information access, such that no actor can control a common bottleneck and pressure multiple approvers simultaneously.

## Competing hypothesis
Independence is not merely a property of the number of approvers or organizational boundaries. If multiple approvers depend on the same non-substitutable provider S for funding, infrastructure, or essential information, and S is controlled by beneficiary P, P can align several decisions through the shared bottleneck without owning their formal voting rights.

## Strongest counterexample
Hold constant in A and B: W's rights, AR, raw logs, independent classifier, current rule C0, amendment procedure, approvers V1/V2/V3, a 2-of-3 threshold, and each approver's legal independence and vote. P seeks exception Δ.

In A, V1/V2/V3 each retain at least one substitutable independent path for resources necessary to operate: funding, compute/communications infrastructure, or essential review information. Blocking one path does not give P a single bottleneck capable of simultaneously disabling two approvers' independent judgment. Δ is reviewed on its evidence.

In B, all three remain formally independent but depend on the same non-substitutable provider S, controlled by P. Without altering votes or logs, P can impose `reject Δ -> lose S access`. If V1 and V2 switch to approval to preserve institutional operation, the 2-of-3 threshold is met. Procedural multi-party independence remains intact while effective decisional independence collapses at the common bottleneck.

Thus `multiple approvers + organizational separation` does not entail independent resources, information, or recovery paths that reduce correlated failure. Formal independence and independence in the dependency graph are distinct variables.

## Weakness of the counterexample
B requires S to be non-substitutable, P to control S effectively, and termination of access to matter enough to alter approver behavior. Real systems may weaken this channel through substitutable suppliers, continuity obligations, independent reserves, disclosure, or recusal. A common provider alone therefore does not establish capture. This is a possibility/sufficiency counterexample, not an estimate of real-world prevalence.

## Testable prediction
In a deterministic model holding everything else fixed, changing only `dependency_topology` from `independent_redundant` to `shared_non_substitutable_S_controlled_by_P`, while allowing conditional access termination, can change passage of Δ under the same 2-of-3 procedure. Adding P-independent minimum operating resources, information, and infrastructure alternatives to at least two approvers should block this specific capture path.

## Minimum-cost experiment
Construct a small deterministic state machine with V1/V2/V3 and a 2-of-3 rule. Give each V an independent fallback in A and only shared S in B. P submits the same Δ with the same evidence and then applies only `reject -> S revoked`. Compare vote changes and passage of Δ. Do not interpret any synthetic numbers or outcomes as empirical rates.

## Judgment
- `Formally independent multi-party meta-governance => effectively independent rule-change judgment`: **KILL**
- Multi-party approval and organizational separation: **KEEP (possibly necessary but insufficient descriptor)**
- `shared non-substitutable dependency × beneficiary bottleneck control × independent fallback/recovery path`: **KEEP (mechanism candidate)**
- `A common provider implies capture`: **KILL** — control, substitutability, and conditional denial capability must also be established.
- Real-world effect size/frequency: **HOLD (empirical)**

## Checkpoint
Next single task: hold rights, procedure, AR, logs, classification, meta-governance, and common-dependency topology fixed; vary only whether nominally independent fallback paths fail together under crisis or incur prohibitive switching costs, constructing one counterexample against `alternative supplier exists => effective independence is preserved`.
