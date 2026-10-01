# Correction Bandwidth 파이프라인 식별 테스트 v0.1

날짜: 2026-10-01
상태: 메커니즘 가설 · operational test · 한국어 원본1
트랙: E — unknown paradox / authority / correction-bandwidth / irreversibility

## 원자 질문

독립적인 오류 검토가 존재한다는 사실만으로 시스템에 실질적인 오류수정 능력이 존재한다고 볼 수 있는가?

## 관찰

오류를 발견하는 단계와 실제 상태를 수정하는 단계 사이에는 여러 권한·시간·정보 경계가 있다. 따라서 검토 건수나 오류 발견률만 측정하면 correction capacity를 과대평가할 수 있다.

## 가설

실질 correction bandwidth는 하나의 단일 검토율이 아니라 다음 직렬 파이프라인의 병목으로 제한된다.

`발견 D → 전달 T → 수용 A → 실제 수정 C → 독립 재검증 V`

최소 operational 변수:
- D: ground-truth 오류 중 독립 검토가 발견한 비율
- T: 발견 오류 중 수정권한 보유자에게 손실 없이 도달한 비율
- A: 도달 오류 중 수정 대상으로 수용된 비율
- C: 수용 오류 중 비가역 deadline 전에 실제 상태가 수정된 비율
- V: 수정되었다고 기록된 건 중 독립 재검증으로 수정이 확인된 비율
- L: 발견부터 검증 완료까지의 지연 분포
- I: L 동안 비가역 피해가 발생한 비율

단순 곱을 보편 법칙으로 주장하지 않는다. 단계 간 의존성이 있으므로 1차 진단에서는 각 conditional transition과 병목단계를 별도로 보고한다.

## 숨은 가정

1. 각 단계의 성공 여부를 독립적으로 관측할 수 있다.
2. '수용됨'과 '실제 수정됨'을 구분할 수 있다.
3. 재검증자가 수정권한자와 공통 실패원인에 완전히 종속되지 않는다.
4. 오류별 deadline/비가역성이 측정 가능하다.

## 경쟁가설

H0: 독립 검토가 충분히 정확하면 downstream 수정률은 별도 핵심변수가 아니다. 발견된 오류는 통상 수정되므로 review accuracy가 correction capacity의 충분한 proxy다.

## 가장 강한 반례

자동 수정 시스템처럼 D 이후 단계가 결정론적으로 연결되고 모든 수정이 원자적으로 적용·검증되는 환경에서는 D가 사실상 전체 correction capacity를 지배할 수 있다. 이 경우 다단계 분해는 설명력보다 측정비용만 늘린다.

## 검증가능 예측

같은 D를 가진 두 시스템에서 T/A/C/V 또는 deadline 구조가 다르면 최종적으로 검증 완료된 오류수정률과 비가역 피해율이 달라져야 한다. 차이가 반복적으로 나타나지 않으면 correction-bandwidth 파이프라인 가설의 강형을 좁힌다.

## 최소비용 가역 test

동일한 planted error 세트를 두 workflow에 넣는다.

- W1: 독립 검토 → 권고만 전달 → 별도 수정권한자 → 독립 재검증
- W2: 동일 검토자/동일 탐지조건 → 검증된 자동수정 → 독립 재검증

D를 가능한 한 맞추고 T/A/C/V/L/I를 각각 기록한다. 최종 correction 차이가 D 차이로만 설명되면 H0 쪽 증거다. D가 유사한데 downstream 병목이 최종 correction과 I를 설명하면 파이프라인 가설을 지지한다.

## claim 유형과 판정

- 논리적 주장: 발견과 수정은 개념적으로 동일 사건이 아니다 — KEEP.
- 메커니즘 주장: 실제 correction capacity가 D→T→A→C→V 병목으로 제한된다 — UNRESOLVED.
- operational 주장: review accuracy 단독 대신 단계별 conditional transition, L, I를 측정해야 한다 — KEEP as test design.
- empirical 주장: 아직 이 문서 자체에는 현실 일반화를 정당화할 독립 경험증거가 없다.

## KILL / MODIFY 조건

넓은 현실 조건에서 D를 통제한 뒤 T/A/C/V/L이 최종 수정 성공과 비가역 피해에 추가 설명력을 거의 주지 않는다면 강한 파이프라인 가설을 KILL 또는 좁은 고위험·다권한 환경으로 MODIFY한다.

## 다음 단일 체크포인트

동일하거나 유사한 오류발견률 아래에서 downstream 권한·전달·수정 지연 차이가 실제 correction outcome을 바꾼 외부 empirical 또는 natural experiment 1개를 찾아 강형을 공격한다.
