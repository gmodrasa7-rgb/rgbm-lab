# E026 Synthetic Mechanism Boundary

The executable benchmark `e026_independence_sweep.py` tests only a narrow part
of E026:

- systematic lineage bias;
- correlated error;
- regime shift;
- independent static pooling;
- failure persistence and false correction.

It deliberately does **not** grant a bonus to live debate or Cross-Reasoning.
The current structured-toy arm is numerically identical to the independent static
pool arm. Therefore this toy cannot support an "interaction itself is generative"
claim.

What it can test:
- whether nominally many same-lineage samples remain vulnerable to common-mode bias;
- whether independent lineage sampling can reduce that failure under some shifts;
- whether independence also creates false corrections and therefore has a cost.

Still requiring real/model-based evaluation:
- free-form debate vs structured disagreement;
- live interaction vs matched static pooling;
- source-lineage reversal;
- evaluator independence;
- hidden-assumption and counterexample quality;
- whether one controller can internally simulate the same independent search.

A positive synthetic result supports only mechanism plausibility, not C005/C010 in real systems.
