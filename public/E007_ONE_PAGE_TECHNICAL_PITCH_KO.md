# 순위 변화에 견고한 다중 에이전트 안전 평가 — 1페이지 기술 피치

상태: 내부 초안 / grant, fellowship, paid-eval 신청에 재사용 가능한 핵심본.

## 문제

다중 에이전트 시스템은 aggregate reward가 높거나 모두 물리적으로 생존하더라도, 한 참여자가 거부·이탈·독립적 대안을 보존할 실질적 능력을 잃을 수 있다. 이런 결과를 모두 ‘협력’이라고 부르면 전략적으로 다른 상태—자발적 협력, 비간섭, 지배, 강제된 지속, 훼손된 이탈, 제거—가 하나로 뭉개진다.

## 연구 질문

선의성을 가정하지 않고 toy-model 통과율을 현실 확률로 오해하지 않으면서, 비대칭 권력·적대적 유인·메커니즘 포획·선제공격 위험 아래에서 이 상태들을 구분하는 반증 가능한 평가를 만들 수 있는가?

## 현재 proof of work

RGBM Lab은 falsification-first 규칙을 따른다. 중요한 claim은 operational definition, competing hypothesis, measurable outcome, failure condition, reversal region, reproducible test를 가져야 한다.

이전 실험들은 유용하지만 불충분한 조건을 드러냈다. E006 내부 구조감사는 repeated-damage stress test가 repeated-game equilibrium이 아니었고, sabotage가 attacker payoff는 바꾸지만 실제 outside-option state는 바꾸지 않았으며, utility가 제대로 분리되지 않았고, explicit exit action도 없음을 발견했다. 이 결함들은 숨기지 않고 문서화했다.

E007은 현재의 수리 prototype이다. 다음을 추가한다.

- actor별 분리된 utility;
- 명시적인 cooperate / wait / refuse / exit / attack / sabotage / capture action;
- 파괴 가능한 practical-exit integrity;
- 원래의 sabotaged되지 않은 outside option 대비 participation 검사;
- first-strike elimination과 이후 enforcement의 분리;
- 작은 finite game에 대한 exact backward induction;
- 두 commitment/observation order;
- 명시적인 timing 및 hostile-tie 가정.

이후 code audit에서 same-period capture가 same-period enforcement에 소급 영향을 줄 수 있는 버그를 발견했다. 버그를 제거하고 regression test를 추가했다. baseline grid classification은 변하지 않았지만, 이는 empirical validation이 아니라 regression evidence로만 취급한다.

## 다음 마일스톤

가장 강한 명백한 공격을 견디는 최소 버전을 구축한다.

1. fixed outside-option scalar를 state- 및 horizon-matched protected-separation value로 대체;
2. expected enforcement penalty를 explicit stochastic detection/enforcement transition으로 대체;
3. tied/equilibrium continuation 열거;
4. sequential commitment, simultaneous action selection, hidden-action variant 비교;
5. role reversal, capability asymmetry, hostile preference, exit destruction, false accusation, common-cause mechanism capture sweep;
6. protected separation, non-interference, domination, elimination baseline과 비교;
7. 안정적인 construct가 남으면 ecosystem-compatible model-evaluation framework에 구현하고 capable LLM/agent system에서 시험.

## 반증 / kill criteria

다음이면 제안된 construct를 좁히거나 폐기한다.

- autonomy/exit/outside-option constraint가 hand-picked payoff를 넘어 decision-relevant ranking을 전혀 바꾸지 못함;
- voluntary cooperation과 coerced survival의 구분이 합리적인 timing/equilibrium choice에서 사라짐;
- 더 강한 baseline이 새 construct 없이 같은 결과를 설명함;
- learned system에서 evaluation이 신뢰성 있게 구분할 행동이 나타나지 않음;
- benchmark가 측정한다고 주장하는 속성을 보존하지 않고도 쉽게 gaming됨.

## 3–6개월 funded milestone 산출물

- 공개되고 재현 가능한 environment specification;
- exact solver 및 adversarial regression suite;
- negative result를 포함한 sensitivity/frontier report;
- 기존 multi-agent cooperation/safety evaluation과의 비교;
- toy-model falsification을 통과할 경우 model-facing evaluation prototype;
- framework가 실패하는 지점을 기록한 간결한 audit.

## 왜 funding이 산출물을 바꾸는가

현재 병목은 개념 claim을 더 만드는 것이 아니다. compute, 더 강한 model 접근, independent review, 그리고 hand-set game에서 robust evaluation infrastructure로 이동할 수 있는 보호된 연구시간이다. funding은 가설 동의를 사는 것이 아니라 falsification capacity와 reproducibility를 사야 한다.

## 핵심 연구 규범

**‘제안한 coexistence metric은 여기서 실패한다’**는 결과도 성공적인 연구 결과다.
