# E042 — Integrated ICM Weakest-Node Stress Model

Executable synthetic model, not empirical evidence.

E042 integrates L0–L3 ICM floors, hard-floor logic, single-controller denial, false sanction, correlated provider failure, institutional recovery, power reversal, re-entry, and the exploratory ICM Capture Gap. It complements rather than duplicates E040 failure-domain ablation and E041 practical-exit identification.

Actors: P weakest protected node; C controller; R independent recovery/review body; S supplier set.

Scenarios: S0 baseline, S1 controller betrayal, S2 false sanction, S3 correlated supply failure, S4 combined shock, S5 recovery/power reversal/re-entry.

All three comparison architectures are constructed to pass hard floors at baseline. Hard floors and the weakest protected node are authoritative; scalar ICM and Capture Gap are diagnostics only.

Run: `python e042_icm_stress.py`. Default seed 20260920, 5,000 trials per architecture.

All parameters are synthetic. Success means distinguishing failure mechanisms and generating stronger counterexamples, not establishing real-world superiority.
