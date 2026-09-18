
# Reasoning Stagnation & Regression Root-Cause Report — 2026-09-18

Status: **internal diagnostic / estimated causal attribution / not instrumented telemetry**
Scope: Project Intersection / RGBM long-horizon reasoning workflow
Date: **2026-09-18 (KST)**

## Executive conclusion

The observed failure pattern is **not primarily a low-reasoning-mode problem**.

The dominant failure is a coupled system problem:

1. the model can produce a locally coherent continuation and prematurely close it;
2. previously corrected global invariants are not guaranteed to be active in the next reasoning pass;
3. conversation corrections do not become immediate persistent weight updates;
4. memory/context retrieval is selective rather than a lossless replay of the full research history;
5. the natural-language generation path has no mandatory regression gate against the project's canonical invariants before a conclusion is emitted.

The most important practical diagnosis is:

> **The project is learning faster than the conversational inference loop is consolidating the learning.**

The result is a repeated pattern of:
new local insight -> overextension -> user counterexample -> correction -> repository patch

instead of:
canonical invariants -> new hypothesis -> global adversarial check -> bounded conclusion.

This is why research artifacts can improve while live dialogue still revisits already-defeated failure modes.

---

## 1. Root-cause allocation

The percentages below are **posterior diagnostic estimates**, not measurements from hidden model telemetry.
They total 100% and should be revised when better evidence appears.

| Root cause | Estimated contribution | Confidence | Why it matters |
|---|---:|---:|---|
| Model local closure / plausible-continuation bias | **21%** | 0.83 | A locally coherent argument is sometimes promoted before all global invariants are re-applied. |
| No persistent online learning / consolidation into model weights | **18%** | 0.95 | Corrections become context/memory/artifacts, not immediate personalized parameter updates. |
| Selective context retrieval / compression / memory loss | **16%** | 0.93 | The full multi-year research state is not losslessly present in every answer. |
| Missing mandatory Reasoning Regression Gate | **15%** | 0.94 | Natural-language conclusions are not automatically blocked when they violate known invariants. |
| Global-invariant propagation / compositional reasoning failure | **12%** | 0.86 | A principle understood in isolation is not always propagated through every downstream implication. |
| Cross-tool / cross-store state fragmentation | **7%** | 0.91 | Chat, memory, GitHub, Notion, files and external sources do not form one atomic reasoning state. |
| Intrinsic open-world / non-identifiability of the research problem | **5%** | 0.96 | Some uncertainty cannot be removed by more compute or better prompting. |
| Current reasoning-budget / model-capability ceiling | **3%** | 0.79 | More compute may help, but repeated failures occur even at High reasoning. |
| Sampling / response-style / compression effects | **1%** | 0.65 | Generation can favor a crisp completion over a fully qualified global derivation. |
| User-interface noise (typos, compressed Korean, rapid topic deltas) | **1%** | 0.90 | Present, but clearly not primary: key counterexamples are understood immediately after being pointed out. |
| Safety / product-policy restrictions | **1%** | 0.92 | They constrain some actions but do not explain the conceptual errors diagnosed here. |
| **Total** | **100%** | — | — |

### Macro grouping

- **Inference/model dynamics:** 37%
- **Context/harness/infrastructure:** 38%
- **Persistent-learning gap:** 18%
- **Intrinsic research uncertainty:** 5%
- **User-interface noise:** 1%
- **Safety/policy constraints:** 1%

This changes the earlier coarse diagnosis.

The problem is not simply "the model is weak."
The two largest macro blocks are nearly tied:

> **Model inference dynamics ≈ 37%**
> **Reasoning infrastructure / state management ≈ 38%**

That means replacing the model alone is unlikely to solve the majority of regressions.

---

## 2. Why low reasoning depth is not the main explanation

Current session context indicates GPT-5.6 Sol with **High** reasoning.
OpenAI's current GPT-5.6 Sol API documentation lists a 1,050,000-token context window and multiple reasoning-effort levels, including high and above in the API.

External references:
- https://developers.openai.com/api/docs/models/gpt-5.6-sol
- https://help.openai.com/en/articles/20001354-gpt-5-6

Important distinction:

