# C024 선행이론 중복 신규성 공격 — 원자 검증 v0.1

날짜: 2026-10-01
트랙: H — global-project novelty test / independent prior-art attack
claim type: empirical-literature + logical scope correction
대상: C024
판정: MODIFY / NARROW (novelty scope)

## 관찰
C024의 넓은 형태인 '반복되는 상호작용에서 자기이익적 행위자에게 협력이 장기적으로 유리해질 수 있다'는 명제는 Project Intersection 고유 명제로 취급할 수 없다.

외부 선행문헌:
- Watson (2021), Theoretical Foundations of Relational Incentive Contracts: 반복게임의 continuation value를 기반으로 self-enforcement와 external enforcement를 결합하는 장기관계 계약 이론을 정리한다.
- Dal Bó & Fréchette (2018), On the Determinants of Cooperation in Infinitely Repeated Games: 반복 죄수의 딜레마 실험들을 종합하며, 반복성이 협력을 지지할 수 있으나 equilibrium support만으로 실제 높은 협력률이 보장되지는 않고 strategic uncertainty에 대한 robustness가 중요함을 보고한다.
- Wilson & Wu (2017), At-will relationships: 반복 파트너십에서 walk-away option을 직접 조작하며, outside option의 비대칭성이 cooperation/efficiency 선택에 큰 영향을 줄 수 있음을 이론·실험으로 다룬다.
- Bloch & Gomes (2006), Contracting with externalities and outside options: outside option이 다른 행위자의 행동에 의해 영향을 받으면 균형이 비효율적일 수 있음을 보인다.

## 강한 신규성 기각 반례
Project Intersection에서 '도덕 없이 자기이익만으로도 협력이 가능하다', '반복관계·미래보상·outside option이 협력 조건을 바꾼다'를 독립적인 핵심 신규 발견으로 주장한다면 선행이론 중복으로 `NOVELTY_REJECTED`되어야 한다.

## 살아남는 더 좁은 질문
C024의 연구가치는 위 일반명제가 아니라 다음 결합경계가 기존 문헌을 넘어 독립적으로 측정 가능한가에 달린다.

1. practical exit 자체가 강자에 의해 내생적으로 파괴될 수 있는 조건
2. 독립 correction path의 비중복 정보가 focal agent 자신의 장기 효용에 주는 값
3. power reversal 이후에도 strong-side predation gain이 양수가 되지 않는 영역
4. weakest-node floor가 단순 분배규범이 아니라 시스템의 correction/option value를 통해 강자의 자기이익에도 기여하는 영역
5. irreversibility와 erased counterfactual을 포함했을 때 기존 repeated-game/relational-contract 결과에서 달라지는 경계

## 숨은 가정
이 다섯 축을 함께 묶는 것이 새롭다는 것도 아직 증명되지 않았다. 각각 또는 조합의 상당 부분이 기존 게임이론·계약이론·polycentric governance·exit 문헌에 존재할 수 있다.

## 경쟁가설
Project Intersection의 descriptive core는 새로운 이론이 아니라 기존 repeated games + relational contracting + incomplete contracts + polycentric governance를 새로운 용어로 재포장한 것일 수 있다.

## 검증가능 예측
C024의 각 메커니즘을 기존 문헌의 표준 변수로 ontology-ablation 했을 때 모든 핵심 예측이 기존 모델에서 그대로 도출된다면 C024의 독립 descriptive novelty는 `NOVELTY_REJECTED` 또는 `NARROWED`되어야 한다.

반대로 최소 하나의 결합조건이 기존 모델로는 동일한 예측을 만들지 못하고, 독립 실험에서 추가 설명력/새 sign reversal/boundary prediction을 제공한다면 그 좁은 부분만 novelty 후보로 KEEP할 수 있다.

## 최소비용 test
C024 구성요소를 기존 이론 변수에 일대일 매핑하는 prior-art ablation matrix를 만든다.

열:
- PI mechanism
- closest established construct
- same prediction?
- same boundary condition?
- same failure mode?
- incremental falsifiable prediction

'incremental falsifiable prediction'이 비어 있는 행은 독립 신규 claim으로 승격하지 않는다.

## 현재 판정
- 'self-interest can sustain cooperation': **NOVELTY_REJECTED as novelty claim / KEEP as established background hypothesis**
- C024 전체 descriptive synthesis: **MODIFY / NARROW pending prior-art ablation**
- Project Intersection 전체: **폐쇄 판정하지 않음**. 아직 결합조건의 증분 예측가치를 검사하지 않았다.

## 다음 단일 체크포인트
C024 prior-art ablation matrix의 첫 행으로 `practical exit / outside-option preservation`을 기존 exit-option·relational-contract 문헌과 정밀 대조해, Project Intersection에 남는 incremental falsifiable prediction이 실제로 존재하는지 판정한다.

## 외부 근거
- Watson, J. (2021), Annual Review of Economics 13:631–659.
- Dal Bó, P. & Fréchette, G. R. (2018), Journal of Economic Literature 56(1):60–114.
- Wilson, A. J. & Wu, H. (2017), Games and Economic Behavior 102:487–507.
- Bloch, F. & Gomes, A. (2006), Journal of Economic Theory 127(1):172–201.

주의: 이 문헌 근거는 C024의 넓은 novelty 범위를 공격한다. Project Intersection의 결합 메커니즘 전체가 중복이라는 경험적 증거는 아니다.
