# Falsifiable Claims Register

This file tracks claims that RGBM Lab is willing to lose.

## C001 — Independent-node option value

**Claim.** A self-interested focal agent can rationally preserve another autonomous agent when the second agent supplies sufficiently non-redundant information or capability whose long-horizon option value exceeds maintenance, coordination, and resource-capture benefits.

**Competing hypothesis.** If the focal agent can absorb the other agent's useful resources with little loss, independent preservation is unnecessary and removal/absorption weakly dominates.

**Operationalization in E001.** Two agents estimate the same changing latent state from noisy signals. Signal-error correlation `rho` measures redundancy. Retaining B sometimes provides an independent signal but costs maintenance. Removing B improves A's own precision by a fixed resource-capture gain but permanently eliminates B's independent signal.

**Predicted reversal.** With the baseline parameters, retention should outperform removal for low `rho` and lose for high `rho`; the analytic break-even point is approximately `rho = 0.5111`.

**What would weaken C001.**

- Retention fails even when B provides highly independent, accurate information at low maintenance cost.
- Apparent retention benefits disappear when comparisons use paired randomness or stronger baselines.
- Small changes in arbitrary modeling choices erase the reversal rather than move its boundary.
- A removal policy that preserves equivalent independent information dominates retention across the same parameter space.

**What would strengthen C001.**

- The same qualitative boundary appears across different task families, learning rules, and model classes.
- Independent replications recover similar break-even surfaces.
- The effect persists when B can defect, deceive, or strategically withhold information.

Status: **open / minimally instantiated**.