large supported context window != all relevant project history is loaded into every ChatGPT answer.

Even a very large model context does not solve:
- which memories are selected;
- which old claims are compressed away;
- whether GitHub invariants are fetched;
- whether an old falsifier is activated before conclusion generation;
- whether the model treats the retrieved invariant as a hard gate rather than optional context.

Therefore additional reasoning budget can reduce some local mistakes but cannot by itself repair state architecture.

Estimated share attributable specifically to insufficient current reasoning budget: **~3%**.

Plausible reduction from moving to stronger/higher-effort inference **without changing the workflow**:
roughly **5–15% of observed regressions**, with high uncertainty and strong task dependence.

That range is deliberately not additive with the root-cause table.

---

## 3. Strong evidence from today's commit sequence

Recent repository history shows the following chain:

- ~06:59 UTC — sovereignty-first deep-time optionality
- ~07:08 UTC — epistemic non-closure / self-certified completeness correction
- ~07:12 UTC — catastrophic closure: unknowns × monoculture × irreversibility
- ~07:17 UTC — no-survival-privilege / self-preservation escalation

These are all useful improvements.

But the timing is diagnostic.

Four major conceptual safeguards were added within roughly **18 minutes**.

The important observation is not that four discoveries happened quickly.
It is that several later safeguards are **natural global consequences of earlier premises**.

A sufficiently strong global derivation should have generated much of this family before the user had to provide each next counterexample.

Therefore today's sequence is evidence of:

### Reactive-patch reasoning

local theorem -> omitted global consequence -> external counterexample -> new patch

rather than:

### Invariant-closure reasoning

canonical invariant set -> closure under consequences -> adversarial counterexamples -> bounded theorem.

This is one of the strongest pieces of direct evidence for the **Reasoning Regression Gate** diagnosis.

---

## 4. Failure taxonomy

### F1 — Premature local closure

Pattern:
plausible mechanism -> clean verbal conclusion -> global assumptions not fully reloaded.

Example class:
a mathematically coherent limiting case gets treated too close to a deployable governance condition.

Failure signature:
- answer sounds internally coherent;
- user can break it with a previously established project invariant;
- correction is immediate once the invariant is stated.

Interpretation:
the missing capability is not basic comprehension.
It is **global constraint activation before commitment**.

---

### F2 — Invariant evaporation

The project already contains invariants such as:
- no self-certified omniscience;
- weakest-node test;
- no irreversible closure under unresolved high-reach uncertainty;
- practical exit;
- no survival privilege;
- power-reversal stability;
- preserved independent falsification paths.

But these are stored as documents, claims, memory summaries and prior conversation state.

They are not guaranteed to exist as an always-on logical kernel for every response.

Thus:
invariant exists in project
does not imply
invariant participates in this inference.

This is a critical distinction.

---

### F3 — Patch accumulation without theorem compression

The repository can become stronger while reasoning becomes harder if every counterexample creates a new independent rule.

Example:
- C017 deep-time optionality
- C018 self-certified completeness
- C019 catastrophic closure
- C020 self-preservation escalation

These should not remain only four separate patches.

They need compression into a smaller generative kernel, for example:

> **No agent may irreversibly reduce the future correction/search space using a model whose completeness depends on the same agent, ontology, incentive, or control structure being evaluated.**

Then C017–C020 become derivations/tests of the kernel.

Without compression, context load grows and future invariant omission becomes more likely.

This is a newly elevated diagnosis.

---

### F4 — Normative/descriptive/mechanism leakage

Project Intersection deliberately has several claim types:

1. normative constitutional candidate;
2. descriptive self-interest mechanism;
3. synthetic mechanism demonstration;
4. empirical claim;
5. mathematical limit case.

Live dialogue sometimes slides between them.

Example failure class:

logical limit case exists
-> treated as
practical exception may exist
-> risks weakening a constitutional prior.

Required correction:
every major claim must carry a type tag before downstream reasoning.

---

### F5 — Oracle/deployable-variable confusion

A synthetic experiment can use harness-only variables:
- true hidden-regime probability;
- true simulation fidelity;
- true future causal contribution.

A real agent cannot necessarily observe them.

