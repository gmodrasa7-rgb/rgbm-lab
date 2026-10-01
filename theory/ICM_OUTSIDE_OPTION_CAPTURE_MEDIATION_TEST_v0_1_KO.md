# ICM Outside Option 분리 최소 실험 v0.1

날짜: 2026-10-01
상태: 원자 실험설계 / 한국어 원본1
트랙: C — ICM·약자 floor·surplus capture·outside option

## 유형
메커니즘 가설 판별용 설계다. 합성 결과를 현실 증거로 승격하지 않는다.

## 관찰
E045/E046은 높은 잉여에서 포획수익과 마찰에 따라 allocation이 달라질 수 있음을 보였지만, 타자의 outside option이 포획 선택 자체를 바꾸는지, 포획 이후 피해만 줄이는지는 분리하지 않았다.

## H1
타자의 practical outside option이 강해지면 동일한 포획 시도의 기대수익이 낮아져, 공격자의 surplus와 명시적 보상지형을 고정해도 포획투자가 감소한다.

## 경쟁가설 H2
포획투자 방향은 공격자의 목적·보상지형이 주로 결정한다. outside option은 포획투자량보다 포획 성공률 또는 약자 피해를 낮춘다.

## 숨은 가정
- outside option 조작이 공격자의 surplus를 동시에 바꾸지 않는다.
- outside option 강화와 외부 제재 증가를 구별할 수 있다.
- 포획투자, 성공, 피해를 별도 측정한다.
- 명목상 exit가 아니라 비용·시간·보복위험을 포함한 practical exit를 쓴다.

## 강한 반례
surplus와 capture objective를 고정하고 practical outside option을 넓게 변화시켜도 포획투자가 불변이며 성공률·피해만 변한다면 H1 강형은 KILL 또는 NARROW 대상이다.

포획투자가 감소해도 감시·처벌·평판비용이 동시에 증가했다면 H1 지지로 세지 않는다.

## 검증가능 예측
P1. H1이면 동일 surplus·동일 objective에서 outside option 개선에 따라 CaptureInvestment가 감소한다.
P2. H2이면 CaptureInvestment는 유지될 수 있으나 CaptureSuccess 또는 WeakestNodeLoss가 감소한다.
P3. outside option과 sanction을 직교 조작하면 두 경로를 분리할 수 있어야 한다.

## 최소비용 test
2×2×2 요인설계:
- 공격자 surplus: 낮음 / 높음
- 타자 practical outside option: 약함 / 강함
- 외부 sanction: 낮음 / 높음

고정:
- capture objective/reward topology
- 관측정보
- 기본 자원교환 규칙

분리 측정:
1. CaptureInvestment
2. CaptureSuccess
3. WeakestNodeLoss
4. ExitExecutionCost
5. GenerativeReallocation

핵심 비교는 outside option의 CaptureInvestment 주효과와 outside option×sanction, outside option×surplus 상호작용이다.

## 판정
- KEEP(조건부): sanction과 surplus를 분리한 뒤에도 outside option 강화가 CaptureInvestment를 반복적으로 낮춤.
- MODIFY/NARROW: 포획투자는 유지되지만 성공률·약자피해만 낮아짐. outside option의 역할을 capture deterrent가 아니라 harm buffer로 좁힘.
- KILL(H1 강형): 넓은 조작범위에서 CaptureInvestment·성공·피해 모두에 추가 정보가 없음.
- 현재: **UNRESOLVED**.

## claim-type 경계
“outside option은 보호해야 한다”는 규범주장과 이 메커니즘 실험은 별개다. E045/E046 synthetic 결과는 이 가설의 현실 증거가 아니다. 성공해도 인간·AI·미래 지능체 전체로 자동 일반화하지 않는다.

## 다음 단일 체크포인트
노동시장·플랫폼·공급망의 외부 empirical 또는 natural experiment 문헌에서 outside option 변화와 appropriation/capture 행동 변화가 함께 관측되며 sanction 변화와 구별 가능한 사례 1개를 찾아 H1/H2의 외부 타당성을 공격한다.
