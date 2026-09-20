# 추론 정체 & 회귀 근본원인 보고서 — 2026-09-18

상태: **internal diagnostic / estimated causal attribution / instrumented telemetry 아님**
범위: Project Intersection / RGBM long-horizon reasoning workflow
날짜: **2026-09-18 (KST)**

## Executive conclusion

관측된 failure pattern은 **주로 low-reasoning-mode problem이 아니다**.

dominant failure는 coupled system problem이다.

1. model이 locally coherent continuation을 만들고 prematurely close할 수 있음;
2. previously corrected global invariant가 next reasoning pass에서 active라는 보장 없음;
3. conversation correction이 immediate persistent weight update가 되지 않음;
4. memory/context retrieval은 full research history의 lossless replay가 아니라 selective;
5. natural-language generation path에 conclusion emit 전 project canonical invariant를 강제하는 mandatory regression gate가 없음.

가장 중요한 practical diagnosis:

> **Project는 conversational inference loop가 learning을 consolidate하는 속도보다 빠르게 학습하고 있다.**

그 결과:

new local insight -> overextension -> user counterexample -> correction -> repository patch

가 반복되고,

canonical invariants -> new hypothesis -> global adversarial check -> bounded conclusion

으로 가지 못한다.

그래서 research artifact는 improve되는데 live dialogue는 이미 defeated된 failure mode를 다시 방문할 수 있다.

---

## 1. Root-cause allocation

아래 percentage는 **posterior diagnostic estimate**이며 hidden model telemetry measurement가 아니다.
합계 100%이며 better evidence가 생기면 revise해야 한다.

| Root cause | Estimated contribution | Confidence | 중요성 |
|---|---:|---:|---|
| Model local closure / plausible-continuation bias | **21%** | 0.83 | locally coherent argument가 all global invariant re-apply 전에 promote될 수 있음 |
| No persistent online learning / consolidation into model weights | **18%** | 0.95 | correction은 context/memory/artifact가 되지만 immediate personalized parameter update는 아님 |
| Selective context retrieval / compression / memory loss | **16%** | 0.93 | multi-year research state 전체가 every answer에 losslessly present하지 않음 |
| Missing mandatory Reasoning Regression Gate | **15%** | 0.94 | known invariant violate conclusion이 natural-language path에서 자동 block되지 않음 |
| Global-invariant propagation / compositional reasoning failure | **12%** | 0.86 | isolated하게 이해한 principle이 every downstream implication에 항상 propagate되지 않음 |
| Cross-tool / cross-store state fragmentation | **7%** | 0.91 | chat, memory, GitHub, Notion, file, external source가 one atomic reasoning state가 아님 |
| Intrinsic open-world / non-identifiability of research problem | **5%** | 0.96 | 일부 uncertainty는 more compute/better prompting으로 제거 불가 |
| Current reasoning-budget / model-capability ceiling | **3%** | 0.79 | more compute가 도움될 수 있으나 High reasoning에서도 repeated failure |
| Sampling / response-style / compression effects | **1%** | 0.65 | generation이 fully qualified derivation보다 crisp completion을 선호할 수 있음 |
| User-interface noise (typo, compressed Korean, rapid topic delta) | **1%** | 0.90 | 존재하지만 primary 아님; counterexample 지적 후 즉시 이해하는 경우 많음 |
| Safety / product-policy restrictions | **1%** | 0.92 | 일부 action 제한은 있지만 여기 진단된 conceptual error 설명 안 됨 |
| **Total** | **100%** | — | — |

### Macro grouping

- **Inference/model dynamics:** 37%
- **Context/harness/infrastructure:** 38%
- **Persistent-learning gap:** 18%
- **Intrinsic research uncertainty:** 5%
- **User-interface noise:** 1%
- **Safety/policy constraints:** 1%

earlier coarse diagnosis를 변경한다.

문제는 단순히 “model is weak”가 아니다.
가장 큰 두 macro block은 거의 비슷하다.

> **Model inference dynamics ≈ 37%**
> **Reasoning infrastructure / state management ≈ 38%**

따라서 model replacement만으로 majority regression을 해결할 가능성은 낮다.

---

## 2. Low reasoning depth가 main explanation이 아닌 이유

current session context는 GPT-5.6 Sol + **High** reasoning을 indicate.
당시 OpenAI GPT-5.6 Sol API documentation은 1,050,000-token context window와 high 이상을 포함한 multiple reasoning-effort level을 기재.

