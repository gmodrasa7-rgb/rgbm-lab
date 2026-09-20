# E041 Causal Identifiability Audit — English Original 2

Date: 2026-09-21
Decision: **NARROW**

## Observation

E041 removes target-definition leakage and shows that its held-out predictor can distinguish an injected exit signal from a null regime. However, in the signal generator `exit_vulnerability` directly enters the outcome probability. A positive ΔBrier therefore tests detection, but cannot establish whether practical exit is causal in reality or merely a proxy for latent vulnerability.

## Competing hypotheses

H1 causal-exit: practical-exit state X directly affects downstream failure Y.

H2 proxy-only: latent vulnerability U causes both X and Y, while intervening on X has zero effect.

## Decisive counterexample

Let X=U observationally. Then these two data-generating processes can produce exactly the same observed `(baseline, X, Y)` rows:

- H1: `P(Y)=baseline + 0.12*(2-X)`
- H2: `P(Y)=baseline + 0.12*(2-U)`, with no causal arrow from X to Y.

With the same seed and random stream, all observed rows are identical, so ΔBrier, held-out accuracy, correlation, and calibration cannot distinguish H1 from H2. Their predictions diverge under `do(X=x)`.

## Consequence

**KEEP:** E041 as a synthetic instrument showing that exit measurements can carry incremental predictive information beyond its baseline.

**KILL as inference:** `ΔBrier > 0 -> practical exit itself causes downstream failure`.

**UNRESOLVED:** whether practical exit is an independent causal variable in real systems rather than a proxy for latent power/resource/dependency variables.

As long as C002b remains an incremental-information claim, E041 is consistent with that narrow purpose. It must not be promoted into a causal mechanism or intervention justification.

## Minimum next kill test

Do not repeat observational prediction benchmarks. Use an intervention or natural experiment that changes practical exit while holding major latent vulnerabilities as stable as feasible, with pre/post power/resource/dependency measures, downstream outcomes, negative-control outcomes/exposures, and evaluator/source-lineage separation. If Y does not move in the predicted direction after exit changes, narrow or kill the causal-exit interpretation.

## Evidence grade

Logical non-identifiability counterexample plus synthetic construction. Not empirical evidence about humans, AIs, or institutions, and not an independent replication.
