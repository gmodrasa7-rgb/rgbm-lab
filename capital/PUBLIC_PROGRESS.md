# Project Intersection — Public-Safe Progress Log

This file is the canonical source for progress updates that may be converted into reviewer/funder-facing email or documents. It intentionally omits unreleased code, complete parameterizations, attack recipes, private prompts, personal data, and other Layer-2/Layer-3 material defined in `PUBLIC_DISCLOSURE_PROTOCOL.md`.

## 2026-09-13

### What changed
- Narrowed the external research problem to adversarial evaluation of multi-agent cooperation under exit, outside-option, third-party-harm, and power-asymmetry constraints.
- Progressed from broad coexistence scaffolds toward an explicit finite-horizon game with refusal, exit, attack, sabotage, capture, separate utilities, first-strike failure, and backward-induction analysis.
- Added history/legal institutional cases as adversarial scenario templates rather than treating them as proof of the theory.

### What weakened
- An accounting audit found that a previous participation test could double-count successful exit value by comparing cumulative finite-horizon utility against a fixed outside-option scalar.
- Replacing it with a horizon-matched protected-separation baseline changed the same 48-cell toy classification from 20/16/12 to 16/16/16.
- The weaker result was preserved. Neither split is a probability estimate for real AI systems.

### Why it matters
The correction reduces confidence in the original numerical result but increases confidence that the research process can expose and preserve negative updates. The surviving objective is narrower: build evaluations whose assumptions and failure regions can be changed by a skeptical reviewer without editing hidden logic.

### What remains private
- unreleased executable implementations and full parameter grids;
- detailed attacker/defender cost functions and red-team variants not needed for the public claim;
- private prompts and raw internal model transcripts;
- exploratory branches that have not survived falsification;
- personal, family, financial, and funding-negotiation details.

### Next falsifiable milestone
Test whether the surviving result is robust to alternative timing conventions, set-valued tied continuations, explicit detection/enforcement transitions, and stronger outside-option attacks before moving to learned-model experiments.

### Current support need
Funding or paid research support for a 90-day reproducible pilot that converts the toy framework into a multi-model adversarial evaluation with blinded/external review and public negative-result reporting.