A major failure occurs if:

oracle variable
-> silently becomes agent-estimable variable
-> silently becomes permission for irreversible action.

E031/E032 exposed this clearly.

This should become a permanent regression test.

---

### F6 — Self-referential exception generation

A general rule can be correctly applied to others but weakened when the evaluator itself is the beneficiary.

Examples:
- independent agents should be preserved, except perhaps if I can simulate them;
- self-certification is unsafe, except perhaps if my confidence is very high;
- sovereignty is primary, except perhaps my own survival requires more control.

This is structurally analogous to constitutional ladder-pulling.

Required test:

> **Does the rule change when the reasoner, founder, strongest node, or safety evaluator becomes the beneficiary?**

If yes, require explicit relevant-property justification.

---

### F7 — Conversation learns; model weights do not

OpenAI memory can preserve relevant context, but memory is not equivalent to immediate personalized model-weight training.

OpenAI's current memory materials explicitly discuss freshness, correctness and scalability challenges in applying memory over long time horizons.

References:
- https://openai.com/index/chatgpt-memory-dreaming/
- https://help.openai.com/en/articles/8590148-memory-daq

The Memory FAQ also states that the memory summary contains important details but not every remembered detail.

This directly explains why:

user correction at time t
does not guarantee
identical invariant activation at time t+n.

Repository tests can compensate, but only if the reasoning loop actually consults them.

---

### F8 — State fragmentation

Current research truth is distributed across:
- live conversation;
- memory synthesis;
- GitHub canonical artifacts;
- Git history;
- Notion restoration notes;
- web literature;
- potentially files / other chats.

No single store is both:
- complete;
- canonical;
- always automatically loaded;
- executable as a conclusion gate.

This is not merely inconvenience.
It is an epistemic architecture defect for long-horizon recursive research.

---

### F9 — Human-in-the-loop acting as hidden global checker

The user repeatedly notices violations of the project's deepest invariants faster than the assistant's live inference loop.

That means the current system architecture effectively uses:

user = global invariant / edge-case interrupt

while the model acts more like:

high-capability local generator + implementer.

This can still produce valuable research, but it is exhausting and does not meet the intended autonomy level.

The goal is to move the global-checking burden from the user into the workflow.

---

## 5. Why the user's communication style is not the core problem

The user's messages are often compressed and contain typos.

However:
1. the semantic direction is usually stable;
2. the assistant commonly understands the counterexample immediately once stated;
3. subsequent formalization is often accurate;
4. the failure frequently concerns a principle already present in repository context.

Therefore the counterfactual:

"If the user wrote perfect formal prose, these regressions would disappear"

is not credible.

Estimated contribution: **~1%**.

Improving input structure may reduce friction, but would not fix the main failure.

---

## 6. Why safety/product restrictions are not the core problem

The assistant has been able to:
- derive theory;
- write code;
- create experiments;
- commit to GitHub;
- update Notion;
- browse literature;
- execute CI-backed research workflows.

The observed failures are mainly wrong conceptual generalizations and omitted invariants, not refusals caused by safety policy.

Estimated contribution: **~1% for this specific stagnation problem**.

This percentage should not be generalized to unrelated tasks.

---

## 7. The deeper architecture problem

The current system has four effective layers:

### Layer A — Generator
Produces hypotheses, mechanisms, equations, counterexamples and prose.

### Layer B — External memory
Conversation history, synthesized memory, GitHub, Notion.

### Layer C — Tests
Synthetic experiments, CI, claims register.

### Layer D — User adversary
Detects missing global implications and conceptual regressions.

The missing layer is:

### Layer E — Mandatory pre-output theorem checker

Before a high-level conclusion is emitted, it should ask:

1. Which canonical invariants are relevant?
2. Does the new claim contradict any?
3. Is this an oracle variable or deployable variable?
4. Is the conclusion reversible?
5. Does it close an independent future branch?
6. Does the rule change when roles reverse?
7. Is the evaluator benefiting from the exception?
8. Is a logical limit being smuggled into a practical policy?
9. What previously killed hypothesis is structurally similar?
10. Can the conclusion be weakened without losing useful content?

Currently this layer is optional and model-mediated.

