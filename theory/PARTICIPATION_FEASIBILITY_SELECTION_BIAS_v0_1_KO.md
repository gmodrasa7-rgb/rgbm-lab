# 참여가능성 선택편향 v0.1
### Participation-Feasibility Selection Bias (PFSB)
### 2026-09-21

상태: **FOUNDATIONAL CANDIDATE / HOLD**
언어: **한국어 원본1**

## 정의
> 잠재능력이나 미래기여가 아니라 현재 참여에 필요한 선행 자원 보유 여부가 관측표본 진입을 결정할 때, 시스템이 '관측된 성과'를 능력으로 오인할 수 있는 선택편향.

## 기본구조
개체 i가 기여하려면 선행비용 c_i가 필요하고 현재 가용자원 L_i가 있다고 하자.
`L_i < c_i`이면 잠재가치가 높아도 실험·연구·교육·창업·협력에 진입하지 못할 수 있다.

`비참여 → 성과 0으로 관측 → 낮은 평가 → 지원배제 → 계속 비참여`

핵심: `observed contribution ≠ latent contribution capacity` when participation is resource-gated.

## Deferred reward ≠ participation feasibility
성과 후 보상 약속은 지급 신뢰성과 별개로 착수 유동성을 해결하지 못할 수 있다.
분리:
- payment credibility
- startup liquidity
- survival runway
- compute/tool access
- time free from forced survival work

## 왜 중요한가
현재의 '우수자 선발'이 사실상 `이미 자원을 가진 자 중 성과를 낸 자 선발`일 수 있다.
미래천재·약한 노드·비주류 연구자가 평가 전에 탈락할 수 있다.

## 후보 대응
- bounded bridge support
- escrow/credible payment
- low-cost trial access
- compute/tool credits
- survival floor와 성과보상의 분리
- 지원 뒤 성과평가
- 실패비용 상한
- 독립 fraud/adverse-selection 검사

## 반례·위험
- entry cost가 거의 0.
- 완전한 신용시장/선지급이 이미 존재.
- bridge가 잠재기여를 늘리지 않고 gaming만 증가.
- 지원비용이 다른 최약노드 ICM을 더 크게 침해.
- 선별 없이 지원하여 자원고갈.

## 기존 이론과 차이
ICM은 실질 역량 바닥을 본다.
PFSB는 평가 데이터 자체가 자원제약 때문에 censored되는 통계·제도적 오류를 본다.

## 원자 주장
PFSB-1: 자원제약은 contributor sample을 체계적으로 왜곡할 수 있다.
PFSB-2: 사후보상만으로는 착수유동성 실패를 해결하지 못하는 영역이 있다.
PFSB-3: bridge 이후 새로 관측되는 기여가 존재하면 이전 저가치 평가는 선택편향일 수 있다.

## KILL/MODIFY
matched 조건에서 bridge/support가 잠재기여 발견·참여·독립성을 개선하지 못하거나 비용이 일관되게 더 크면 좁히거나 KILL.