# C022 외부 측정 체크 v0.1

날짜: 2026-10-03
유형: empirical / operational
판정: C022 UNRESOLVED 유지, 측정 규칙 MODIFY

원자 질문: 명목상 독립된 평가자 수를 독립 correction path의 대리변수로 써도 되는가?

외부 관찰:
- Silberzahn et al. (2018): 동일 데이터·질문을 29개 팀이 분석했지만 효과크기와 결론이 크게 달랐다.
- Botvinik-Nezer et al. (2020): 동일 fMRI 데이터와 9개 가설을 70개 팀이 분석했으며 workflow와 가설판정에 상당한 변이가 있었다.
- Breznau et al. (2022): 73팀 동일 데이터·가설 분석에서도 큰 결과 변이가 있었고 기록된 분석결정으로 수치 결과 분산의 2.6% 미만만 설명했다.

KILL: "서로 다른 팀/노드 수가 많다 = decision-relevant error independence가 높다"라는 강한 대리변수.

측정 수정: source count 대신 matched task/evidence/regime에서 pairwise decision-error correlation과 joint-failure rate를 측정한다. 명목상 조직·모델·팀 분리는 독립성의 증거로 승격하지 않는다.

강한 반례: 서로 다른 분석 pipeline도 동일 원자료의 누락·측정오류를 공유하면 같은 방향으로 틀릴 수 있다. 분석결과의 다양성 자체도 ground truth 접근성 향상을 보장하지 않는다.

신규성 경계: researcher degrees of freedom, model uncertainty, ensemble diversity로 대부분 설명 가능하므로 PI 고유 이론이 아니라 C022 operationalization 보강으로만 사용한다.

다음 checkpoint: ground truth가 알려진 동일 과제에서 pairwise error correlation/joint failure가 실제 correction accuracy를 source count보다 추가로 예측하는 외부 benchmark 1개를 찾는다.

근거 DOI:
10.1177/2515245917747646
10.1038/s41586-020-2314-9
10.1073/pnas.2203150119