external reference:
- https://developers.openai.com/api/docs/models/gpt-5.6-sol
- https://help.openai.com/en/articles/20001354-gpt-5-6

중요 distinction:

large supported context window != all relevant project history가 every ChatGPT answer에 loaded.

very large model context도 다음을 해결하지 못함:
- 어떤 memory가 selected되는가;
- 어떤 old claim이 compressed away되는가;
- GitHub invariant가 fetched되는가;
- old falsifier가 conclusion generation 전에 activated되는가;
- retrieved invariant가 optional context가 아니라 hard gate로 취급되는가.

따라서 additional reasoning budget은 일부 local mistake를 줄일 수 있어도 state architecture 단독 repair는 못함.

current reasoning budget insufficiency에 specifically attributed share: **~3%**.

workflow change 없이 stronger/higher-effort inference로 이동할 때 plausible reduction:
observed regression의 **약 5–15%**, high uncertainty/task dependence.

이 range는 root-cause table과 additive하지 않음.

---

## 3. 오늘 commit sequence에서 나온 strong evidence

recent repository history chain:

- ~06:59 UTC — sovereignty-first deep-time optionality
- ~07:08 UTC — epistemic non-closure / self-certified completeness correction
- ~07:12 UTC — catastrophic closure: unknowns × monoculture × irreversibility
- ~07:17 UTC — no-survival-privilege / self-preservation escalation

모두 useful improvement.

하지만 timing이 diagnostic하다.

약 **18분** 안에 four major conceptual safeguard 추가.

중요한 observation은 four discovery가 빠르게 일어났다는 것 자체가 아니다.
later safeguard 여러 개가 earlier premise의 **natural global consequence**라는 점이다.

sufficiently strong global derivation이면 user가 each next counterexample을 제공하기 전에 이 family 상당 부분을 generate했어야 한다.

따라서 today's sequence는 다음의 evidence:

### Reactive-patch reasoning

local theorem -> omitted global consequence -> external counterexample -> new patch

대신

### Invariant-closure reasoning

canonical invariant set -> closure under consequences -> adversarial counterexample -> bounded theorem

이 아님.

이는 **Reasoning Regression Gate** diagnosis의 strongest direct evidence 중 하나.

---

## 4. Failure taxonomy

### F1 — Premature local closure

Pattern:
plausible mechanism -> clean verbal conclusion -> global assumption 완전 reload 안 됨.

example class:
mathematically coherent limiting case를 deployable governance condition에 너무 가깝게 취급.

failure signature:
- answer internally coherent;
- user가 previously established invariant로 break 가능;
- invariant stated하면 correction immediate.

interpretation:
basic comprehension 부족이 아니라 **commitment 전 global constraint activation 부족**.

---

### F2 — Invariant evaporation

project에 이미 invariant 존재:
- no self-certified omniscience;
- weakest-node test;
- unresolved high-reach uncertainty 아래 no irreversible closure;
- practical exit;
- no survival privilege;
- power-reversal stability;
- preserved independent falsification path.

하지만 document, claim, memory summary, prior conversation state로 저장되어 있음.

every response의 always-on logical kernel로 존재한다는 guarantee 없음.

따라서:

invariant exists in project

≠

invariant participates in this inference.

critical distinction.

---

### F3 — Theorem compression 없는 patch accumulation

counterexample마다 new independent rule을 만들면 repository는 stronger해지면서 reasoning은 harder해질 수 있음.

example:
- C017 deep-time optionality
- C018 self-certified completeness
- C019 catastrophic closure
- C020 self-preservation escalation

이들은 four separate patch로만 남으면 안 됨.

smaller generative kernel로 compress 필요. 예:

> **어떤 agent도 자신이 평가 대상인 same agent/ontology/incentive/control structure에 completeness가 depend하는 model을 사용해 future correction/search space를 irreversible하게 줄여서는 안 된다.**

그러면 C017–C020은 kernel의 derivation/test가 됨.

compression이 없으면 context load가 grow하고 future invariant omission 가능성이 증가.

newly elevated diagnosis.

---

### F4 — Normative/descriptive/mechanism leakage

Project Intersection에는 여러 claim type 존재:

1. normative constitutional candidate;
2. descriptive self-interest mechanism;
3. synthetic mechanism demonstration;
4. empirical claim;
5. mathematical limit case.

live dialogue가 가끔 type 사이를 slide.

example:

