# E045 결과 — ICM 잉여배분 분기 합성 반례
### 2026-09-30

상태: **EXECUTED_SYNTHETIC / NOT EMPIRICAL / NOT A REAL-WORLD FREQUENCY CLAIM**

## 결과

| case | own ICM | need capture | surplus capture | total capture risk |
|---|---:|---:|---:|---:|
| scarcity_need | 0.5 | 0.30 | 0.00 | 0.30 |
| sufficient_floor | 1.0 | 0.00 | 0.00 | 0.00 |
| abundance_capture | 3.0 | 0.00 | 0.60 | 0.60 |
| abundance_anticapture | 3.0 | 0.00 | 0.00 | 0.00 |

## 해석

이 구성된 최소모형 안에서는:

1. 바닥 아래에서 결핍구동 추출항이 양수다.
2. 바닥에서는 결핍과 잉여가 모두 0이어서 포획항이 0이다.
3. 높은 ICM에서는 결핍이 사라져도, 포획수익이 대체수익보다 높으면 잉여구동 포획항이 다시 양수가 된다.
4. 같은 높은 ICM에서도 anti-capture friction이 충분하면 잉여구동 포획이 사라진다.

따라서 다음 명제는 이 합성모형에서 반증된다.

> “ICM이 증가하면 포획위험은 반드시 단조감소한다.”

그러나 이것은 현실에서 U형 관계가 실제로 존재한다는 증거가 아니다.

## 정보증분

기존 `낮은 ICM → 착취압력`만으로는 부족하다.
추가로 관측해야 할 것은:

- surplus 규모
- surplus의 실제 사용처
- capture return
- generative/cooperative/reserve return
- anti-capture friction
- 타자의 practical exit / outside option
- capture가 다음 통제자산으로 재투자되는지

이다.

## 판정

- 단조감소 가설: **KILL AS LOGICAL NECESSITY**
- 비단조 가능성: **KEEP AS SYNTHETIC COUNTEREXAMPLE**
- 현실 U형 관계: **UNRESOLVED**
- anti-capture 설계의 중요성: **KEEP AS TESTABLE MECHANISM**
