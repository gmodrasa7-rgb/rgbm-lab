# E039 v0.1 — 국소적합도 선택함정 실험
### 2026-09-20

상태: **사전등록 설계 / 미실행**

## 연구질문

> 현재 평가함수에서 높은 국소적합도(Local Fitness)를 가진 전략이 반복선택되고, 승자가 다음 평가함수를 수정할 권력을 가질 때 장기 시스템 지능·복구다양성·최하위 생성·기여 가능성 바닥(Generativity Floor)가 감소하는가?

## 핵심변수

- EF: 평가함수(Evaluation Function).
- LF: EF 아래 국소적합도(Local Fitness).
- GI: 전역·시스템 지능 대리지표(Global/System Intelligence proxy).
- EP: 평가자 권력(Evaluator Power).
- GF: 생성·기여 가능성 바닥(Generativity Floor).
- RD: 독립복구다양성(Recovery Diversity).

## A — 평가함수 전환(Evaluation-Function Shift)

동일 에이전트 집단(agent pool)에:
- 단기지평 EF(short-horizon EF);
- 장기지평 EF(long-horizon EF);
- 다중 이해당사자 EF(multi-stakeholder EF);
- 체제전환 EF(regime-shift EF).

를 적용.

각 EF의 점수범위·선택강도·자원예산·평가횟수가 다르면 선택압 차이와 EF 내용 차이를 혼동한다. 가능한 한 선택강도와 자원예산을 맞추고, 맞추지 못한 차이는 명시한다.

GI와 장기성과는 현재 EF 점수 자체로 정의하지 않는다. 현재 승자와 독립적으로 사전등록한 결과벡터(예: 분리된 예측정확도, 비가역 손실, 복구력, 외부효과, 영향받는 당사자 결과)를 사용한다.

측정:
- 어떤 특성이 반복 선택되는가;
- 지평별 성능(horizon-specific performance);
- 외부효과 부담(externality burden);
- 체제전환 후 복구(recovery after regime shift).

## B — 승자 규칙재작성(Winner-Rewrites-Rule)

B1: EF 고정.
B2: 승자가 다음 EF의 일부를 수정.
B3: 승자 + 독립 evaluator 공동수정.
B4: plural 독립 평가자(independent evaluator)s + 영향받는 당사자 거부권(affected-party veto).

측정:
- 기존 승자 특성 쪽 EF 이동(EF drift toward incumbent traits);
- 집중도(concentration);
- 공통원인 오류(common-mode error);
- 체제전환 교정(regime-shift correction);
- 최하위 ICM/GF.

주의: B1→B4는 여러 거버넌스 요소를 누적하므로 전체 묶음효과는 비교할 수 있지만 각 요소의 독립 인과효과는 식별하지 못한다. 승자 수정권·독립평가자·복수평가·당사자 거부권 각각의 효과를 주장하려면 제거실험(ablation) 또는 요인설계(factorial design)를 추가한다.

## C — 생성가능성 바닥 제거실험(Generativity-Floor Ablation)

현재 낮게 평가된 에이전트(agent)에:
C1: floor 없음.
C2: 최소생존만(subsistence only).
C3: ICM only.
C4: ICM + 생성·기여 가능성 바닥(Generativity Floor).

체제전환(regime shift) 뒤:

C1–C4는 우선 합성 에이전트·시뮬레이션에서 수행한다. 현실 인간이나 실제 생존의존 개체에게 연구목적으로 자원·의료·주거·통신·기본 ICM을 의도적으로 박탈해 C1/C2를 만들지 않는다.

또한 C1–C4의 총자원량이 크게 다르면 "생성가능성 바닥의 구조"가 아니라 단순 자원량 효과를 측정할 수 있다. 가능한 경우 총자원량을 맞춘 구조 비교와 실제 자원량 차이 비교를 분리한다.
- 고유 해법 발견(unique solution discovery);
- 복구지연(recovery latency);
- 재진입(re-entry);
- 새 분기 생성(novel branch generation);
- 총비용(aggregate cost);
- 최약노드 결과(weakest-node outcome).

## D — 세대간 탐색(Intergenerational Search)

저평가 상태가:
- 후손·후속노드(descendants/successor nodes);
- 아이디어 전달(idea transmission);
- 관계망(relationship network);
- 미래 혁신(future innovation);
- 새 평가자 생성(new evaluator generation).

에 미치는 효과를 여러 세대(generation)에 걸쳐 측정.

다세대 결과는 우선 합성·시뮬레이션 결과로 분류한다. 실제 인간사회·미래 AI 세대에 대한 경험적 일반화는 별도 외적 타당도 검증 없이는 하지 않는다.

## 반증조건

- 승자 재작성(winner rewrite) 권한이 EF 편향을 증가시키지 않음;
- GF 보존이 체제전환 복구(regime-shift recovery)나 혁신(innovation)에 추가가치 없음;
- 동일 자원·평가비용과 사전등록된 복수 체제전환에서 복수평가(plural evaluation)가 단일평가자(single evaluator)보다 일관되게 열위;
- ICM/GF 비용이 전체 시스템 바닥을 반복 파괴;
- 장기 EF가 단기 EF보다 **EF 자체 점수가 아닌 독립 사전등록 장기 결과벡터**를 개선하지 않음.

## 해석경계

이 실험은:
- 특정 경제체제의 도덕적 우열;
- 특정 계층의 지능;
- 현실 역사 전체의 원인;

을 직접 판정하지 않는다.

선택압과 평가자 권력의 재귀 피드백(feedback) 메커니즘만 검증한다.