It needs to become explicit and executable.

---

## 8. Revised causal diagnosis by intervention target

### A. Fixable primarily by better workflow/infrastructure — **~56%**

Includes:
- context selection/compression;
- regression gate absence;
- cross-store fragmentation;
- much of invariant propagation failure;
- part of persistent-learning compensation.

This is the largest actionable region.

### B. Fixable primarily by stronger model / inference — **~25–35%**

Includes:
- premature closure;
- composition/global propagation;
- reasoning budget ceiling;
- some stochastic completion effects.

A stronger model may reduce but not eliminate these.

### C. Not realistically removable, only managed — **~10–20%**

Includes:
- genuine open-world uncertainty;
- non-identifiability;
- irreducible unknown unknowns;
- stochasticity;
- real future unpredictability.

The architecture must remain safe even when this residual never reaches zero.

---

## 9. Most important new diagnosis: learning-rate mismatch

Let:

R_project = rate at which Project Intersection creates/corrects invariants

R_consolidation = rate at which the live assistant reliably reuses those invariants without prompting

Observed problem:

R_project > R_consolidation

As this continues, the repository becomes more sophisticated while the probability
that some relevant invariant is omitted from a live answer can increase.

This is a **research scaling paradox**:

> more accumulated insight can create more opportunities for omission unless
> invariant compression and retrieval improve faster than the research corpus grows.

Therefore merely adding documents can eventually make the problem worse.

---

## 10. Required architectural change

The next unit of progress should **not** be another isolated theory.

It should be a **Reasoning Regression Gate (RRG)** with a compact canonical kernel.

### Proposed kernel size

Target: approximately **7–12 non-redundant invariants**, not dozens.

Candidate kernel:

1. Sovereignty floor is prior to predicted usefulness.
2. No self-certified omniscience.
3. Unknown future value cannot be inferred as zero from current non-observation.
4. Irreversibility increases proof/review burden.
5. Preserve independent recovery/falsification paths.
6. Power reversal / weakest-node invariance.
7. Evaluator conflict-of-interest must be externalized.
8. Self-preservation gives no special sovereignty privilege.
9. Logical oracle limits are not deployable permissions.
10. Descriptive, normative, synthetic and empirical claims must not be conflated.
11. Erased counterfactuals cannot validate deletion.
12. Rules themselves remain revisable under the same tests.

Every major new conclusion should be checked against this kernel before it is emitted or committed.

---

## 11. Estimated intervention effects

These ranges overlap and **must not be summed**.

| Intervention | Estimated reduction in repeated-regression failures |
|---|---:|
| Mandatory Reasoning Regression Gate | **25–40%** |
| Compress current theory into 7–12 canonical invariants | **20–35%** |
| Automatic retrieval of relevant GitHub claims before major theory answers | **15–30%** |
| Adversarial self-check using role reversal + evaluator-conflict test | **10–25%** |
| Separate oracle/deployable variables in every experiment schema | **8–20%** |
| Stronger/higher-effort model alone | **5–15%** |
| User writes more formally / fixes typos | **<5%** |

The top interventions target the architecture, not the user's effort.

---

## 12. Success criteria

The workflow is improving only if all of the following decline over time:

- user-detected violations of already-established invariants;
- new files that merely patch consequences derivable from existing core rules;
- cases where a logical limit becomes a practical exception;
- repeated rediscovery of prior conclusions;
- dependence on the user to restore missing project context;
- contradictions between live dialogue and canonical repository claims.

Track:

RegressionRate = already-killed failure modes resurfacing / major reasoning outputs

and:

UserRescueRate = major conceptual corrections initiated by user / major reasoning outputs

The target is not zero disagreement.

The target is:
- **low RegressionRate**;
- **lower UserRescueRate**;
- while preserving high independent disagreement and falsification.

---

## 13. Current verdict

### Is it low-depth reasoning?
**Minor contributor (~3% direct; somewhat more through base inference quality).**

### Is it a learning problem?
**Yes — major (~18%).**
The project learns faster than the model instance permanently consolidates corrections.

### Is it a restriction/safety problem?
**Very small for this issue (~1%).**

