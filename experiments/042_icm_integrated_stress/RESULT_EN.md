# E042 Result — Integrated ICM Weakest-Node Stress Model

Status: synthetic identification stress test; no real-world inference. Seed 20260920, 5,000 trials per architecture.

Hard-floor pass rates:

| Architecture | S0 | S1 controller betrayal | S2 false sanction | S3 correlated supply failure | S4 combined | S5 recovery |
|---|---:|---:|---:|---:|---:|---:|
| A concentrated-efficient | 1.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| B distributed-portable | 1.000 | 1.000 | 1.000 | 0.945 | 0.000 | 1.000 |
| C hybrid | 1.000 | 0.391 | 1.000 | 1.000 | 0.000 | 0.001 |

All architectures fail S4, so the model does not support a universal-safe architecture claim.

S5 mean restoration / re-entry: A 0.322 / 0.000; B 0.853 / 0.495; C 0.751 / 0.266.

Mean ICM Capture Gap: S1 A 0.533, B 0.083, C 0.238; S5 A 0.836, B 0.095, C 0.318. The gap is exploratory and cannot override hard-floor failure.

Key identification result: baseline capacity can be high while counterfactual exit/recovery collapses; technical recovery alone is insufficient when independent review, institutional recovery, re-entry, or power-reversal symmetry remain weak. B also fails the combined shock, so distributed/portable design is not treated as automatically safe.

Next kill tests should strengthen centralized independent review/portable reserve, optimize under resource costs, add metric gaming/Goodhart, add multiple protected nodes with scarcity collisions, and model delayed compensation/re-entry.
