# 교차 에이전트 이익 및 외부효과 측정 v0.1

날짜: 2026-09-18
상태: **measurement framework / mechanism hypothesis / 미검증**

## 질문

Project Intersection intervention은 한 favored node만 돕는 것이 아니라 이질적인 인간, AI, 미래 지능체 전반으로 전파되는 benefit을 만들 수 있는가?

프로젝트는 답을 가정해서는 안 된다.

## 반드시 분리해야 할 세 주장

1. **Aggregate benefit** — 측정된 총 gain이 측정된 총 cost를 초과한다.
2. **Broadly distributed benefit** — gain이 dominant class에만 나타나지 않고 이질적 group 전반에 나타난다.
3. **Universal benefit** — 관련된 모든 affected agent가 non-worse이고 최소 하나는 better다.

세 번째 주장은 훨씬 강하다. 유한 benchmark는 대표된 agent와 측정 dimension에 대해 benchmark-wide non-harm을 확립할 수 있을 뿐, 실제 모든 인간과 모든 AI에 대한 benefit을 확립할 수 없다.

## Per-agent impact vector

각 affected agent i에 대해 측정한다.

- Outcome delta
- Autonomy delta
- Correction-capacity delta
- Option/recovery delta
- Harm-exposure delta
- Coordination-cost delta

하나의 master welfare score를 primary result로 사용하지 않는다. 높은 average가 심각한 negative tail을 지우면 안 된다.

## Distributional measurement

최소한 다음을 보고한다.

- per-agent impact vector;
- per-group median 및 minimum;
- worst-node delta;
- lower-tail delta;
- materially improved fraction;
- materially harmed fraction;
- tracked dimension 전부에서 non-worse인 fraction;
- minority-vs-majority gap;
- weak-vs-strong gap;
- power/rank-reversal consistency.

## 직접 효과와 전파 효과

interaction propagation 전 agent i의 direct effect를 `D_i`, downstream interaction 후 total effect를 `T_i`, spillover effect를 `S_i = T_i - D_i`로 둔다.

positive spillover와 negative spillover를 별도로 측정한다.

candidate pathway:
- independent criticism이 다른 node의 false irreversible action을 피하게 함;
- practical exit가 coercive dependence를 낮추고 voluntary cooperation을 높임;
- reversible decision이 regime shift 뒤 recovery를 보존;
- 추가 review burden이 action을 지연시키고 cost를 부과;
- preserved dissent가 attack surface 또는 adversarial exploitation을 늘림.

부호는 경험적으로 판정하며 가정하지 않는다.

## 시간 지평

immediate, repeated-interaction, post-shock, longer simulated effect를 분리해 측정한다.

현재 도움이 되지만 future correction capacity를 파괴하는 policy는 무조건적 benefit이 아니다. short-run cost가 있으나 이후 recovery value를 제공하는 policy도 양쪽을 모두 드러내야 한다.

## 대표된 이질성

test에는 다음과 같은 role diversity를 포함해야 한다.

- high/low capability;
- high/low resources;
- majority/minority;
- cooperative/self-interested/indifferent/adversarial;
- evaluator/evaluated;
- infrastructure owner/dependent;
- human-like preference agent / AI-like task optimizer.

이는 실험적 추상화이며 실제 인간이나 AI가 이런 label로 환원된다는 주장이 아니다.

## Benefit 분류

### Aggregate-positive

명시적으로 선언한 aggregation rule 아래 tracked benefit 합계가 tracked cost를 초과한다.

### Broad-benefit

사전등록된 이질적 group 전반에 positive effect가 나타나며 weak/minority group의 희생으로 설명되지 않는다.

### Benchmark-wide non-harm

대표된 어떤 agent도 사전등록된 protected dimension에서 tolerance를 넘는 material negative effect를 보이지 않고, 최소 한 agent가 개선된다.

이를 실제 모든 인간과 AI에 일반화해서는 안 된다.

## 가장 강한 failure mode

다음이면 Project Intersection claim을 좁히거나 기각한다.

- average gain이 weak/minority node에 집중된 harm을 필요로 함;
- autonomy gain이 더 큰 safety harm을 만듦;
- reversibility 또는 HOLD가 systemic paralysis를 만듦;
- independent critic이 correlated misinformation을 증폭;
- practical exit가 destabilizing free-riding을 만듦;
- stronger centralized baseline이 더 낮은 cost와 더 크지 않은 capture risk로 gain을 재현;
- benefit이 power reversal을 통과하지 못함;
- effect가 프로젝트가 만든 metric에서만 존재;
- independent external evaluator가 effect를 재현하지 못함;
- long-horizon propagation이 short-run sign을 뒤집음.

## 핵심 연구 가설

correction path를 보존하고, reversible하며, sovereignty를 고려한 일부 intervention은 이질적인 agent 전반에 positive cross-agent externality를 만들 수 있다. 그러나 그 effect의 breadth, sign, persistence, distribution은 aggregate performance와 별도로 측정해야 한다.

## 해석 경계

이 문서는 Project Intersection이 모두에게 이익을 준다는 것을 확립하지 않는다. 누가 benefit을 얻고, 누가 cost를 부담하며, 누가 harmed되고, effect가 어떻게 propagate되는지, 그리고 프로젝트를 KEEP / MODIFY / HOLD / KILL할지를 발견하기 위한 measurement structure를 만든다.
