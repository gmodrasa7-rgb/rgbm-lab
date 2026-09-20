# E042 — ICM 통합 최하위개체 스트레스 모델

상태: 실행가능 synthetic model / 현실 경험증거 아님.

## 목적

기존 E040의 failure-domain independence와 E041의 practical-exit 식별을 복제하지 않는다. E042는 이를 포함해 ICM의 L0~L3, hard floor, institutional recovery, ICM Capture Gap을 하나의 모델에서 결합한다.

행위자:
- P: 최하위 보호개체
- C: 통제자
- R: 독립 복구·검토체
- S: 공급자 집합

시나리오:
S0 정상 → S1 단일통제자 배신 → S2 오판제재 → S3 상관공급실패 → S4 복합충격 → S5 복구·권력역전·재진입.

비교구조:
- A 집중-고효율
- B 분산-휴대가능
- C 하이브리드

모든 구조는 정상상태에서 hard floor를 통과하도록 구성했다. 따라서 baseline부터 실패하는 구조를 일부러 만든 비교가 아니다.

## 판정

authoritative:
- hard-floor pass
- weakest protected floor
- standing/exit/portability/recovery/re-entry

diagnostic only:
- effective ICM scalar
- ICM Capture Gap

한 scalar가 hard-floor fail을 덮을 수 없다.

## 실행

`python e042_icm_stress.py`

고정 기본값:
- seed 20260920
- architecture당 5,000 trial

결과: `RESULT_KO.md`, `RESULT_EN.md`.

## 증거 경계

구조·shock·threshold가 모두 합성이다. 이 실험의 성공은 현실 제도를 입증하는 것이 아니라 ICM 측정구조가 서로 다른 실패를 구분하고 더 강한 반례를 생성할 수 있음을 보이는 것이다.
