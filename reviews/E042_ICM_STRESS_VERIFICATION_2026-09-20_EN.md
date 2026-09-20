# E042 ICM Integrated Stress Model Verification — 2026-09-20 — English Original 2

Stored model, specification, KO/EN results, and run record were re-fetched. Stored code blob SHA: `4e1432d80d6d6dd92a0a4058d9ba397604ea72f8`.

Verified in the stored code: seed 20260920; 5,000 trials per architecture; A/B/C controller-dependency parameters; hard-floor logic; ICM Capture Gap calculation; all S0–S5 scenarios; and `real_world_inference=False`.

GitHub Actions was not used. The model was executed in an external executable environment. Local script SHA-256: `4561d8b451c29bed65a57f19b88ca7043a683e55e8a2d5062dc035ad92109332`. Aggregate stdout SHA-256: `b1c5db9300ef0d8c38e5c7a8339de0d843f8bef37e55e468128545562c5bce04`.

All architectures pass S0. A fails S1–S5. B passes S1/S2, passes S3 in 94.46% of trials, fails S4, and passes S5. C passes S1 in 39.08%, passes S2/S3, fails S4, and passes S5 in 0.14%.

The model therefore identifies failures missed by normal-state capacity and by average restoration. It does not establish any real-world architecture as universally superior. Current decision: KEEP_AS_IDENTIFICATION_MODEL; real-world generalization HOLD; universal distributed-superiority claim KILL; real-world threshold calibration UNRESOLVED.
