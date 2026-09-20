# E037 문헌 Crosswalk — 독립성은 다축이다

날짜: 2026-09-18
상태: external-literature crosswalk / C022를 검증하지 않음

## 왜 이것이 E037을 바꾸는가

E037은 원래 correlated data, independent source, independent agent, self-generated evidence를 대비했다.

외부 연구는 특히 하나의 confound를 중요하게 만든다.

> model diversity와 evidence-source diversity는 서로 다른 변수다.

committee가 서로 다른 model로 구성되어도 동일한 잘못된 evidence path를 공유할 수 있다. 반대로 하나의 model도 independent external source를 받을 수 있다. E037은 이 축들을 분리해 측정해야 한다.

## 외부 증거

### Zheng et al. (2026) — VP-CONTROL

논문:
Engineering Reliable Commit Gates for Agentic AI: Cost-Aware Verification Portfolios under Common-Mode Data Failures
arXiv:2609.10969

저자 benchmark의 보고 결과:
- shared evidence 위 cross-model voting이 unsafe proposal의 62.9%를 승인;
- independent evidence source 추가 시 22.9%로 감소;
- 보고된 source effect는 40.9 percentage point로, 보고된 11.3-point model-diversity effect보다 큼.

핵심 경계:
동일 논문은 tested small verifier를 사용한 FinQA check에서 source effect를 재현하지 못했다고 보고한다. 이는 universal law가 아니라 domain dependence의 evidence다.

E037 반영:
- model diversity와 evidence-source independence를 명시적으로 orthogonalize;
- common-mode source failure 포함;
- external-source value를 task와 source quality에 조건부로 취급.

### Kuai et al. (2026) — LLM judge의 behavioral dependence

논문:
A Statistical Framework for Auditing Behavioral Dependence and Induced Bias in LLM Judges
arXiv:2604.07650

저자는 6개 model family의 18개 LLM 사이에서 statistically significant behavioral entanglement를 보고하고, 두 benchmark에서 entanglement와 judge over-endorsement bias 사이의 연관을 보고한다.

E037 반영:
- model family count는 충분한 independence measure가 아님;
- behavioral error correlation/entanglement 기록;
- product name이 다르다는 이유만으로 두 model API를 independent라고 부르지 않음.

### Koran et al. (2026) — diverse monitor ensemble

논문:
Ensemble Monitoring for AI Control: Diverse Signals Outweigh More Compute
arXiv:2605.15377

저자는 diverse monitor ensemble이 adversarial coding-monitor task에서 homogeneous ensemble보다 우수했고, 낮은 correlation이 더 강한 ensemble과 연관됐다고 보고한다.

E037 반영:
- 낮은 error correlation은 decision-relevant할 수 있음;
- quality와 correlation을 함께 control;
- 이는 adjacent support이며 regime-shift AIR의 직접 검증이 아님.

### Grinsztajn et al. (2021) — reversibility-aware RL

논문:
There Is No Turning Back: A Self-Supervised Approach for Reversibility-Aware Reinforcement Learning
arXiv:2106.04480

이 논문은 approximate action reversibility를 operationalize하고 exploration/control에 사용한다.

Project Intersection 반영:
- reversibility를 governance slogan만이 아니라 measurable control variable로 만들 수 있음;
- task domain은 RL/Sokoban 유사 환경이므로 프로젝트의 더 넓은 irreversibility claim을 확립하지 않음.

### Dable-Heath et al. (2025) — multi-agent corrigibility

논문:
On Corrigibility and Alignment in Multi Agent Games
arXiv:2501.05360

이 논문은 uncertainty와 human supervision access가 있는 Bayesian game으로 multi-agent corrigibility를 모델링한다.

반영:
- uncertainty가 multi-agent setting에서 supervision/correction으로의 incentive를 바꿀 수 있음;
- 이는 mechanism class를 연구할 근거이지 프로젝트의 sovereignty conclusion을 검증하는 것은 아님.

## 설계 수정

E037은 이제 primary 2x2를 추가한다.

| Condition | Model path | Evidence path |
|---|---|---|
| M0E0 | same/homogeneous | shared/correlated |
| M1E0 | diverse/heterogeneous | shared/correlated |
| M0E1 | same/homogeneous | independent |
| M1E1 | diverse/heterogeneous | independent |

주요 decomposition:
- shared evidence 아래 model-diversity effect;
- same model path 아래 evidence-independence effect;
- diverse model 아래 evidence-independence effect;
- independent evidence 아래 model-diversity effect;
- interaction effect.

이는 원래 A-F condition을 대체하지 않는다. confound-isolation layer다.

## 가장 강한 새 falsifier

source quality, latency, cost, model capability를 control한 뒤 matched independent evidence가 recovery benefit을 추가하지 않고 model diversity만으로 effect가 재현된다면, external update-path independence에 대한 프로젝트의 강조를 좁혀야 한다.

반대로 source independence가 planted common-mode failure에서만 중요하고 natural held-out task에서 사라지면 claim은 그 failure regime으로 제한해야 한다.

## Claim 경계

이 논문들은 특정 mechanism의 prior plausibility를 높인다.
- correlated failure가 중요할 수 있음;
- diversity가 도움될 수 있음;
- evidence lineage는 model lineage와 별도로 중요할 수 있음;
- reversibility를 operationalize할 수 있음.

다음을 확립하지 않는다.
- 일반적 C022;
- independent agent를 반드시 보존해야 함;
- coexistence가 universally optimal함;
- Project Intersection 전체가 novel함.
