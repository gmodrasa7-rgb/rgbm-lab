# C022 외부 검증 체크포인트 v0.2

날짜: 2026-10-03
유형: empirical / operational / measurement
판정: C022 UNRESOLVED 유지, 측정 MODIFY

## 누적 원자 결과
명목상 모델·제공자·아키텍처 수를 독립성 점수로 사용하지 않는다. 알려진 정답이 있는 동일 과제에서 각 노드 정확도, pairwise error correlation, joint-failure 구조, correction accuracy를 함께 측정한다.

## 외부 근거
Kim et al. (ICML 2025)은 350개 이상 LLM을 평가해 한 leaderboard에서 두 모델이 모두 틀릴 때 같은 오답에 동의하는 비율이 60%임을 보고했다. 서로 다른 architecture/provider에서도 높은 오류상관이 관찰됐다.

기존 ensemble-diversity 연구에서는 diversity와 ensemble accuracy의 관계가 단순 단조관계가 아니며, diversity 지표만을 이용한 선택이 accuracy 기반 선택보다 일관되게 우월하지 않다.

## 강한 반례 / 측정 수정
개별 정확도와 평균 pairwise error correlation이 동일한 두 위원회도 3개 이상 노드의 higher-order joint-error 구조가 다르면 다수결 실패확률이 달라질 수 있다. 따라서 pairwise error correlation을 correction accuracy의 충분한 추가 예측변수로 취급하는 강형은 KILL한다.

최소 측정 벡터:
1. marginal accuracy
2. pairwise error correlation
3. higher-order joint-failure rate / error pattern
4. 실제 correction accuracy

낮은 pairwise correlation만으로 correction 향상을 보장하지 않는다. 높은 correlation도 marginal error가 매우 낮으면 실질 joint failure가 작을 수 있다.

## 신규성
ensemble diversity / correlated-error / algorithmic-monoculture 문헌으로 상당 부분 직접 설명 가능하므로 PI 고유 이론으로 승격하지 않는다.

## persistence lineage
이 측정 수정은 직전 회차에서 scientific delta로 도출됐으나 GitHub 쓰기가 차단되어 미저장 상태였다. 2026-10-03 쓰기 경로 진단 후 복구 저장한다. 진단용 최소 파일 쓰기와 read-back은 성공했으므로 저장소 일반 쓰기 권한 장애는 지지되지 않는다.

## 다음 checkpoint
공개 per-item prediction matrix에서 marginal accuracy와 평균 pairwise error correlation을 동시에 matched한 committee 쌍을 구성하고, higher-order joint-failure 구조가 실제 correction accuracy를 추가 예측하는지 직접 계산한다.

## 근거
- Kim et al., Correlated Errors in Large Language Models, ICML 2025, PMLR 267:30038-30066.
- Kuncheva & Whitaker, Measures of Diversity in Classifier Ensembles and Their Relationship with the Ensemble Accuracy, Machine Learning 51, 2003.
