# ICM Outside Option 외부 타당성 공격 v0.1

날짜: 2026-10-01
상태: 원자 외부 empirical critique / 한국어 원본1
트랙: H — 가장 강한 반례·독립 외부검증
선행: `theory/ICM_OUTSIDE_OPTION_CAPTURE_MEDIATION_TEST_v0_1_KO.md`

## 유형 경계
외부 경험증거를 이용한 메커니즘 공격이다. 노동시장 결과를 인간·AI·미래 지능체 전체의 일반법칙으로 승격하지 않는다.

## 외부 사례
Caldwell & Oehlsen, *Outside Options and Labor Supply: Evidence from the Gig Economy*, NBER Working Paper 35626 (2026).

연구는 Uber 운전자 대상 무작위 pay experiment와 경쟁 플랫폼 접근의 natural experiment를 결합한다. 보고된 결과에서 경쟁 플랫폼 하나에 대한 접근은 firm-specific labor-supply elasticity를 거의 두 배로 높이고, 추정 monopsony markdown을 약 68%에서 약 50%로 낮춘다.

원천: https://www.nber.org/papers/w35626
DOI: 10.3386/w35626

보조 대조:
Johnson, Lavetti & Lipsitz, *The Labor Market Effects of Legal Restrictions on Worker Mobility* (JPE 2025; NBER 31929)는 noncompete enforceability 증가가 mobility와 earnings를 낮추며, outside option 축소를 임금 경로로 제시한다.
원천: https://www.nber.org/papers/w31929

## 관찰
outside option의 현실적 변화가 실현된 appropriation/markdown과 함께 변할 수 있다는 외부 증거는 존재한다. 따라서 선행 설계의 “outside option이 아무 추가 정보도 주지 않는다”는 가장 강한 null에는 불리한 증거다.

그러나 이 사례는 고용주가 포획·억제에 투입한 행동량(CaptureInvestment)을 직접 식별하지 않는다. markdown 감소는 노동공급 탄력성/전환 가능성 증가만으로도 발생할 수 있다.

## 가설 판별
- H1: outside option 강화 → 포획투자 자체 감소.
- H2: 포획투자는 유지될 수 있으나 성공률/실현 피해 감소.

현재 외부 사례는 **H1과 H2를 판별하지 못한다**. 특히 markdown 감소를 CaptureInvestment 감소로 읽으면 결과변수에서 행위변수로 claim-type/causal-path leakage가 발생한다.

## 강한 반례
고용주가 noncompete, retention pressure, exclusivity, surveillance 또는 기타 이동억제 투자를 그대로 유지하거나 오히려 늘리면서도 경쟁 플랫폼 접근 때문에 markdown만 감소한다면 H1 강형은 실패하고 H2가 살아남는다.

## 검증가능 예측
H1이 맞다면 outside option의 외생적 개선 직후, 제재·수요·surplus를 통제한 상태에서 고용주의 이동억제/포획 행동 빈도·강도·비용이 감소해야 한다.

H2가 맞다면 그러한 행동은 감소하지 않아도 worker switching elasticity, exit 실행, markdown 또는 weakest-node loss가 개선될 수 있다.

## 최소비용 다음 test
outside option에 외생 충격이 있으면서 **고용주의 행위변수**도 관측되는 natural experiment 1개를 찾는다. 우선 측정 후보는 noncompete 사용/집행, no-poach, exclusivity, retention counteroffer, poaching suppression이다. outcome-only 연구는 H1 지지로 세지 않는다.

## 판정
- “outside option이 realized capture/harm에 영향을 줄 수 있다”: **외부 경험증거와 정합 / 범위 제한**.
- “outside option이 CaptureInvestment 자체를 억제한다” H1: **UNRESOLVED**.
- H2: **생존**. 현재 외부 사례만으로 KEEP 승격하지 않는다.

## 다음 단일 체크포인트
outside option 외생충격 전후의 employer capture/constraining conduct를 직접 관측한 empirical/natural-experiment 연구 1개로 H1을 판별한다.


## 2026-10-03 persistence checkpoint
- 경험적 delta: noncompete 제거 및 reputation portability 개입은 실제 switching을 증가시킨다.
- 판정: 명목상 exit 허용을 practical exit의 충분한 대리변수로 쓰는 강형은 KILL. 범도메인 C002b는 UNRESOLVED, 신규성은 기존 switching-cost/lock-in 이론 때문에 NARROW.
- 근거: Cowgill·Freiberg·Starr (2026) 약 14,000 job-offer field experiment; Ciotti·Hornuf·Stenzhorn (2025) online-labor lab-in-the-field.
- 다음 checkpoint: welfare/IR을 가능한 한 고정하고 switching friction만 외생변화시킨 현실 연구에서 practical-exit의 incremental failure-detection value를 검증.
