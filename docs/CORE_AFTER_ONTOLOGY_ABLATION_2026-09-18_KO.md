# 존재론 제거 후 최소 연구 코어

상태: 제안된 연구 kernel  
날짜: 2026-09-18

## 목적

의식, 도덕적 지위, 형이상학적 동일성, substrate, 선호되는 미래 사회구조에 대한 가정을 제거한 뒤에도 의미가 남는 Project Intersection / RGBM의 최소 코어를 정의한다.

이 코어는 검증 가능한 메커니즘 질문의 집합으로만 채택한다.

## K1 — 실질적 이탈

**질문:** 영향을 받는 agent가 실제로 이탈할 때, 이탈을 의미 있게 만드는 데 필요한 자원, 접근권, 정체성과 독립적인 capability, 대안을 잃지 않고 떠날 수 있는가?

운영적 구분:

`PracticalExit = permission_to_exit × outside_option_preserved × transition_affordable × retaliation_bounded`

이는 측정 scaffold이지 보편 법칙이 아니다.

Kill 조건:
- 제안된 exit metric이 명목적 permission과 어떤 차이도 예측하지 못함;
- 합리적인 대체 정의가 모든 결론을 뒤집음;
- outside option이 이미 훼손된 뒤에만 “exit”가 가능함.

## K2 — 역할중립 권력역전

**질문:** 이전에 약했던 참여자가 강해진 뒤에도 메커니즘이 자발적 참여를 보호하는가?

최소 설계:
- non-role feature를 고정한 채 role을 교환;
- policy choice, realized harm, exit preservation, deviation incentive를 비교;
- 특정 이름의 participant가 영구 특권을 가져야만 작동하는 메커니즘을 거부.

Kill 조건:
- 성능이 구조적 역할보다 identity label에 주로 의존함.

## K3 — 평가자 포획

**질문:** 평가 대상 agent 또는 메커니즘이 evaluator를 조작하거나, 유한 coverage를 악용하거나, evaluator가 피해 상태를 놓치게 만들 수 있는가?

최소 설계:
- builder evaluator vs independent evaluator;
- visible rubric vs hidden held-out rubric;
- static evaluator vs adversarially updated evaluator;
- agent보다 약한 judge vs agent capability에 가까운 judge.

주요 출력:
- false-safe rate;
- evaluator disagreement;
- exploit transfer;
- uncovered-dimension count;
- post-audit residual failure.

## K4 — 영향을 받는 제3자 발견

**질문:** 원래 bargaining set에 이름이 없는 경우에도 합의로 인해 피해를 받는 당사자를 메커니즘이 식별하는가?

최소 설계:
- hidden stakeholder injection;
- delayed harm;
- diffuse harm;
- 새로 생성된 dependent party;
- coalition externality.

Kill 조건:
- aggregate 또는 bilateral improvement가 큰 third-party loss를 반복적으로 가림.

## K5 — 독립 반증

**질문:** 메커니즘을 설계하지 않은 evaluator, model 또는 analyst의 공격에도 결과가 살아남는가?

최소 설계:
- blind source reversal;
- independent reimplementation;
- adversarial counterexample generation;
- tuning 중 접근할 수 없는 holdout scenario.

승격 규칙:
최소 하나의 independent attack path 없이는 어떤 claim도 “internal evidence”를 넘어 승격하지 않는다.

## K6 — 통제 특권 vs 기본 참여

**질문:** 위험이 높을 때 일시적인 high-impact control을 제한하면서도 ordinary participation은 보존할 수 있는가?

다음을 분리한다.
- baseline capability/participation;
- reversible safeguard;
- exceptional high-impact privilege.

실험은 safety를 개선하는 과정이 참여를 조용히 permanent subordination으로 바꾸지 않는지 검증해야 한다.

## 교차-kernel 불변량

다음 중 하나라도 aggregate success에 가려지면 후보 메커니즘은 kernel을 통과하지 못한다.

- 한 participant가 의미 있게 이탈할 수 없음;
- 동의 전에 outside option을 의도적으로 훼손함;
- role reversal 시 규칙이 바뀜;
- evaluator가 전략적으로 조작됨;
- 피해받는 third party가 누락됨;
- independent reproduction에서 결과가 사라짐.

## 현재 실험과의 관계

- K1/K2: explicit-exit 및 power-reversal 실험 라인을 확장.
- K3: 여러 실험 전반에 evaluator-independence 및 finite-coverage treatment 추가.
- K4: hidden-stakeholder case를 재사용 가능한 benchmark family로 확장.
- K5: recursive research engine의 promotion gate가 됨.
- K6: coexistence metric의 결론으로 취급하지 않고 별도 governance mechanism으로 시험.

## 해석 경계

positive result는 시험한 환경에서 시험한 mechanism만 지지한다. subjective experience, universal right, universal rationality, coexistence inevitability를 확립하지 않는다.
