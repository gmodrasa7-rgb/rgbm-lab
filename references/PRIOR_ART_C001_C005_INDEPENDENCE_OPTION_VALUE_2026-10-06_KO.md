# C001/C005 선행연구 감산 — 독립 정보·오류경로·옵션가치

- 날짜: 2026-10-06
- 상태: **PRIOR-ART NARROWING / PROJECT EMPIRICAL SUPPORT 증가 없음**
- 대상: C001 Independent-node option value, C005 Effective independence
- 목적: 이미 알려진 메커니즘을 Project Intersection 고유 신규성에서 제거하고, 남는 검증잔차만 명시한다.

## 1. 선행연구에서 이미 알려진 부분

### A. 정보 자체의 의사결정 가치
David Blackwell의 실험 비교 이론은 더 informative한 신호구조가 의사결정 문제에서 더 높은 달성가능 가치를 제공할 수 있음을 형식화했다.

- Blackwell, D. (1951), "Comparison of Experiments", Proceedings of the Second Berkeley Symposium, pp. 93–102.
- Blackwell, D. (1953), "Equivalent Comparisons of Experiments", Annals of Mathematical Statistics 24(2):265–272. DOI: 10.1214/aoms/1177729032.

따라서 **비중복 정보원이 의사결정 가치를 가질 수 있다**는 일반 명제 자체는 C001의 신규성이 아니다.

### B. 불확실성 + 비가역성의 옵션가치
irreversible action이 미래 정보 취득 가능성을 제거할 때 기다림·가역성 보존에 옵션가치가 생길 수 있다는 구조는 real-options / quasi-option-value 문헌의 오래된 결과다.

- Pindyck, R. S. (1991), "Irreversibility, Uncertainty, and Investment", Journal of Economic Literature 29(3):1110–1148.
- Dixit, A. K. & Pindyck, R. S. (1994), Investment under Uncertainty.

따라서 **미래 불확실성 아래 비가역 제거보다 옵션을 보존하는 것이 가치있을 수 있다**는 일반 구조도 C001의 신규성이 아니다.

### C. 예측기 다양성과 ensemble error
Krogh & Vedelsby는 ensemble 구성원 간 disagreement/ambiguity가 평균 개별오차와 ensemble 오차 사이의 관계에 직접 들어감을 보였다.

- Krogh, A. & Vedelsby, J. (1994/1995), "Neural Network Ensembles, Cross Validation, and Active Learning", Advances in Neural Information Processing Systems 7, pp. 231–238.
- 원문: https://proceedings.neurips.cc/paper_files/paper/1994/file/b8c37e33defde51cf91e1e03e51657da-Paper.pdf

따라서 **서로 다른 오류를 내는 복수 예측기의 조합이 단일 예측기보다 나아질 수 있다**는 기본 메커니즘은 C005의 신규성이 아니다.

### D. 명목상 독립 != 실제 오류 독립
N-version programming 실험에서는 같은 명세로 독립 개발한 27개 프로그램의 동시 실패가 통계적 독립을 가정했을 때보다 훨씬 많이 관측됐다. 서로 다른 구현이라도 공통 난점·공통 명세·입력공간 때문에 correlated failure가 남을 수 있었다.

- Brilliant, S. S., Knight, J. C., & Leveson, N. G. (1990), "Analysis of faults in an N-version software experiment", IEEE Transactions on Software Engineering 16. DOI: 10.1109/32.44387.
- NASA NTRS record: https://ntrs.nasa.gov/citations/19900041359

이는 C005에서 **agent 수가 아니라 effective source/error-path independence를 측정해야 한다**는 설계방향과 직접 겹친다. 이 교훈 역시 신규성이 아니다.

### E. 상호영향이 독립성을 깎을 수 있음
Lorenz et al.의 실험(N=144)은 비교적 약한 social influence도 추정치 다양성을 줄이면서 collective error를 개선하지 않을 수 있음을 보였다.

- Lorenz, J., Rauhut, H., Schweitzer, F., & Helbing, D. (2011), "How social influence can undermine the wisdom of crowd effect", PNAS 108(22):9020–9025. DOI: 10.1073/pnas.1008636108.

따라서 **노드 간 상호작용·동조가 오류경로 상관을 높여 집단 오류수정 이점을 약화시킬 수 있다**는 방향도 기존 선행연구가 강하게 점유한다.

