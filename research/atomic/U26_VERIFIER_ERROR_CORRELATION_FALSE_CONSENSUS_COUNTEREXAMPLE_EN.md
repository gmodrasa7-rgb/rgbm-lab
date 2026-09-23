# U26 — Counterexample: identical nominal independent verification can yield different recovery optionality when verifier errors are correlated

## Atomic unit
One counterexample. Claim type: logical/synthetic + mechanism candidate. This is not empirical validation.

## Observation
U25 showed that failure-domain independence of verification paths can change recovery optionality even when information content and identifiability are identical. But the existence of multiple physically and operationally separated verifiers does not imply independent errors.

## Hypothesis
If information content, identifiability, nominal independent verifiability, and verifier count are identical, recovery optionality is identical under the same consensus rule.

## Hidden assumption
Physically and operationally separated verifiers are assumed to have sufficiently independent errors, with no important correlation induced by shared training data, model lineage, feature extraction, or evaluation blind spots.

## Competing hypothesis
Even when individual verifier performance and nominal independence are identical, different joint error distributions can change simultaneous-error and false-consensus risk, thereby changing optionality after irreversible recovery actions.

## Strongest counterexample
A and B have the same observation e, candidate causes F2/F3, recovery actions R2/R3, deadline, two verifiers, and consensus rule. Each verifier also has the same long-run marginal error rate. In both systems the verifiers run in separate processes and on separate hardware, so a runtime failure of one does not directly stop the other. Only the joint error structure differs.

A's v1/v2 use different training/calibration sources and feature lineages, so a particular blind-spot error is not strongly coupled. In a test case whose true state is F3, v1 alone misclassifies it as F2 while v2 returns F3. The disagreement rule blocks irreversible R2 and invokes an independent fallback measurement, allowing recovery with R3 before the deadline.

B's v1/v2 are nominally separate but depend on the same training-data lineage and the same omitted feature phi. On the same F3 case, the shared phi blind spot makes both return F2. The consensus rule treats this as agreement from two independent votes and executes R2, which irreversibly removes the R3 path. Thus verifier count, runtime separation, individual marginal error rates, observation, identification problem, and decision rule can all be equal while error correlation alone changes false consensus and the reachable recovery set after failure.

## Weakness
This does not prove that a shared training source always creates high error correlation. One success in A and failure in B also does not estimate real-world rates. The logical result is narrower: nominal independence and individual accuracy do not identify the joint error structure. High correlation can be harmless when both verifiers are correct, while heterogeneous verifiers can still become coupled through a common real-world sensor or preprocessing pipeline.

## Testable prediction
In a synthetic ensemble with fixed marginal verifier error rates, increasing pairwise/joint error correlation alone produces a region where false-consensus frequency and irreversible recovery-path loss rise under the same k-of-n rule. Reducing correlation need not monotonically improve total performance because heterogeneity and verification latency can add cost.

## Minimum-cost experiment
Use a small exhaustive or Monte Carlo model with binary states F2/F3 and irreversible actions R2/R3. Hold each verifier's marginal error probability p fixed while varying only joint error coupling from independent to positively correlated. Under the same 2-of-2 or k-of-n rule, compare false consensus, fallback invocation, deadline recovery, and irreversible path loss. This remains synthetic; real-world generalization requires empirical calibration.

## Verdict
- Same verifier count + nominal independence + same individual accuracy ⇒ same optionality: **KILL**
- Verifier count, runtime separation, individual accuracy: **KEEP (limited descriptors)**
- Joint error correlation, shared training/feature lineage, false-consensus risk: **KEEP (mechanism candidate)**
- More verifier diversity ⇒ always safer: **KILL**
- Real-system error correlation and effect size: **HOLD (empirical)**

## Checkpoint
Next single task: construct one counterexample where verifier error-correlation structure is also identical, but the existence of an independent fallback path or a veto before irreversible action differs after consensus failure/disagreement, producing different recovery optionality.
