# E046 — 잉여-목적 증폭 최소 합성실험

상태: **EXECUTED_SYNTHETIC / STRUCTURAL COUNTEREXAMPLE / NOT EMPIRICALLY CALIBRATED**

## 질문

같은 ICM 잉여가 있으면 사용방향도 자동으로 정해지는가?

## 최소모형

행동군:
- reserve
- generate
- mutual
- capture
- private

각 행동에는 목적값 score가 있다.

`allocation = surplus를 최고 score 행동에 배분`

동점이면 균등분할한다.

이것은 실제 인간/AI 목적함수의 추정모형이 아니다.
**surplus quantity와 allocation direction을 논리적으로 분리할 수 있는지**만 검사한다.

## 조작

1. 동일 surplus=2.0에서:
   - capture score 최고
   - generate score 최고
   - mutual score 최고
2. capture-high topology를 유지한 채 surplus를 5.0으로 증가.
3. surplus=5.0을 유지하고 capture score에 friction을 적용해 generate보다 낮게 만듦.

## 사전예측

- 동일 surplus라도 topology가 바뀌면 방향이 바뀌어야 한다.
- topology가 같으면 surplus 증가는 같은 방향의 절대 allocation을 늘려야 한다.
- capture friction만으로 방향이 generate로 전환될 수 있어야 한다.

결과: `RESULT_KO.md`.