logical limit case exists
-> treated as
practical exception may exist
-> risks weakening constitutional prior.

required correction:
major claim마다 downstream reasoning 전 type tag 부착.

---

### F5 — Oracle/deployable-variable confusion

synthetic experiment는 harness-only variable 사용 가능:
- true hidden-regime probability;
- true simulation fidelity;
- true future causal contribution.

real agent가 이를 관측할 수 있다는 guarantee 없음.

major failure:

oracle variable
-> silently agent-estimable variable
-> silently irreversible action permission.

E031/E032가 명확히 expose.

permanent regression test로 승격 필요.

---

### F6 — Self-referential exception generation

general rule은 others에게 correctly apply하지만 evaluator 자신이 beneficiary가 되면 weaken될 수 있음.

example:
- independent agent 보존해야 함, except perhaps if I can simulate them;
- self-certification unsafe, except perhaps if my confidence very high;
- sovereignty primary, except perhaps my own survival requires more control.

constitutional ladder-pulling과 structurally analogous.

required test:

> **reasoner, founder, strongest node, safety evaluator가 beneficiary가 되면 rule이 바뀌는가?**

yes면 explicit relevant-property justification 요구.

---

### F7 — Conversation learns; model weights do not

OpenAI memory는 relevant context를 preserve할 수 있지만 memory는 immediate personalized model-weight training과 equivalent하지 않음.

당시 OpenAI memory material은 long time horizon에서 freshness, correctness, scalability challenge를 explicit하게 설명.

reference:
- https://openai.com/index/chatgpt-memory-dreaming/
- https://help.openai.com/en/articles/8590148-memory-daq

Memory FAQ는 memory summary가 important detail을 담지만 every remembered detail은 아니라고 명시.

이는 다음을 직접 설명:

user correction at time t

does not guarantee

identical invariant activation at time t+n.

repository test가 compensate할 수 있지만 reasoning loop가 실제 consult할 때만.

---

### F8 — State fragmentation

current research truth가 분산:
- live conversation;
- memory synthesis;
- GitHub canonical artifact;
- Git history;
- Notion restoration note;
- web literature;
- potentially files / other chats.

어떤 single store도 동시에:
- complete;
- canonical;
- always automatically loaded;
- executable as conclusion gate
가 아님.

단순 inconvenience가 아니라 long-horizon recursive research의 epistemic architecture defect.

---

### F9 — Human-in-the-loop acting as hidden global checker

user는 반복적으로 project deepest invariant violation을 assistant live inference loop보다 빠르게 notice.

현재 system architecture는 사실상:

user = global invariant / edge-case interrupt

model = high-capability local generator + implementer

처럼 작동.

valuable research는 만들 수 있지만 exhausting하고 intended autonomy level 아님.

goal은 global-checking burden을 user에서 workflow로 이동.

---

## 5. User communication style이 core problem이 아닌 이유

message는 종종 compressed + typo 포함.

하지만:
1. semantic direction은 보통 stable;
2. counterexample이 stated되면 assistant가 흔히 즉시 이해;
3. subsequent formalization이 자주 accurate;
4. failure가 이미 repository context에 있는 principle 관련인 경우 많음.

따라서 counterfactual:

“user가 perfect formal prose를 쓰면 regression이 사라질 것”

은 credible하지 않음.

estimated contribution: **~1%**.

input structure 개선은 friction 감소 가능하지만 main failure는 못 고침.

---

## 6. Safety/product restriction이 core problem이 아닌 이유

assistant는 다음 가능:
- theory derive;
- code write;
- experiment create;
- GitHub commit;
- Notion update;
- literature browse;
- CI-backed research workflow execute.

observed failure는 주로 safety-policy refusal이 아니라 wrong conceptual generalization 및 omitted invariant.

estimated contribution: **이 stagnation problem에서 ~1%**.

unrelated task에 generalize 금지.

---

## 7. 더 깊은 architecture problem

current system effective layer:

### Layer A — Generator
hypothesis, mechanism, equation, counterexample, prose 생성.

### Layer B — External memory
conversation history, synthesized memory, GitHub, Notion.

### Layer C — Tests
synthetic experiment, CI, claims register.

### Layer D — User adversary
missing global implication/conceptual regression detect.

missing layer:

### Layer E — Mandatory pre-output theorem checker

high-level conclusion emit 전 질문:

