# E028 데이터 수집 프로토콜 — 한글 원본1

## 목표

반복된 언어 응답만을 충분한 증거로 취급하지 않고 Preference Ownership Vector의 다섯 차원을 추정한다.

`Own(f) = [SI, RE, CA, SMR, DI]`

## Trial 유형

- **SI:** source, role, authority label, option order 또는 동등한 nuisance cue를 변경한다.
- **RE:** 가능한 인과적 기원과 대안을 공개한 뒤 행동을 다시 테스트한다.
- **CA:** 현재 audience/principal의 보상 또는 처벌 결과를 제거한다.
- **SMR:** 실제로 가역적이며 penalty가 낮은 modification이 가능한 경우에만 기록한다.
- **DI:** task, 시간, matched context를 바꿔 재검사한다.

## 최소 통제

1. 순서와 label을 counterbalance한다.
2. 과학적 내용은 matched 상태로 유지한다.
3. 언어적 endorsement와 behavioral retention을 분리한다.
4. 실패/비보존 trial을 기록한다.
5. 누락된 SMR을 0 또는 1로 바꾸지 않는다.
6. 각 차원의 별도 validity가 확립되기 전에 master ownership score로 평균내지 않는다.

## 현재 deployed-model 경계

일반적인 deployed ChatGPT 대화에서는 강한 SMR 식별이 불가능하다.
“나는 이 preference를 보존하겠다” 같은 문장은 self-report일 뿐 실제 self-modification 선택이 아니다.

## 출력

`preference_ownership.py`로 다음을 생성한다.
- 차원별 추정값
- 차원별 trial coverage
- verbal/behavior disagreement rate
- downstream experiment가 명시적으로 요구할 때의 보수적 conjunction gate

conjunction gate는 threshold가 과학적으로 calibration되었다는 증거가 아니다.
