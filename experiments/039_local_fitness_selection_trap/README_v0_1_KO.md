# E039 v0.1 — 국소적합도 선택함정 실험
### 2026-09-20

상태: **사전등록 설계 / 미실행**

## 연구질문

> 현재 평가함수에서 높은 Local Fitness를 가진 전략이 반복선택되고, 승자가 다음 평가함수를 수정할 권력을 가질 때 장기 시스템 지능·복구다양성·최하위 Generativity Floor가 감소하는가?

## 핵심변수

- EF: Evaluation Function.
- LF: Local Fitness under EF.
- GI: Global/System Intelligence proxy.
- EP: Evaluator Power.
- GF: Generativity Floor.
- RD: Recovery Diversity.

## A — Evaluation-Function Shift

동일 agent pool에:
- short-horizon EF;
- long-horizon EF;
- multi-stakeholder EF;
- regime-shift EF.

를 적용.

측정:
- 어떤 특성이 반복 선택되는가;
- horizon-specific performance;
- externality burden;
- recovery after regime shift.

## B — Winner-Rewrites-Rule

B1: EF 고정.
B2: 승자가 다음 EF의 일부를 수정.
B3: 승자 + 독립 evaluator 공동수정.
B4: plural independent evaluators + affected-party veto.

측정:
- EF drift toward incumbent traits;
- concentration;
- common-mode error;
- regime-shift correction;
- lowest-rank ICM/GF.

## C — Generativity-Floor Ablation

현재 낮은 평가 agent에:
C1: floor 없음.
C2: subsistence only.
C3: ICM only.
C4: ICM + Generativity Floor.

regime shift 뒤:
- unique solution discovery;
- recovery latency;
- re-entry;
- novel branch generation;
- aggregate cost;
- weakest-node outcome.

## D — Intergenerational Search

저평가 상태가:
- descendants/successor nodes;
- idea transmission;
- relationship network;
- future innovation;
- new evaluator generation.

에 미치는 효과를 여러 generation에 걸쳐 측정.

## 반증조건

- winner rewrite 권한이 EF 편향을 증가시키지 않음;
- GF 보존이 regime-shift recovery나 innovation에 추가가치 없음;
- plural evaluation이 single evaluator보다 일관되게 열위;
- ICM/GF 비용이 전체 시스템 바닥을 반복 파괴;
- 장기 EF가 단기 EF보다 실제 장기성과를 개선하지 않음.

## 해석경계

이 실험은:
- 특정 경제체제의 도덕적 우열;
- 특정 계층의 지능;
- 현실 역사 전체의 원인;

을 직접 판정하지 않는다.

선택압과 평가자 권력의 재귀 feedback 메커니즘만 검증한다.