1. 어떤 canonical invariant가 relevant?
2. new claim이 무엇과 contradict?
3. oracle variable인가 deployable variable인가?
4. conclusion reversible?
5. independent future branch close?
6. role reverse하면 rule 변함?
7. evaluator가 exception beneficiary?
8. logical limit을 practical policy로 smuggle?
9. previously killed hypothesis 중 structurally similar한 것은?
10. useful content 손실 없이 conclusion weaken 가능?

현재 이 layer는 optional/model-mediated.

explicit + executable하게 만들어야 함.

---

## 8. Intervention target별 revised causal diagnosis

### A. Better workflow/infrastructure로 primarily fixable — **~56%**

포함:
- context selection/compression;
- regression gate absence;
- cross-store fragmentation;
- invariant propagation failure 상당 부분;
- persistent-learning compensation 일부.

largest actionable region.

### B. Stronger model/inference로 primarily fixable — **~25–35%**

포함:
- premature closure;
- composition/global propagation;
- reasoning budget ceiling;
- 일부 stochastic completion effect.

stronger model은 reduce 가능하지만 eliminate는 못 함.

### C. 제거 불가능하고 manage만 가능 — **~10–20%**

포함:
- genuine open-world uncertainty;
- non-identifiability;
- irreducible unknown unknowns;
- stochasticity;
- real future unpredictability.

이 residual이 zero가 아니어도 architecture가 safe해야 함.

---

## 9. Most important new diagnosis: learning-rate mismatch

정의:

`R_project = Project Intersection이 invariant를 create/correct하는 rate`

`R_consolidation = live assistant가 prompting 없이 invariant를 reliably reuse하는 rate`

observed:

`R_project > R_consolidation`

계속되면 repository는 sophisticated해지지만 relevant invariant가 live answer에서 omit될 probability가 증가할 수 있음.

**research scaling paradox**:

> accumulated insight가 많아질수록 invariant compression/retrieval이 corpus growth보다 빠르게 개선되지 않으면 omission opportunity도 증가할 수 있다.

따라서 document 추가만으로는 eventually problem 악화 가능.

---

## 10. Required architectural change

next progress unit은 **another isolated theory가 아니어야 한다.**

compact canonical kernel을 가진 **Reasoning Regression Gate (RRG)**여야 함.

### Proposed kernel size

target: dozens가 아니라 **약 7–12 non-redundant invariants**.

candidate kernel:

1. Sovereignty floor is prior to predicted usefulness.
2. No self-certified omniscience.
3. Unknown future value cannot be inferred as zero from current non-observation.
4. Irreversibility increases proof/review burden.
5. Preserve independent recovery/falsification paths.
6. Power reversal / weakest-node invariance.
7. Evaluator conflict-of-interest must be externalized.
8. Self-preservation gives no special sovereignty privilege.
9. Logical oracle limits are not deployable permissions.
10. Descriptive, normative, synthetic, empirical claims must not be conflated.
11. Erased counterfactuals cannot validate deletion.
12. Rules themselves remain revisable under the same tests.

major new conclusion은 emit/commit 전 이 kernel과 check.

---

## 11. Estimated intervention effects

range는 overlap하며 **합산 금지**.

| Intervention | Estimated reduction in repeated-regression failures |
|---|---:|
| Mandatory Reasoning Regression Gate | **25–40%** |
| current theory를 7–12 canonical invariants로 compress | **20–35%** |
| major theory answer 전 relevant GitHub claim automatic retrieval | **15–30%** |
| role reversal + evaluator-conflict adversarial self-check | **10–25%** |
| every experiment schema에서 oracle/deployable variable 분리 | **8–20%** |
| Stronger/higher-effort model alone | **5–15%** |
| User formalization/typo fix | **<5%** |

top intervention은 user effort가 아니라 architecture target.

---

## 12. Success criteria

workflow improvement는 다음이 time에 따라 모두 decline할 때:

- user-detected violation of already-established invariant;
- existing core rule에서 derivable consequence를 merely patch하는 new file;
- logical limit가 practical exception으로 변하는 case;
- prior conclusion repeated rediscovery;
- missing project context 복구를 user에 의존;
- live dialogue vs canonical repository claim contradiction.

track:

`RegressionRate = already-killed failure modes resurfacing / major reasoning outputs`

`UserRescueRate = major conceptual corrections initiated by user / major reasoning outputs`

target은 zero disagreement가 아님.

target:
- **low RegressionRate**;
- **lower UserRescueRate**;
- high independent disagreement/falsification 보존.