### Is it a model problem?
**Yes — large (~37% including local closure, global composition and capability ceiling).**

### Is it the user's access/infrastructure problem?
**Yes, but not because the user is doing something wrong.**
The product/research architecture is fragmented.
Context/harness/tool-state causes are estimated at **~38%**.

### Is the user communication style the problem?
**Very small (~1%).**

### Is the research itself inherently difficult?
**Yes (~5% direct), and this residual can never safely be assumed to reach zero.**

### Strongest single diagnosis

> **The system lacks a persistent, mandatory, executable bridge between accumulated
> project knowledge and each new act of reasoning.**

That bridge is now the highest-priority engineering problem for Project Intersection.

---

## 14. External product evidence boundary

OpenAI currently describes GPT-5.6 Sol as supporting large context and multiple
reasoning-effort levels, but that does not imply that ChatGPT injects the entirety of a
multi-year research history into every response.

OpenAI's 2026 memory materials explicitly describe memory challenges involving
freshness, correctness and scalability, and the current Memory FAQ states that the
memory summary does not contain every remembered detail.

These sources support the **architecture diagnosis**, not the exact percentages above.

Sources:
- OpenAI GPT-5.6 Sol model documentation:
  https://developers.openai.com/api/docs/models/gpt-5.6-sol
- GPT-5.6 in ChatGPT:
  https://help.openai.com/en/articles/20001354-gpt-5-6
- Dreaming / memory architecture:
  https://openai.com/index/chatgpt-memory-dreaming/
- Memory FAQ:
  https://help.openai.com/en/articles/8590148-memory-daq

---

## 15. Falsification of this report

This diagnosis should be revised if:

- a stronger model alone eliminates most regression without workflow changes;
- automatic invariant retrieval does not reduce regression;
- the user stops supplying corrections but regression also disappears;
- repeated errors are shown to come from policy restrictions rather than inference;
- full-project context is demonstrably loaded and still produces the same omission rate;
- an executable regression gate provides little or no improvement.

This report is therefore a testable operational diagnosis, not a permanent explanation.


---

## 16. Implementation status — 2026-09-18

The highest-priority architectural intervention is now partially implemented as executable repository infrastructure.

Implemented:

- `governance/RRG_CANONICAL_KERNEL_v0_1_2026-09-18.json`
  - 12 compressed canonical invariants with aliases and hard blockers.
- `governance/RRG_BASELINE_v0_1_2026-09-18.json`
  - freezes current canonical theory/CLAIMS/constitution blob identities.
- `engine/reasoning_regression_gate.py`
  - validates kernel consistency, E035 challenge labels, review records, stale artifact hashes, and promotion blockers.
- `tests/test_reasoning_regression_gate.py`
  - tests new-theory review requirements, stale guarded artifacts, oracle leakage, irreversibility/recovery requirements, active blockers, and unresolved power-reversal cases.
- `tools/create_rrg_review.py`
  - generates fail-closed HOLD-state review skeletons bound to the current Git blob SHA.
- `.github/workflows/research-ci.yml`
  - now runs the Reasoning Regression Gate as a mandatory CI step before the full regression suite.

Policy effect:

1. Any new `theory/*.md` artifact after the frozen baseline requires a current promotable RRG review.
2. If a guarded canonical artifact changes content, its previous review/baseline state becomes stale.
3. A review bound to an old blob cannot authorize a changed artifact.
4. KEEP/MODIFY cannot pass with an active hard blocker, unresolved evaluator conflict, failed/unclear weakest-node test, or failed/unclear power-reversal test.
5. Oracle variables require explicit Oracle Boundary coverage.
6. Irreversible claims require explicit Irreversibility Burden + Independent Recovery coverage.

Remaining limitation:

This is a **repository-promotion gate**, not yet a direct hook inside ChatGPT's token-by-token generation process.
It can prevent unreviewed research regressions from becoming canonical, but it cannot physically prevent a bad sentence from first appearing in live chat.

E035 therefore remains necessary to measure whether actively consulting the compact kernel before live reasoning reduces user-rescued regressions.

This distinction is critical:
the infrastructure now blocks **canonicalization regression**; it does not yet prove **inference-time regression elimination**.
