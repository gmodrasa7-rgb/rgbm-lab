# C022 외부 검증 체크포인트 v0.1

날짜: 2026-10-03
유형: empirical / operational
판정: C022 UNRESOLVED 유지

원자 결과: 명목상 모델·제공자·아키텍처 수를 독립성 점수로 사용하지 않는다. 알려진 정답이 있는 동일 과제에서 각 노드 정확도, pairwise error correlation, joint-failure rate, correction accuracy를 함께 측정한다.

외부 근거: Kim et al. (ICML 2025)은 350개 이상 LLM을 평가해 한 leaderboard에서 두 모델이 모두 틀릴 때 같은 오답에 동의하는 비율이 60%임을 보고했다. 서로 다른 architecture/provider에서도 높은 오류상관이 관찰됐다.

경계: 낮은 오류상관만으로 correction 향상을 보장하지 않는다. 개별 정확도가 낮을 수 있기 때문이다. 높은 오류상관도 개별 오류율이 극히 낮으면 실질 joint failure가 작을 수 있다.

신규성: ensemble diversity와 algorithmic monoculture 문헌으로 직접 설명 가능하므로 PI 고유 이론으로 승격하지 않는다.

다음 checkpoint: marginal accuracy를 matched한 모델쌍 또는 위원회에서 error correlation 차이가 correction accuracy 차이를 추가 예측하는지 검증한다.

근거: Kim et al., Correlated Errors in Large Language Models, ICML 2025, PMLR 267:30038-30066.
