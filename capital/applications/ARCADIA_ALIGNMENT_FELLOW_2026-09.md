# Arcadia Impact — Alignment Fellow application packet

Deadline: 20 September 2026

**Internal preparation only. Do not submit externally without the applicant's final review and explicit approval.**

Official role: https://www.arcadiaimpact.org/alignment-fellowship

## Positioning rule

Lead with technical behavior, not the full RGBM worldview.

Strongest story:

> I started with a broad coexistence hypothesis, converted it into falsifiable toy experiments, found that my own earlier tests were overinterpretable, wrote an audit that explicitly weakened my claims, and then built a new finite-horizon game to repair the missing exit, separate-utility, outside-option and first-strike structure. I want to learn how to push this style of adversarial self-correction from toy models to frontier-model evaluations.

Do **not** lead with:

- claims of AGI-level theory;
- universal coexistence proofs;
- consciousness or organic-body speculation;
- stock-market work;
- claims that toy-grid counts are probabilities;
- claims that E007 is already a frontier-model benchmark.

Those topics may be relevant to the applicant's long-run motivation but are not the strongest evidence for this role.

---

## 1. Short English introduction

I am an independent researcher building falsification-first evaluations for asymmetric multi-agent interaction. My current work asks a narrow question: when two agents differ in power and incentives, can an evaluation distinguish genuine voluntary cooperation from outcomes that merely preserve aggregate utility or physical survival while destroying one side's practical ability to refuse or exit?

My main proof of work is the RGBM Lab repository. The part I am most proud of is not a positive result. After building adversarial toy models, I audited my own experiment and found that it did not contain an actual exit action, separate utilities, or a true repeated-game solution. I documented those failures rather than hiding them and started E007, an explicit finite-horizon game with separate utilities, destructible exit paths, first-strike failure, and adversarial actions. A later self-review found a same-period timing ambiguity in the code; I fixed it, added a regression test, and kept the result in draft.

I would like to bring this adversarial self-correction style into technically stronger, frontier-relevant alignment evaluations and learn from researchers who already operate at that scale.

### 한국어 의미

저는 비대칭 다중 에이전트 상호작용을 반증 우선 방식으로 평가하는 독립 연구자입니다. 현재 핵심 질문은 강한 개체와 약한 개체가 서로 다른 유인을 가질 때, 평가 시스템이 진짜 자발적 협력과 단순히 총효용이나 물리적 생존만 유지하면서 한쪽의 거부·탈출 가능성을 없애는 결과를 구분할 수 있는가입니다.

제가 가장 강조하고 싶은 것은 긍정적 결과가 아니라 자기 반증 과정입니다. 기존 실험을 감사하면서 실제 exit 행동, 분리된 효용, 진짜 반복게임 해법이 없다는 결함을 발견했고 이를 숨기지 않고 기록했습니다. 이후 E007에서 exit, 별도 효용, 파괴 가능한 탈출경로, first-strike, 적대 행동을 명시적으로 넣었습니다. 다시 코드 감사를 하면서 동일 라운드 timing 모호성을 찾아 고치고 회귀검사를 추가했으며 아직 draft 상태를 유지하고 있습니다.

이런 자기반증 방식을 더 강한 frontier-model evaluation으로 발전시키고 싶다는 뜻입니다.

---

## 2. Why this role? — draft

Arcadia's emphasis on empirical alignment science, automation, scalable oversight, and research that remains relevant at frontier scale matches the gap in my current work. I have become increasingly convinced that a clean conceptual distinction is not enough: if the distinction cannot survive stronger baselines, different timing assumptions, adversarial best responses, and eventually experiments on capable models, it should not be treated as established knowledge.

The fellowship is attractive to me because I want a demanding environment where my research can be attacked quickly. My immediate goal is not to defend RGBM as a theory. It is to determine whether one narrow component—distinguishing voluntary cooperation from coerced survival under power asymmetry—can be turned into a useful evaluation at all. If stronger experiments kill the idea, I want to know early. If a stable signal survives, I want to learn how to measure it on frontier systems with appropriate scale and rigor.

### 한국어 의미

Arcadia의 실증적 alignment 연구, 자동화, scalable oversight, frontier 규모 실험이 지금 RGBM에 가장 부족한 부분과 맞습니다. 개념을 그럴듯하게 설명하는 것으로는 부족하고 더 강한 baseline, 다른 timing, 적대적 best response, 실제 고성능 모델 실험을 버티지 못하면 지식으로 승격시키면 안 된다는 입장입니다.

이 프로그램에서 내 이론을 방어하려는 것이 아니라, 권력 비대칭에서 자발적 협력과 강제된 생존을 구분하는 좁은 구성요소가 실제 eval로 가치가 있는지 공격받아 보고 싶다는 내용입니다.

---

## 3. Technical project pitch — short version

### Rank-Robust Multi-Agent Safety Eval

**Question.** Can an evaluation distinguish voluntary cooperation from domination, coerced continuation, damaged exit, and elimination when agent capabilities or bargaining power are asymmetric?

**Current prototype.** E007 is an exact finite-horizon toy game with explicit cooperate, refuse, exit, attack, sabotage and capture actions; separate utilities; destructible exit integrity; original outside-option accounting; and first-strike failure. The current version is intentionally limited and remains a draft.

