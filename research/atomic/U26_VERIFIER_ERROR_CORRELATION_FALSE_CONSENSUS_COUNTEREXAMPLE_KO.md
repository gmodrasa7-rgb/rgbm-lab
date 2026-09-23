# U26 — 반례: 명목상 독립 검증가능성이 같아도 verifier 오류 상관이 false consensus와 복구 optionality를 바꿀 수 있다

## 원자단위
반례 1개. 주장 유형: 논리/synthetic + mechanism candidate. 현실 경험검증이 아니다.

## 관찰
U25는 정보 내용·식별가능성이 같아도 검증경로의 failure-domain 독립성이 복구 optionality를 바꿀 수 있음을 보였다. 그러나 물리적·운영적으로 분리된 verifier 여러 개가 존재한다는 사실만으로 그들의 오류가 독립이라는 결론은 나오지 않는다.

## 가설
정보 내용·식별가능성·명목상 독립 검증가능성과 verifier 수가 동일하면 동일한 합의 규칙 아래 복구 optionality도 동일하다.

## 숨은 가정
서로 다른 verifier가 물리적·운영적으로 분리되어 있으면 오류도 충분히 독립적이며, 공통 학습자료·모델 계보·특징추출 규칙·평가 blind spot이 오류 상관을 만들지 않는다고 가정한다.

## 경쟁가설
verifier의 개별 성능과 명목상 독립성까지 같아도 오류의 결합분포가 다르면 같은 오류가 동시에 발생하는 빈도와 false consensus 위험이 달라져 비가역 복구 후 남는 optionality가 달라질 수 있다.

## 가장 강한 반례
A와 B는 동일한 관측 e, 후보 원인 F2/F3, 복구행동 R2/R3, deadline, verifier 2개, 합의 규칙을 가진다. 각 verifier의 장기 주변오류율(marginal error rate)도 동일하다고 둔다. 두 시스템 모두 verifier들은 별도 프로세스·별도 하드웨어에서 실행되어 한 verifier의 런타임 고장이 다른 verifier를 직접 중단시키지 않는다. 차이는 오류의 결합구조뿐이다.

A의 v1/v2는 서로 다른 학습·교정 원천과 특징계보를 사용하여 특정 blind spot의 오류가 강하게 결합되지 않는다. 실제 상태가 F3인 시험사례에서 v1만 F2로 오판하고 v2는 F3를 반환한다. 불일치 규칙이 발동해 비가역 R2를 보류하고 독립 fallback 측정을 수행하여 deadline 전에 R3로 복구한다.

B의 v1/v2는 겉으로는 별도 verifier지만 동일한 학습자료 계보와 동일한 누락 특징 φ에 의존한다. 같은 F3 시험사례에서 φ blind spot 때문에 둘 다 F2를 반환한다. 합의 규칙은 이를 독립된 2표의 일치로 받아들여 R2를 실행하고, R2가 비가역적으로 R3 경로를 제거한다. 따라서 verifier 수, 런타임 분리, 개별 주변오류율, 관측정보, 식별문제와 의사결정 규칙이 같아도 오류 상관만으로 false consensus와 실패 후 reachable recovery set이 달라질 수 있다.

## 반례의 약점
이 반례는 공통 학습원천이 언제나 높은 오류 상관을 만든다고 증명하지 않는다. 또한 A의 한 사례 성공과 B의 한 사례 실패는 현실 발생률을 추정하지 않는다. 핵심은 명목상 독립성과 개별 정확도만으로 joint error structure를 식별할 수 없다는 논리적 한계다. 높은 상관도 두 verifier가 동시에 옳은 경우에는 비용을 만들지 않을 수 있으며, 이질적 verifier도 공통 현실센서나 공통 전처리에 의해 다시 결합될 수 있다.

## 검증 가능한 예측
개별 verifier의 주변오류율을 고정한 synthetic ensemble에서 pairwise/joint error correlation만 증가시키면, 동일한 k-of-n 합의 규칙 아래 false-consensus 빈도와 비가역 오행동 후 복구경로 손실이 증가하는 구간이 존재한다. 반대로 상관을 낮춰도 verifier 지연·이질성 비용 때문에 항상 전체 성능이 개선되지는 않는다.

## 최소비용 실험
F2/F3 이진 상태와 R2/R3 비가역 행동을 가진 작은 Monte Carlo 또는 완전열거 모델을 만든다. 각 verifier의 주변오류확률 p는 동일하게 고정하고, joint error coupling만 독립→양의 상관으로 변화시킨다. 동일한 2-of-2 또는 k-of-n 규칙에서 false consensus, fallback 호출, deadline 전 복구율, 비가역 경로손실을 비교한다. 이는 synthetic 검증이며 현실 일반화에는 별도 empirical calibration이 필요하다.

## 판정
- 동일 verifier 수 + 명목상 독립성 + 동일 개별 정확도 ⇒ 동일 optionality: **KILL**
- verifier 수·런타임 분리·개별 정확도: **KEEP (제한적 기술자)**
- joint error correlation·공통 학습/특징 계보·false-consensus 위험: **KEEP (mechanism candidate)**
- verifier 다양성이 클수록 항상 안전: **KILL**
- 현실 시스템의 오류상관 및 효과크기: **HOLD (empirical)**

## 체크포인트
다음 단일 작업: verifier의 오류 상관구조까지 동일하지만, 합의 실패·불일치 발생 후 독립 fallback 경로의 존재/비가역 행동 전 veto 가능성 차이만으로 optionality가 갈리는 반례 1개를 구성한다.
