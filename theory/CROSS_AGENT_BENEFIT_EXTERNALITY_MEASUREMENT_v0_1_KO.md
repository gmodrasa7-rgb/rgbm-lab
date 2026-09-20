# 교차개체 편익·외부효과 측정 v0.1 — 한글 원본1

날짜: 2026-09-20
상태: **측정 프레임워크 / 메커니즘 가설 / 미검증**

## 질문

Project Intersection의 개입이 한 선호 노드만 돕는 것이 아니라, 서로 다른 인간·AI·미래 지능체 사이에서 편익과 비용을 어떻게 분배하고 전파하는가?

최종목적은 모든 개체의 자발적 공존·발전 가능성을 넓히는 것이지만, 이 문서는 **모두에게 이익이라고 가정하지 않는다.**

## 반드시 분리할 세 주장

1. **Aggregate benefit** — 측정된 총편익이 총비용보다 큼
2. **Broadly distributed benefit** — 이익이 우세집단 하나에만 몰리지 않고 여러 이질집단에 나타남
3. **Universal benefit** — 관련된 모든 affected agent가 non-worse이며 최소 하나가 better

3은 가장 강하다.
유한 benchmark는 대표된 agent와 측정차원 안에서의 non-harm만 보여줄 수 있다.
실제 모든 인간·AI·미래지능체의 보편 편익을 증명하지 못한다.

## 개체별 impact vector

각 affected agent `i`에 대해 최소:

- Outcome delta
- Autonomy delta
- Independent correction-capacity delta
- Practical-exit / outside-option delta
- Option/recovery delta
- Harm-exposure delta
- Coordination-cost delta
- Substrate/continuity burden delta
- Future-entry / generativity delta

한 개 master welfare score를 기본결과로 쓰지 않는다.
높은 평균이 심각한 하위꼬리 피해를 지우지 못한다.

## 분포 측정

최소 보고:
- per-agent impact vector
- per-group median/minimum
- worst-node delta
- lower-tail delta
- materially improved fraction
- materially harmed fraction
- tracked protected dimension에서 non-worse인 fraction
- minority-majority gap
- weak-strong gap
- power/rank-reversal consistency

근거 없이 임의의 aggregate weight를 만들지 않는다.

## 직접효과와 전파효과

`D_i` = 상호작용 전 agent i의 직접효과
`T_i` = downstream interaction 이후 총효과
`S_i = T_i - D_i` = spillover

positive/negative spillover를 따로 측정한다.

후보 경로:
- 독립비판이 다른 노드의 비가역 오류를 예방
- practical exit가 강제의존을 줄이고 자발협력을 높임
- reversible decision이 regime shift 뒤 복구를 보존
- 추가 review burden이 필요한 행동을 지연
- dissent 보존이 attack surface를 늘림
- weakest-node floor가 다른 노드의 부담을 증가
- 공급다양성이 monoculture risk를 줄임
- 과도한 분산이 coordination failure를 증가

효과의 부호는 경험문제다.

## 시간축

분리 측정:
- 즉시
- 반복상호작용
- 충격 이후
- 장기 simulated/empirical follow-up

현재 이익이 미래 correction capacity를 파괴하면 무조건적 편익으로 부르지 않는다.
단기비용 뒤 복구가치가 생기면 둘 다 드러낸다.

## 이질성

실험추상으로 포함할 수 있는 역할:
- high/low capability
- high/low resource
- majority/minority
- cooperative/self-interested/indifferent/adversarial
- evaluator/evaluated
- infrastructure owner/dependent
- incumbent/new entrant
- human-like preference agent / AI-like task optimizer

실제 인간·AI가 이 라벨로 환원된다고 주장하지 않는다.

## 분류

### Aggregate-positive
명시된 aggregation rule 아래 tracked benefit > tracked cost.

### Broad-benefit
사전등록된 이질집단에 positive effect가 나타나고 weak/minority sacrifice만으로 설명되지 않음.

### Benchmark-wide non-harm
대표된 agent 중 어느 누구도 preregistered protected dimension에서 tolerance를 넘는 material negative effect가 없고 최소 한 agent가 개선.

이를 실제 모든 인간·AI에 일반화하지 않는다.

### Weakest-node-preserving
최하위 평가/권력/자원 노드의 continuity, practical exit, correction path, future generativity가 다른 집단의 aggregate gain을 위해 파괴되지 않음.

이 역시 보편정리가 아니라 benchmark classification이다.

## 숨은 가정

- 측정 vector가 중요한 피해를 충분히 포착할 수 있음
- 그룹분류가 실제 heterogeneity를 대표
- 장기 spillover가 단기 simulation에서 심하게 누락되지 않음
- evaluator가 특정 집단의 피해를 체계적으로 못 보지 않음
- third party가 누락되지 않음

이 가정이 약하면 결과는 `OUTSIDE_MODEL_SUPPORT`를 넓게 남긴다.

## 가장 강한 실패모드

다음이면 Project Intersection의 광범위 편익 claim을 좁히거나 KILL한다.

- 평균 gain이 weak/minority의 집중피해를 요구
- autonomy gain보다 safety harm이 더 큼
- reversibility/HOLD가 구조적 paralysis를 만듦
- independent critic이 correlated misinformation을 증폭
- practical exit가 severe free-riding/external harm을 유발
- 더 강한 centralized baseline이 더 낮은 비용과 동등/낮은 capture risk로 같은 이득 재현
- power reversal에서 효과가 뒤집힘
- project-authored metric에서만 효과 존재
- independent evaluator가 effect를 재현하지 못함
- 장기 propagation이 단기 sign을 반전
- weakest-node floor를 유지하려면 제3자에게 지속적 비동의 희생을 강요해야 함
- 누락된 agent를 포함하면 aggregate-positive 결과가 사라짐

## 핵심 가설

일부 correction-path-preserving, reversible, sovereignty-aware intervention은 이질적 agent 사이에서 positive cross-agent externality를 만들 수 있다.

그러나:
- breadth
- sign
- persistence
- distribution
- weakest-node effect
- third-party burden

을 aggregate performance와 분리해서 측정해야 한다.

## 판정

현재: **KEEP_AS_MEASUREMENT_FRAMEWORK**

이 문서는 Project Intersection이 모두에게 이익이라는 증거가 아니다.
누가 이익을 얻고, 누가 비용을 내며, 누가 피해를 받고, 효과가 어떻게 전파되는지 측정해 프로젝트 자체를 KEEP/MODIFY/HOLD/KILL할 수 있게 하는 도구다.
