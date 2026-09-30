# E045 — ICM 잉여배분 분기 합성 반례

상태: **EXECUTED_SYNTHETIC / STRUCTURAL COUNTEREXAMPLE / NOT EMPIRICALLY CALIBRATED**

## 질문

`own ICM`이 높아질수록 포획위험이 반드시 단조감소하는가?

## 모형

ICM floor를 `F=1`로 둔다.

- `shortage=max(0,F-own_icm)`
- `surplus=max(0,own_icm-F)`
- `need_capture=shortage × max(0, need_return - anti_capture_friction)`
- `surplus_capture=surplus × max(0, capture_return - alt_return - anti_capture_friction)`
- `capture_risk=need_capture+surplus_capture`

이 식은 현실 추정식이 아니다.
두 서로 다른 메커니즘이 공존할 때 단조감소가 논리적으로 필연인지 검사하는 최소 합성 반례다.

## 사전 판정

- 결핍 case에서 need-capture > 0 가능.
- floor case에서 두 항 모두 0.
- 풍요 case에서 capture_return > 대체수익이면 surplus-capture > 0 가능.
- 같은 풍요 case라도 anti-capture friction이 충분하면 surplus-capture는 0이 되어야 함.

## 실행

`python e045_icm_surplus_bifurcation.py`

결과: `RESULT_KO.md`, `RUN_RECORD.json`.