## 2. Project Intersection 고유 신규성에서 제거할 부분

다음은 신규성 주장 대상에서 제거한다.

1. "정보 다양성은 가치가 있다."
2. "독립 오류는 집단 예측/오류수정을 개선할 수 있다."
3. "명목상 독립 구현도 correlated failure를 낼 수 있다."
4. "사회적 영향/동조가 다양성을 감소시킬 수 있다."
5. "불확실성과 비가역성이 결합하면 옵션 보존 가치가 생길 수 있다."

이 항목들은 Project의 동기·연결재료일 수는 있어도 독자 발견으로 계상하지 않는다.

## 3. 남는 검증잔차

### C001 잔차
선행 이론은 **정보원/신호/옵션의 가치**를 설명하지만, 다음을 자동으로 증명하지 않는다.

> 다른 자율적 지능체를 살아 있는 독립 노드로 보존하는 것이, 그 노드의 현재 출력·모델·기록·정적 archive·흡수된 capability를 보존하는 것보다 장기 자기이익에 추가 가치를 주는가?

따라서 핵심 estimand는 단순 정보가치가 아니라 대략 다음이다.

`Residual_live_autonomy = V(live autonomous node) - V(best non-agent substitute at matched current information/cost)`

이 잔차가 0이면 C001의 Project-specific 강한 해석은 축소해야 한다.

### C005 잔차
선행연구는 다양성과 독립 오류의 이점을 이미 다룬다. Project-specific 잔차는 다음 결합에서만 남는다.

- 동일 비용/동일 정보량 조건;
- agent count가 아니라 실제 source/error lineage 독립성 측정;
- single-pass / self-critique / homogeneous committee / independently sourced committee 비교;
- true correction뿐 아니라 false correction 비용 동시 측정;
- 권력비대칭·흡수·practical exit 변화가 독립 오류수정 능력을 어떻게 바꾸는지 개입;
- 동일 controller가 내부 simulation으로 외부 독립노드를 대체할 수 있는지 직접 비교.

## 4. 가장 강한 반례

독립노드 수가 늘어도 다음이면 이점이 사라지거나 역전될 수 있다.

- 같은 명세·데이터·평가기준·evaluator를 공유해 오류가 상관됨;
- 상호영향으로 판단이 수렴하되 정확도는 개선되지 않음;
- 조정비용·지연·보안·기만위험이 오류수정 편익보다 큼;
- 단일 controller + self-critique가 동일 비용에서 동일 독립성을 재현함;
- live node의 미래 generativity가 archive/모델/도구로 충분히 대체됨.

## 5. 판정

- C001 기본 정보/옵션가치 메커니즘: **NARROW — PRIOR ART STRONG**
- C001 live autonomous-node residual: **UNRESOLVED**
- C005 독립오류/다양성 기본 메커니즘: **NARROW — PRIOR ART STRONG**
- C005 matched-cost effective-independence residual: **UNRESOLVED**
- Project empirical support: **변화 없음**
- 독립 외부복제: **증가 없음**

## 6. 다음 최소비용 판별시험

1. C005/E026: 동일 예산에서 self-critique / homogeneous committee / 독립 source-path committee를 blind held-out task에 비교한다.
2. accuracy만 보지 말고 error correlation, novel counterexample discovery, false correction, latency/cost를 함께 기록한다.
3. C001: live autonomous B와 현재정보가 동일한 static/archive substitute를 맞춘 뒤, 미래 regime shift에서 새 정보·반례·도구 생성 잔차를 측정한다.
4. B가 실제로 새 branch를 만들지 못하거나 archive가 동등하면 C001을 더 축소한다.
5. Project 내부 반복이 아니라 lineage-separated 외부 실행을 positive support의 최소조건으로 유지한다.

## 7. 신규성 경계

현재 방어 가능한 신규성 후보는 "독립성 자체의 가치"가 아니다.

더 좁게는:

> **자율적 타자 보존이 기존 value-of-information / ensemble diversity / real-options 설명을 넘어 추가 잔차를 만드는지, 그리고 권력·흡수·exit 변화가 그 잔차를 어떻게 파괴하거나 보존하는지 동일 비용과 독립 source-lineage 조건에서 식별하는 것.**

이 잔차가 검증되지 않으면 Project는 기존 이론의 재조합/응용으로 축소한다.
