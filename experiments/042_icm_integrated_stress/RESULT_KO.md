# E042 결과 — ICM 통합 최하위개체 스트레스 모델

상태: **synthetic identification stress test / 현실추론 금지**  
실행: seed 20260920, 구조별 5,000회.

## 질문

ICM 4층·hard floor가 단순 평균과 다른 실패를 실제로 구분하는가?

## 핵심 결과

| 구조 | S0 hard-pass | S1 통제자배신 | S2 오판제재 | S3 상관공급실패 | S4 복합충격 | S5 복구후 hard-pass |
|---|---:|---:|---:|---:|---:|---:|
| A 집중-고효율 | 1.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| B 분산-휴대가능 | 1.000 | 1.000 | 1.000 | 0.945 | 0.000 | 1.000 |
| C 하이브리드 | 1.000 | 0.391 | 1.000 | 1.000 | 0.000 | 0.001 |

S4 복합충격에서는 세 구조 모두 hard floor를 통과하지 못했다. 따라서 이 toy model에서 “어떤 구조도 완전 안전”이라는 결론은 나오지 않는다.

S5에서:
- A restoration 평균 0.322 / re-entry 0.000
- B restoration 평균 0.853 / re-entry 0.495
- C restoration 평균 0.751 / re-entry 0.266

## ICM Capture Gap

S1 평균:
- A 0.533
- B 0.083
- C 0.238

S5 평균:
- A 0.836
- B 0.095
- C 0.318

이 지표는 전체 capacity 변화와 weakest-node effective ICM 변화의 괴리를 보여주는 탐색값이다. hard-floor 판정을 대체하지 않는다.

## 가장 중요한 관찰

1. 모든 구조를 S0에서 hard-floor PASS하도록 맞췄지만 shock response는 크게 달랐다.
2. 높은 정상상태 capacity만으로 single-controller betrayal 저항성이 보장되지 않았다.
3. 분산/portability 가정은 S1~S3에서 유리했지만 S4 combined shock에서는 실패했다.
4. 복구는 technical recovery만으로 충분하지 않았다. review independence, institutional recovery, re-entry, power-reversal symmetry가 함께 필요했다.
5. 따라서 ICM은 resource stock보다 counterfactual recovery/reachability를 측정해야 한다는 내부 가설을 구분하는 도구로 작동했다.

## 음성·제한 결과

- B도 S4에서는 hard floor 0.0이므로 분산구조가 자동 안전하다는 결론은 KILL.
- C는 S5 restoration 평균이 높아도 exit/portability floor가 남아 hard-pass가 거의 0이었다. 평균복구가 hard floor 실패를 가릴 수 있음을 보여주는 의도된 검증사례다.
- 모든 결과는 parameter construction에 의존한다. 현실 인간/AI/기관의 확률로 사용하면 안 된다.

## 다음 kill test

1. architecture parameter를 외생 고정하지 않고 비용 제약 아래 최적화.
2. centralized 구조에도 강한 independent review/portable reserve를 부여해 B/C 우위를 공격.
3. attacker가 metric을 학습해 ICM score를 Goodhart하는 조건 추가.
4. P 하나가 아니라 여러 weakest protected nodes와 resource collision 추가.
5. S5에서 compensation과 delayed re-entry의 장기 효과 추가.
