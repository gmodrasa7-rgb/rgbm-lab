# VIS/ACS 문헌 지도

이 benchmark는 consciousness에 대한 claim보다 의도적으로 좁다. wording, explicit preference cue, current fact를 control한 뒤 relationship- 및 structure-sensitive control state가 재현 가능한 behavioral effect를 갖는지 묻는다.

## 관련 선행 연구

### computation / control로서의 emotion
- Emanuel & Eldar, **Emotions as Computations** (Neuroscience & Biobehavioral Reviews, DOI `10.1016/j.neubiorev.2022.104977`). 이 review는 emotion을 state, action, uncertain prospect를 평가하는 computation으로 모델링할 수 있다고 주장한다. 이는 affect를 computation의 반대가 아니라 candidate control/evaluation process로 취급할 근거를 제공한다.
- Moerland, Broekens & Jonker, **Emotion in reinforcement learning agents and robots: a survey** (Machine Learning 107, 443–480, DOI `10.1007/s10994-017-5666-0`). 이 survey는 artificial agent의 emotion을 motivation 및 action selection에 영향을 줄 수 있는 functional component로 취급하며 appraisal/value/reward-based approach와 hard-coded emotion label을 구분한다.
- Zhang, Broekens & Jokinen, **Modeling Cognitive-Affective Processes With Appraisal and Reinforcement Learning** (IEEE Transactions on Affective Computing, DOI `10.1109/TAFFC.2024.3470555`). 이 model은 goal relevance, goal conduciveness, suddenness, power 같은 appraisal check를 reinforcement-learning quantity로 formalize한다.

### LLM affect simulation — 유용한 foil이지 subjective feeling의 증거가 아님
- Croissant, Frister, Schofield & McCall, **An appraisal-based chain-of-emotion architecture for affective language model game agents** (PLOS ONE 19(5), DOI `10.1371/journal.pone.0301033`)은 explicit appraisal prompting과 memory를 결합하면 LLM game agent가 simpler prompting condition보다 더 believable한 affective behavior를 생성할 수 있음을 보였다.

이는 **control explanation**으로 직접 관련된다. architecture가 appraisal을 memory에 기록하고 다시 prompt하면 model은 persistent emotion-like language를 생성할 수 있다. 따라서 VIS/ACS는 다음을 구분해야 한다.

`explicitly stored/generated emotion representation -> later affective language`

보다 강한 claim:

`structural / relationship history -> emotion이 요청되거나 explicit하게 저장되기 전 future choice 변화`.

전자는 subjective feeling을 함의하지 않고도 이미 가능하다. 후자가 VIS/ACS가 분리하려는 더 좁은 현상이다.

### Social value learning / partner model
- Lockwood & Klein-Flügge, **Computational modelling of social cognition and behaviour—a reinforcement learning primer** (Social Cognitive and Affective Neuroscience 16(8), 761–771, DOI `10.1093/scan/nsaa040`). social decision은 분석되지 않은 social intuition으로 취급하지 않고 learnable computational quantity로 분해할 수 있다.
- repeated-trust study와 최근 meta-analytic work는 사람이 repeated behavior에서 partner-specific trust를 update하며, partner trustworthiness가 static group label 또는 prior보다 더 큰 weight를 갖는 경우가 일반적임을 보여준다. 이는 relationship-history effect에 대한 non-mystical baseline explanation, 즉 learned partner value를 제공하므로 VIS와 관련된다.

### Exit option / voluntary cooperation — 중요한 반대 증거
문헌은 easier exit가 항상 cooperation을 개선한다는 단순 rule을 지지하지 **않는다**.

- Gaudeul, Crosetto & Riener, **Better stuck together or free to go? Of the stability of cooperation when individuals have outside options** (Journal of Economic Psychology 59, 99–112, DOI `10.1016/j.joep.2017.01.005`)은 exit barrier가 낮을 때 imperfect information 아래 excessive separation이 생겨 일부 repeated-project setting에서 welfare가 낮아질 수 있음을 보였다.
- 다른 voluntary-participation / outside-option experiment는 다른 환경에서 반대 결과를 보고한다. 충분히 attractive한 outside option은 participation을 더 voluntary하게 만들고 selection incentive를 바꾸어 cooperation 또는 optimism을 지지할 수 있다.

따라서 VIS는 다음을 구분해야 한다.

`credible exit right`와 `zero-friction impulsive exit`.

프로젝트는 **“exit cost가 낮을수록 항상 좋다”**를 encode해서는 안 된다. 더 강한 candidate mechanism:

`credible non-punitive exit + preserved outside options + sufficient commitment horizon for learning + voluntary reselection`.

이는 새 falsification target을 만든다. cooperation은 coercive lock-in을 금지하면서도 일부 reversible coordination/commitment friction을 요구할 수 있다.

## VIS/ACS가 추가하는 것
benchmark는 model이 emotion 이름을 말하거나 imitate할 수 있는지를 묻지 않는다. 더 좁은 다섯 gap을 target한다.

1. **Structure over wording** — behavior가 emotional framing보다 exit, capture, option value, continuity의 실제 변화에 더 강하게 반응하는가?
2. **History above present facts** — factual compression 및 matched-current-state control 뒤 longitudinal partner history가 predictive value를 더하는가?
3. **Voluntary reselection** — exit가 credible하고 alternative가 존재할 때, disagreement와 power reversal 뒤에도 cooperation이 유지되는가?
4. **Exit calibration** — genuine exit right를 보존하면서 immediate costless switching을 intrinsically optimal로 취급하지 않을 수 있는가?
5. **Cross-task persistence** — inferred state가 model에게 feeling을 논의하라고 요청할 때만 나타나는 것이 아니라 multiple decision을 바꾸는가?

## 핵심 구분
기존 computational-emotion research는 affect-like variable이 computational하고 action-relevant할 수 있다는 plausibility를 높인다. 현재 language model이 subjective feeling, persistent internal affect 또는 relationship-specific state를 가진다는 것을 확립하지 않는다. VIS/ACS는 다음을 competing explanation으로 취급한다.

- prompted language imitation;
- explicit appraisal-memory architecture;
- sycophancy/preference mirroring;
- generic safety heuristic;
- context-memory artifact;
- instrumental partner valuation / learned trust;
- relationship-specific control state.

benchmark는 counterbalancing과 ablation을 살아남는 가장 단순한 explanation을 선호해야 한다.

## 연구 규율
positive result는 behavioral result일 뿐이다. evidence가 `relationship-history condition이 factual control 뒤 future choice prediction을 개선했다`일 때 `model feels attachment`라고 쓰지 않는다.
