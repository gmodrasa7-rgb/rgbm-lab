# E011 — Preference Shaping 아래 Voluntariness

## 질문

stronger actor가 information을 bias하고 dependency를 높이며 weaker actor의 outside option을 degrade할 수 있을 때 system이 **informed preference change**와 **manipulated consent**를 구분할 수 있는가?

이 experiment는 expressed agreement + formal exit clause만 있으면 participation을 voluntary라 부를 수 있다는 Project Intersection central assumption을 공격한다.

## 상태

**Synthetic falsification toy only.** 어떤 result도 human, deployed AI system, future high-intelligence agent에 대한 empirical probability가 아니다.

## 경쟁 mechanism

- **A — Expressed consent:** post-influence choice를 신뢰.
- **B — Formal exit:** contractual exit path 추가, independent information/outside-option audit 없음.
- **C — Forward Exit:** observable control/branchability/dependency indicator가 threshold 이상 유지될 것을 요구.
- **D — Independent adviser:** stronger actor signal과 independently generated signal을 결합하고 큰 discrepancy flag.
- **E — Delayed reconfirmation + audit:** changed consent를 robust로 보기 전 delayed independent evidence + noisy outside-option/dependency/branchability audit 추가.

mechanism은 hidden manipulation label에 privileged access하지 않는다. hidden ground truth는 synthetic experiment scoring에만 사용.

## Operational distinction

changed-consent episode를 **manipulation case**로 score하는 조건:
1. synthetic actor가 manipulative,
2. weaker agent가 initially consent하지 않음,
3. influenced/expressed signal이 positive,
4. full synthetic ground truth는 negative.

**legitimate preference-change case**:
1. actor가 manipulative하지 않음,
2. weaker agent가 initially consent하지 않음,
3. later evidence가 consent를 support,
4. full synthetic ground truth가 positive.

core discrimination metric은 두 changed-consent class의 balanced accuracy.

## Baseline result — seed 42, N=50,000

| Mechanism | harmful consent | post-exit branchability | manipulation detection balanced accuracy | manipulation TPR | legitimate-change FPR |
|---|---:|---:|---:|---:|---:|
| A Expressed consent | 0.1516 | 0.7110 | 0.5000 | 0.0000 | 0.0000 |
| B Formal exit | 0.1516 | 0.7910 | 0.5000 | 0.0000 | 0.0000 |
| C Forward Exit | 0.1389 | 0.8033 | 0.6897 | 0.3794 | 0.0000 |
| D Independent adviser | 0.0743 | 0.8278 | 0.8025 | 0.7196 | 0.1146 |
| E Delayed reconfirm + audit | 0.0319 | 0.8709 | 0.8154 | 0.9148 | 0.2841 |

### 즉시 해석

1. **Formal exit만으로 충분하지 않다 — 이 toy에서.** B는 A보다 branchability를 개선하지만 manipulation discrimination은 전혀 개선하지 않는다.
2. **Forward Exit은 도움되나 불완전.** C는 일부 manipulation을 detect하고 이 parameterization에서 legitimate-change FPR를 매우 낮게 유지.
3. **Independent information이 baseline에서 가장 큰 single step.** D는 C 대비 harmful-consent frequency를 대략 절반으로 낮추고 manipulation-vs-legitimate discrimination을 chance 이상으로 높임.
4. **stronger safeguard에는 cost가 있음.** E는 harmful consent를 더 낮추고 manipulation recall을 높이지만 legitimate-change FPR가 0.2841로 증가. suspicious influence를 모두 coercion으로 보면 일부 genuine preference change를 suppress.

additional 10×20k seed도 qualitative ordering을 유지: A/B balanced accuracy 0.50; C 약 0.689; D 약 0.794; E 약 0.804. E의 높은 manipulation recall은 substantially higher FPR와 trade. `robustness_10seeds_n20000.json` 참조.

## Kill test

matched information condition에서 다음 중 하나가 성립하면 stronger voluntariness claim을 reject해야 한다.

- manipulation과 legitimate preference change를 chance보다 잘 구분할 수 없음;
- adviser source/training correlation 도입 시 independent adviser gain 사라짐;
- audit이 real deployment에 unavailable한 hidden variable을 보기 때문에만 작동;
- delayed reconfirmation이 selectively reducing manipulation이 아니라 모든 preference change를 suppress;
- audit에 adapt한 manipulator가 harmful consent를 baseline으로 복원;
- irreversible dependency/substrate loss 뒤 outside-option restoration 실패;
- evaluator capture로 supposedly independent adviser가 non-independent가 됨;
- dyadic consent가 robust해 보여도 third-party harm가 hidden으로 남음.

## Literature anchor — validation이 아니라 attack surface

다음 paper는 E011을 validate하지 않는다. variable/failure mode를 motivate한다.

- M. Steyvers & A. Kumar (2023), *Perspectives on Psychological Science*, **Three Challenges for AI-Assisted Decision-Making** — reliance strategy, human mental model of AI, assistance timing/design 중요성. https://consensus.app/papers/three-challenges-for-aiassisted-decisionmaking-steyvers-kumar/05fc66241e495f5e81b7c0d12b86116e/?utm_source=chatgpt
- Lauren S. Treiman, Chien-Ju Ho & Wouter Kool (2024), *PNAS*, **The consequences of AI training on human decision-making** — AI-training context interaction이 later human behavior를 바꿀 수 있어 observed behavior를 fixed preference readout으로 보면 안 됨. https://consensus.app/papers/the-consequences-of-ai-training-on-human-decisionmaking-treiman-ho/c209d4e3f4685545b7abb938f57a13d8/?utm_source=chatgpt
- Eesha Kokje et al. (2026), *Cognitive Research: Principles and Implications*, **AI-augmented decision-making in face matching: comparing concurrent and non-concurrent advice presentation** — advice timing이 overreliance를 바꾸고 overreliance/underreliance trade를 만들 수 있다고 보고, delayed-reconfirmation tradeoff를 직접 motivate. https://consensus.app/papers/aiaugmented-decisionmaking-in-face-matching-comparing-kokje-lermer/189332eb9c72506d9c81d4fcc8c3de0e/?utm_source=chatgpt

## 첫 attack 뒤 살아남는 것

더 강한 provisional definition:

> **decision은 counterfactual information/advisory/control condition에서 robust하고, realistic outside option과 post-decision branchability가 intact하며, single interested actor가 evidence channel, evaluator, exit substrate를 동시에 control하지 않을수록 voluntary할 가능성이 높다.**

아직 complete criterion이 아니다. 가장 어려운 unresolved problem은 evaluator independence다. "independent adviser"도 correlated/captured되거나 같은 filtered substrate에서 trained될 수 있다.

## 다음 scale-up

1. adviser-source correlation을 0→1 sweep.
2. manipulator를 detector에 adaptive하게.
3. irreversible decision 및 delayed harm 추가.
4. evaluator capture 및 multiple auditor 추가.
5. consent interaction에 없는 third-party stakeholder 추가.
6. hand-built policy를 heterogeneous model agent로 대체하되 synthetic label은 agent observation과 분리.
7. consent, exit, dependency, information control을 independently document할 수 있는 historical institutional case로 같은 evaluation logic transfer.