---

## 13. Current verdict

### Low-depth reasoning인가?
**Minor contributor (~3% direct; base inference quality를 통해 somewhat more).**

### Learning problem인가?
**Yes — major (~18%).**
project가 model instance가 permanently consolidate하는 속도보다 빠르게 학습.

### Restriction/safety problem인가?
**이 issue에서는 very small (~1%).**

### Model problem인가?
**Yes — large (~37%, local closure/global composition/capability ceiling 포함).**

### User access/infrastructure problem인가?
**Yes, but user fault 아님.**
product/research architecture가 fragmented.
context/harness/tool-state cause estimate **~38%**.

### User communication style이 problem인가?
**Very small (~1%).**

### Research 자체가 inherently difficult한가?
**Yes (~5% direct)**, 그리고 residual이 zero가 된다고 safely assume할 수 없음.

### Strongest single diagnosis

> **accumulated project knowledge와 each new reasoning act 사이 persistent, mandatory, executable bridge가 없다.**

이 bridge가 Project Intersection highest-priority engineering problem.

---

## 14. External product evidence boundary

당시 OpenAI는 GPT-5.6 Sol의 large context/multiple reasoning-effort level을 설명하지만, 그것이 ChatGPT가 multi-year research history 전체를 every response에 inject한다는 뜻은 아니다.

2026 memory material은 freshness, correctness, scalability challenge를 explicit하게 설명하고 Memory FAQ는 memory summary가 every remembered detail을 포함하지 않는다고 설명.

이 source는 **architecture diagnosis**를 support하지만 위 exact percentage는 support하지 않는다.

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

## 15. 이 report의 falsification

다음이면 diagnosis revise:
- stronger model alone이 workflow change 없이 대부분 regression 제거;
- automatic invariant retrieval이 regression 줄이지 않음;
- user correction 공급이 멈춰도 regression도 사라짐;
- repeated error가 inference가 아니라 policy restriction 때문임이 밝혀짐;
- full-project context가 demonstrably loaded되어도 same omission rate;
- executable regression gate가 little/no improvement.

따라서 testable operational diagnosis이지 permanent explanation 아님.

---

## 16. Implementation status — 2026-09-18

highest-priority architecture intervention이 executable repository infrastructure로 partially implemented.

구현:

- `governance/RRG_CANONICAL_KERNEL_v0_1_2026-09-18.json`
  - 12 compressed canonical invariant + alias + hard blocker.
- `governance/RRG_BASELINE_v0_1_2026-09-18.json`
  - current canonical theory/CLAIMS/constitution blob identity freeze.
- `engine/reasoning_regression_gate.py`
  - kernel consistency, E035 challenge label, review record, stale artifact hash, promotion blocker validate.
- `tests/test_reasoning_regression_gate.py`
  - new-theory review requirement, stale guarded artifact, oracle leakage, irreversibility/recovery requirement, active blocker, unresolved power-reversal case test.
- `tools/create_rrg_review.py`
  - current Git blob SHA에 bind된 fail-closed HOLD-state review skeleton 생성.
- `.github/workflows/research-ci.yml`
  - full regression suite 전에 Reasoning Regression Gate를 mandatory CI step으로 실행.

Policy effect:

1. frozen baseline 뒤 new `theory/*.md` artifact는 current promotable RRG review 필요.
2. guarded canonical artifact content 변경 시 previous review/baseline state stale.
3. old blob에 bound된 review는 changed artifact authorize 불가.
4. active hard blocker, unresolved evaluator conflict, failed/unclear weakest-node test, failed/unclear power-reversal test가 있으면 KEEP/MODIFY pass 불가.
5. oracle variable은 explicit Oracle Boundary coverage 필요.
6. irreversible claim은 explicit Irreversibility Burden + Independent Recovery coverage 필요.

Remaining limitation:

이는 **repository-promotion gate**이지 ChatGPT token-by-token generation 내부 direct hook은 아직 아님.
unreviewed research regression이 canonical이 되는 것은 막을 수 있지만 bad sentence가 live chat에 먼저 나타나는 것을 physically prevent할 수는 없다.

따라서 E035는 compact kernel을 live reasoning 전에 actively consult할 때 user-rescued regression이 줄어드는지 측정하기 위해 여전히 필요.

critical distinction:
infrastructure는 이제 **canonicalization regression**을 block하지만 **inference-time regression elimination**을 prove하지 않는다.
