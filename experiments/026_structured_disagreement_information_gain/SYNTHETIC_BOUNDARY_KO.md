# E026 합성 메커니즘 경계 — 한글 원본1

실행 가능한 benchmark `e026_independence_sweep.py`는 E026의 좁은 부분만 테스트한다.

- 체계적인 lineage bias
- 상관된 오류
- regime shift
- 독립 static pooling
- 실패 지속성과 false correction

live debate 또는 Cross-Reasoning에 보너스를 부여하지 않는다.
현재 structured-toy arm은 수치적으로 independent static pool arm과 동일하다. 따라서 이 toy는 “상호작용 자체가 생성적이다”라는 주장을 지지할 수 없다.

테스트할 수 있는 것:
- 명목상 많은 동일 lineage sample이 common-mode bias에 계속 취약한가
- 일부 shift에서 독립 lineage sampling이 그 실패를 줄일 수 있는가
- 독립성이 false correction도 만들기 때문에 비용이 있는가

여전히 실제/모델 기반 평가가 필요한 것:
- 자유형 debate 대 structured disagreement
- live interaction 대 matched static pooling
- source-lineage reversal
- evaluator independence
- 숨은 가정과 반례의 품질
- 하나의 controller가 동일한 independent search를 내부적으로 시뮬레이션할 수 있는가

양의 합성 결과가 지지하는 것은 메커니즘 가능성뿐이며 현실 시스템의 C005/C010을 지지하지 않는다.