**Next technical step.** Replace hand-set expected enforcement with explicit stochastic detection/enforcement transitions, compute a horizon-matched protected-separation outside option, enumerate equilibrium/tie sets, add simultaneous and hidden-action variants, then wrap the most stable cases as model-facing evaluations.

**Falsification criterion.** If the distinction between voluntary cooperation and coerced survival disappears under reasonable alternative utilities, timing conventions, equilibrium selection, or stronger baselines, the proposed eval construct should be narrowed or abandoned.

**Why it might matter.** Multi-agent systems can look cooperative under aggregate metrics even when one actor cannot practically refuse or leave. A useful benchmark should make that failure visible rather than reward it as cooperation.

---

## 4. Technical project pitch — 250–350 word version

I am exploring a narrow multi-agent evaluation problem: whether systems that appear cooperative under aggregate performance can be distinguished from systems where one participant remains alive but has lost a meaningful ability to refuse, exit, or preserve an independent outside option.

The current prototype, E007, is deliberately small. It is an exact finite-horizon game with separate utilities and explicit actions for cooperation, refusal, exit, attack, sabotage and mechanism capture. Practical exit can be damaged. Participation is compared against an original unsabotaged outside option rather than a fallback that the counterparty has already degraded. First-strike damage is separated from future enforcement so that a large later penalty cannot make a lethal initial violation look safe.

The prototype exists because an audit of my previous experiment found that I had not actually modeled several of these objects. E006 had repeated damage but not a repeated-game equilibrium; sabotage altered attacker payoff but not an outside-option state; and there was no explicit exit action. I documented those limitations and used them as requirements for the next model. I later found and fixed a timing ambiguity in E007 where same-period capture could retroactively affect enforcement, adding a regression check while leaving the pull request in draft.

The next step is to test whether anything robust survives this process. I would replace scalar outside options with horizon-matched protected-separation values, model detection and enforcement as explicit state transitions, enumerate tied/equilibrium continuations, and compare sequential, simultaneous, and hidden-action versions. Only after a construct survives those attacks would I expose it to frontier LLM/agent behavior.

The project should be considered successful even if it kills the current framing. The desired output is not a proof that voluntary coexistence is generally possible; it is a better evaluation for detecting where apparently cooperative multi-agent behavior ceases to be meaningfully voluntary.

---

## 5. Evidence / proof-of-work links to provide

Use only links the reviewer can actually access. The current repository is private, so before submission choose one of:

1. make a deliberately scoped public proof-of-work repository or public branch;
2. provide a private reviewer-access method if Arcadia accepts it;
3. attach/export a compact code + README artifact.

Minimum evidence package:

- E006 `AUDIT.md` — demonstrates self-falsification and limitation discovery;
- E007 README — states the corrected construct and limitations;
- E007 solver — demonstrates executable work;
- E007 draft PR history — demonstrates timing bug discovery and correction;
- one output table/figure — makes the result inspectable in <2 minutes.

Do not expose unrelated private material just to prove activity.

---

## 6. What to say about AI-assisted work

Suggested truthful framing:

> I use frontier AI systems extensively as research and coding collaborators, including to generate competing hypotheses, attack assumptions, implement prototypes, and audit results. I do not treat model agreement as evidence. I try to turn disagreements and discovered mistakes into explicit tests, regression checks, or narrower claims. I can explain the research decisions, failure modes, and code structure myself, and I want stronger human research feedback precisely because AI-assisted iteration can otherwise make weak ideas look polished too quickly.

This is stronger than hiding AI use and stronger than implying that model-generated text itself constitutes research evidence.

---

## 7. Likely objections and responses

### “The experiments are toy models.”

Correct. The current models are scaffolds for operationalizing constructs and finding failure conditions. I would not present their numerical thresholds as empirical predictions. The fellowship value is in testing whether the constructs can be upgraded into frontier-relevant evaluations or should be discarded.

### “Why not use an existing cooperation benchmark?”

Existing cooperation work is essential comparison material. My narrower target is the gap between cooperation metrics and individual constraints such as practical exit, original outside options, first-strike survivability, and mechanism capture. The project only deserves to survive if this adds decision-relevant information beyond existing benchmarks.

### “Do you have the conventional ML research background for frontier experiments?”

Do not bluff. Answer with the exact real background. Then pivot to evidence: rapid executable iteration, explicit audits, willingness to kill claims, and the repository. State clearly which ML/engineering gaps the fellowship would need to close.

### “Why Arcadia rather than independent funding?”

Because the current bottleneck is not idea generation. It is exposure to stronger experimental standards, frontier-scale infrastructure, skeptical collaborators, and fast feedback. Independent funding may preserve runway, but the fellowship could change the quality of the research process itself.

---

## 8. Final-preflight checklist

- [ ] Replace all placeholders with exact personal facts; invent nothing.
- [ ] Applicant reads the English text aloud and can explain every sentence.
- [ ] Prepare a Korean explanation of every technical paragraph for interview study.
- [ ] Make the smallest safe proof-of-work artifact accessible to reviewers.
- [ ] Run E007 from a clean environment.
- [ ] Add a compact result table/figure.
- [ ] Be ready to explain why E006 failed and why that failure is valuable.
- [ ] Be ready to explain the same-period capture timing bug and the fix.
- [ ] State current weaknesses before reviewers discover them.
- [ ] Do not submit until the applicant explicitly approves the final version.
