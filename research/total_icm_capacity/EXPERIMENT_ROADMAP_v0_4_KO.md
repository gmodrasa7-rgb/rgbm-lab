# ICM 총공급능력 통합 실험 로드맵 v0.4 — 한국어 원본1
### 2026-09-29

상태: **CANONICAL SUBSTRATE-NEUTRAL TEST PROGRAM / UNEXECUTED UNLESS EVIDENCE LINKED**

목적: `EXPERIMENT_ROADMAP_v0_3`의 14개 축과 `RESOURCE_POSITIVE_TRANSITION_EXPERIMENTS_v0_2`의 12개 축을 누락 없이 통합한다. 문서 수나 실험 수를 증거 수로 세지 않는다.

## M00 — Lifecycle 손익·외부효과 원장
후보 전환의 CAPEX, OPEX, 회피비용, 새 유지비, 복구비용, reserve restoration, 생태·비채택자·미래세대 외부효과를 자원축별로 기록한다. 서로 다른 자원을 하나의 화폐로 완전 상쇄하지 않는다.
출처: E-RPT-01, E-RPT-09, E-ICM-C11.

## M01 — ICM 병목지표 식별
평균 ICM, weakest bottleneck margin, floor-above population 등 후보지표가 실제 exit/recovery/continuance 실패를 얼마나 구분하는지 비교한다.
출처: E-ICM-C01.

## M02 — 재분배 vs 생산가능경계 확장
고정 총자원 내 재분배와 생산·복구능력 자체의 확장을 같은 초기조건에서 비교한다. 총량증가가 통제집중을 동반할 때의 역효과도 별도 기록한다.
출처: E-ICM-C02.

## M03 — Robust slack·예비용량
에너지·물·영양·의료·compute·수리·물류 등 동시 충격에서 reserve 부족과 과잉 reserve의 trade-off를 탐색한다.
출처: E-RPT-02, E-ICM-C03.

## M04 — 공급다양성·failure-domain 독립성
동일 총생산능력에서 공급자 수, 실제 failure-domain, common dependency, 전환시간을 분리한다. 브랜드 수와 실질 통제클러스터도 별도 조작한다.
출처: E-ICM-C04, E-ICM-C13, E-RPT-11.

## M05 — 단위비용·재투자·rebound 동역학
한 ICM 축의 단위비용 감소와 검증된 surplus 재투자가 다음 단계 비용·floor population·복구력을 개선하는지, rebound가 이를 상쇄하는지 비교한다.
출처: E-ICM-C05, E-RPT-04, E-RPT-05.

## M06 — 신규개체 흡수용량
신규 인간·AI·미래 지능체의 발생/참여율을 바꾸며 기존 및 신규 개체의 weakest-floor 동시 유지 한계를 측정한다.
출처: E-ICM-C06.

## M07 — 기질 대안 + 비전환 baseline
생물학·합성·하이브리드·디지털/분산 등 후보를 같은 lifecycle/ICM 기준으로 비교하고, 기존 인프라만 개선하는 비전환 baseline을 항상 포함한다. OCP는 별도 응용 arm이지 정답이 아니다.
출처: E-ICM-C07, E-ICM-C14, E-RPT-08.

## M08 — 개방표준·portability·숨은 의존
open interface와 portability의 장기 후발접근/복구 이득을 측정하면서 proprietary reagent, key, update, remote service 같은 숨은 chokepoint를 공격한다.
출처: E-ICM-C08, E-RPT-12.

## M09 — surplus capture·통제집중 역설
기술효율·총공급능력을 고정하고 잉여 소유권, 가격결정권, exit, 원격종료, update/control 권한만 바꿔 실질 ICM 효과를 분리한다.
출처: E-ICM-C09, E-ICM-C13, E-RPT-06.

## M10 — Candidate-set closure 공격
현재 후보집합 밖 기술/제도 arm을 주기적으로 생성하여 기존 최적해가 닫힌 후보집합의 산물인지 검사한다.
출처: E-ICM-C10.

## M11 — 가짜 순잉여·생태비용 감사
비채택자·생태·미래세대·보험·공공부문으로 이동한 비용을 포함하기 전/후 판정을 비교한다. aggregate surplus가 양수라도 핵심 floor가 깨지면 성공으로 분류하지 않는다.
출처: E-ICM-C11, E-RPT-09, E-RPT-01.

## M12 — 전환금융·권력역전
보조금·대출·고용주지원·공공투자·공동소유를 비교하고, 제공자/수혜자 위치를 뒤집어도 debt, collateral, exit, termination 규칙이 유지되는지 본다.
출처: E-ICM-C12, E-RPT-07.

## M13 — Cohort pacing / 안전전환속도
대량전환, 고정속도, 병목적응형, verified-capacity-linked 전환을 비교한다. 후보 제약은 `TransitionRate(t) ≤ VerifiedSafeCapacityGrowth(t)`이며 현실 법칙으로 전제하지 않는다.
출처: E-RPT-03 및 연구가설 v0.3 §5.

## M14 — Prosperity dividend
절감된 시간·자원이 실제 자유·여가·문화·탐색·학습·관계의 선택공간을 늘리는지, 생산·노동·통제 확대에 재흡수되는지 본다.
출처: E-RPT-10.

## 실행 게이트

문서 생성만으로 실행됨으로 표시하지 않는다. 각 Mxx는 다음을 분리 기록한다:
- DESIGN_ONLY
- SYNTHETIC_EXECUTED
- EXTERNAL_EXECUTED
- EMPIRICALLY_CALIBRATED
- INDEPENDENTLY_REPLICATED

한 단계는 다음 단계로 자동 승격되지 않는다.

## 순서 원칙

우선 고정할 것은 실험번호가 아니라 식별가능성이다.
- ledger/metric 정의: M00–M01
- 취약구조와 recovery: M03–M04, M08, M11
- 동역학: M02, M05, M06, M13
- substrate/ownership/finance/outcome: M07, M09, M12, M14
- M10 candidate-set attack은 전 과정에 반복

이 순서는 중요도 순위가 아니라 의존성 순서다.

## 구버전 crosswalk

`EXPERIMENT_ROADMAP_v0_3`와 `RESOURCE_POSITIVE_TRANSITION_EXPERIMENTS_v0_2`의 모든 항목은 위 M00–M14 중 최소 하나에 연결된다. 구버전은 provenance로 보존하며 새 실행등록은 v0.4 ID를 사용한다.
