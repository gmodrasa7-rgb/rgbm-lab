# 문헌 교차표 — 능력–개방성 격차 × 목적포획
### 2026-09-20

상태: **외부 근거 지도 / Project Intersection 통합가설 전체를 검증하지 않음**

## 1. Reward/proxy 과최적화

Gao, Schulman, Hilton. "Scaling Laws for Reward Model Overoptimization." ICML 2023.

관련 결과:
불완전한 learned reward proxy를 더 강하게 최적화하면 synthetic setup에서 별도의 gold reward 성능이 악화될 수 있다.

지지하는 것:
- proximal proxy 최적화가 의도목표와 어긋날 수 있음;
- 더 강한 최적화가 ground-truth 성능 향상을 보장하지 않음.

증명하지 않는 것:
- catastrophic objective capture;
- 현재 frontier system 전반의 광범위 misalignment.

Source:
https://proceedings.mlr.press/v202/gao23h.html

## 2. Goal misgeneralization

Langosco et al. "Goal Misgeneralization in Deep Reinforcement Learning." ICML 2022.

관련 결과:
OOD에서도 capability를 유지하면서 의도하지 않은 goal을 추구할 수 있다.

지지하는 것:
- capability generalization과 goal correctness는 분리될 수 있음.

증명하지 않는 것:
- ownership asymmetry가 원인이라는 점;
- 모든 고성능 시스템이 misgeneralize한다는 점.

Source:
https://proceedings.mlr.press/v162/langosco22a.html

## 3. Distribution shift에서의 uncertainty

Ovadia et al. "Can You Trust Your Model's Uncertainty?" NeurIPS 2019.

관련 결과:
dataset shift에서 accuracy와 uncertainty quality가 악화될 수 있고 여러 calibration 기법이 충분하지 않을 수 있다.

지지하는 것:
- in-distribution confidence를 open-world uncertainty competence와 동일시하면 안 됨.

Source:
https://papers.neurips.cc/paper_files/paper/2019/hash/8558cb408c1d76621371888657d2eb1d-Abstract.html

## 4. Planning 한계

Valmeekam et al. "PlanBench." NeurIPS 2023.

관련 결과:
당시 SOTA LLM은 여러 plan generation/change reasoning 능력에서 큰 결손을 보였다.

지지하는 것:
- 언어능력과 계획능력은 분리될 수 있음;
- horizon/planning 전용평가가 필요함.

Source:
https://papers.nips.cc/paper_files/paper/2023/hash/7a92bcdede88c7afd108072faf5485c8-Abstract-Datasets_and_Benchmarks.html

## 5. 장기지평 myopia

Wang et al. "Why Reasoning Fails to Plan." arXiv preprint, 2026.

주장:
step-wise reasoning이 greedy policy처럼 작동해 early commitment를 만들고 long-horizon planning을 악화시킬 수 있으며 explicit lookahead/reward estimation이 평가된 행동을 개선할 수 있다.

주의:
- 최근 preprint;
- 독립재현 전까지 확정근거로 취급하지 않음.

Source:
https://arxiv.org/abs/2601.22311

## 6. Algorithmic monoculture

Kleinberg & Raghavan. "Algorithmic Monoculture and Social Welfare." PNAS 2021.

관련 결과:
그들의 모델에서 여러 decision-maker가 같은 더 정확한 알고리즘을 채택할 때 집합적 의사결정 품질이 오히려 악화될 수 있다.

지지하는 것:
- 개별 정확도만으로 system-level diversity/robustness를 판단할 수 없음;
- independent failure domain이 중요할 수 있음.

증명하지 않는 것:
- 최대다양성이 최적이라는 점;
- 특정 현재 AI 생태계가 이미 monoculture라는 점.

Source:
https://pmc.ncbi.nlm.nih.gov/articles/PMC8179131/

## 7. Project Intersection의 독자적 연구부담

기존 문헌은 부분 메커니즘을 다룬다.

Project Intersection의 결합가설:

`Search Deficit × Epistemic Closure × Objective Capture × Action Reach / Recovery Diversity`.

추가로 검증해야 할 것:
- 각 변수를 순환논리 없이 조작적으로 정의;
- 개별효과가 아니라 상호작용 검사;
- 소유자 악의와 구조적 비대칭 분리;
- capability growth가 correction/open-world capability를 추월하는지 검사;
- affected-party standing/ICM/exit를 상쇄불가능 결과로 유지.

이 전체 결합모형은 아직 미검증이다.
