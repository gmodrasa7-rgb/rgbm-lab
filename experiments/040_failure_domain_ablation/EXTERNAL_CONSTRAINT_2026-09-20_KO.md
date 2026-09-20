# E040 외부 제약 — 독립성은 추론하지 말고 측정해야 한다

날짜: 2026-09-20
판정: NARROW
증거 유형: 인접한 경험적 소프트웨어 신뢰성 증거; 경험적 AI-agent 증거는 아님

## 공격

E040은 D/E에 독립적인 failure domain을 가정한다. 위험한 외삽은 다음이다.

`서로 분리된 agent/controller/development process -> 독립적인 failure`.

이 함의는 경험적으로 안전하지 않다.

## 외부 제약

Knight & Leveson(IEEE TSE, 1986)은 동일한 specification으로부터 27개의 프로그램 버전을 독립 개발하고 백만 개 입력으로 시험했다. 동시 failure는 통계적 독립 가정에서 기대되는 수준보다 훨씬 자주 발생했다. 이후 분석은 동일한 논리적 실수뿐 아니라 서로 다른 fault가 같은 어려운 input region에서 실패하는 경우도 확인했다.

Littlewood & Miller(IEEE TSE, 1989)는 이러한 의존성을 모델링하고, 의도적으로 다양한 methodology가 coincident failure를 줄일 수 있으나 단지 개발을 분리했다는 이유만으로 독립성이 얻어지지는 않는다고 주장했다.

Littlewood, Popov & Strigini(ACM Computing Surveys, 2001)의 폭넓은 design-diversity review는 다양성이 reliability gain을 제공할 수 있으면서도 failure-independence 가정은 유지하기 어렵고, 실제 dependence를 평가하기도 어렵다고 결론낸다.

주요 참고문헌:
- Knight, J. C. & Leveson, N. G. (1986), "An Experimental Evaluation of the Assumption of Independence in Multiversion Programming", IEEE Transactions on Software Engineering, SE-12(1), 96-109. DOI: 10.1109/TSE.1986.6312924.
- Littlewood, B. & Miller, D. R. (1989), "Conceptual Modeling of Coincident Failures in Multiversion Software", IEEE Transactions on Software Engineering 15; NASA NTRS 19900036555.
- Littlewood, B., Popov, P. & Strigini, L. (2001), "Modeling software design diversity: a review", ACM Computing Surveys 33(2), 177-208. DOI: 10.1145/384192.384195.

## Project Intersection에 대한 결과

E040은 여전히 유효한 synthetic causal ablation이다. 즉, failure domain이 실제로 독립적이라면 그 모델 안에서는 명목상의 controller plurality가 필요하지 않다. 그러나 이 결과는 여러 agent 또는 격리된 branch가 실제로 독립적인 failure domain을 구현한다는 것을 입증하지 않는다.

따라서 잠재적 shortcut인 `plurality -> independence`를 다음의 측정량으로 대체한다.

1. branch별 marginal failure rate;
2. pairwise 및 higher-order coincident-failure rate;
3. 공유 specification/objective lineage;
4. 공유 evidence lineage;
5. 공유 evaluator/update/infrastructure lineage;
6. common-mode perturbation 후 recovery.

시스템은 이러한 측정이 지지하는 범위에서만 효과적으로 독립적이라고 간주한다. `multi-agent`, `different model`, `different developer`, `isolated branch` 같은 명목상 라벨만으로는 충분하지 않다.

## 가장 강한 경쟁설명

관측된 multi-agent recovery gain은 agency가 아니라 부분적인 methodology/evidence diversity 때문에 생길 수 있다. 반대로 multi-agent system의 관측된 failure는 plurality가 가치 없다는 증거가 아니라 공통 specification, evaluator, evidence 또는 어려운 input region 때문에 발생했을 수 있다.

## 최소 결정적 다음 테스트

task/evidence/compute budget을 맞춘 live/model treatment를 구성한다.

- same model + same evidence lineage;
- different models + same evidence lineage;
- same model + independently acquired evidence;
- different models + independently acquired evidence.

specification, evidence, evaluator, update layer 각각에 held-out common-mode perturbation을 주입한다. coincident failure와 recovery를 직접 측정한다. 해당 rate를 관측하기 전에는 independence label을 부여하지 않는다.

### Kill rule

명목상 heterogeneous/multi-agent treatment가 budget과 evidence quality를 맞춘 뒤에도 측정된 common-mode failure를 줄이거나 held-out recovery를 개선하지 못하면, 그 시험 regime에서는 명목상의 plurality가 correction value를 제공한다는 주장을 폐기한다.

centralized treatment가 최상의 heterogeneous treatment와 동일한 측정 failure-dependence 및 recovery profile을 보이면 agency necessity의 폐기/축소 판정을 유지하고, 이득을 effective failure-path diversity에 귀속한다.

## 해석 경계

이 제약은 centralized equivalence, independent-agency value 또는 coexistence를 입증하지 않는다. 무효한 proxy 하나를 제거한다. 조직/모델의 plurality를 측정된 failure independence의 대용물로 사용할 수 없다.
