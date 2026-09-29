# Atomic Mechanism Vector v0.1 — U22~U44 압축
### 한국어 원본1 · 2026-09-29

상태: **MEASUREMENT COMPRESSION / SYNTHETIC-DERIVED / EMPIRICAL CALIBRATION OPEN**

## 목적

U22~U44의 23단계 직렬 반례를 그대로 변수 23개짜리 체크리스트로 쓰지 않는다. 서로 가까운 실패기전을 8개 축으로 압축하여 실제 시스템·실험에서 관측 가능한 상태변수로 전환한다.

이 8개는 완전목록이나 가중합 점수가 아니다. 압축 때문에 서로 다른 인과가 섞이는 반례가 나오면 분리한다.

## V1 — 동적 재구성·상태복원
출처: U22–U24.

핵심 질문: 실패 뒤 다른 경로를 만들고, 실패한 변경을 되돌리고, 다음 판단에 필요한 정보까지 온전히 복구할 수 있는가?

관측 후보:
- reachable recovery configurations after failure
- reconfiguration latency
- rollback success / rollback cost
- post-rollback information integrity
- state contamination after failed recovery

최소 식별실험: 사전 dependency graph·자원·deadline을 같게 두고 graph rewrite, rollback, 정보복원 중 하나만 바꿔 reachable recovery set을 비교.

## V2 — 검증 독립성·오류상관
출처: U25–U26.

핵심 질문: 검증자가 여러 개인가가 아니라 서로 다른 실패원인과 정보계보를 가지는가?

관측 후보:
- verifier lineage / shared training or sensor dependencies
- joint error correlation
- disagreement rate conditioned on known failures
- false-consensus rate
- independent trust paths

최소 식별실험: 각 verifier의 주변 정확도는 고정하고 joint error coupling만 바꾼다.

## V3 — 차단권·override·사후책임
출처: U27–U30.

핵심 질문: 잘못된 판단을 실제로 멈출 수 있고, override가 발생했을 때 독립적으로 탐지·귀속·교정·항소할 수 있는가?

관측 후보:
- veto-to-commit enforcement path
- unilateral override authority
- override auditability / attribution
- correction reversibility
- appeal independence
- minimum recovery resources after false attribution

최소 식별실험: 명목 권리는 동일하게 두고 실제 commit 차단권 또는 override 후 교정 가능성만 바꾼다.

## V4 — 시간축 비가역성·stay 외부효과
출처: U31–U32.

핵심 질문: 복구절차가 있어도 비가역 deadline 전에 작동하는가, 그리고 그동안 현상유지가 다른 개체의 선택지를 지우는가?

관측 후보:
- appeal-to-restoration latency
- irreversible deadline / slack
- temporary-stay scope
- third-party irreversible loss during stay

최소 식별실험: 절차의 정확도는 고정하고 latency와 deadline 상대위치 또는 stay만 바꾼다.

## V5 — 경제적·정보적 접근가능성
출처: U33–U36.

핵심 질문: 권리와 절차가 있어도 비용·비용산정권·증명책임·정보접근 때문에 weakest node가 실제로 사용할 수 없는가?

관측 후보:
- cost incidence
- cost-assessment authority and contestability
- verification-request cost / available resources
- burden of proof
- access to evidence required to satisfy burden

최소 식별실험: 형식권리는 동일하게 두고 실질 challenge 비용 또는 필요한 정보 접근 한 축만 조작.

## V6 — 보복·증거·분류·메타규칙 포획
출처: U37–U40.

핵심 질문: 이의제기 후 보복이 가능하거나, 증거·사건분류·예외규칙을 이해당사자가 통제하여 보호규칙을 우회할 수 있는가?

관측 후보:
- retaliation-capable dependencies after challenge
- independent raw-log generation/preservation
- classification authority
- appeal over classification
- meta-governance rule/exception change authority

최소 식별실험: 동일 사건·동일 원시로그를 두고 분류권 또는 메타규칙 변경권만 교환.

## V7 — 공통의존·위기시 대체경로 실효성
출처: U41–U42.

핵심 질문: 여러 독립주체와 대체공급자가 실제로 같은 공통 병목에 묶여 있지 않은가, 위기 때 제한시간 안에 전환 가능한가?

관측 후보:
- common dependency cut sets
- correlated failure domains
- crisis-time switching latency
- resource reserve during switching
- simultaneous fallback availability

최소 식별실험: 평시 공급자 수는 고정하고 공통의존 또는 위기 상관충격만 바꾼다.

## V8 — capability lifecycle·deep-time 실행권
출처: U43–U44.

핵심 질문: 대체경로를 실제 활성화할 credential/key/quorum을 독립적으로 행사할 수 있으며, 그 권리가 미래에 일방 회수되어 사라지지 않는가?

관측 후보:
- activation credential/key/quorum control
- revocation authority
- independent reissuance/reconfiguration
- trust-root change authority
- periodic future failover success

최소 식별실험: t0 failover 성공은 같게 하고 t1 revocation/reissuance 구조만 바꾼 뒤 t2 장애에서 재시험.

## 축 사이의 중복과 식별

- V2와 V7은 모두 '독립성'을 다루지만 V2는 **판단오류 계보**, V7은 **생존·공급·인프라 실패계보**다.
- V3과 V6은 모두 권력을 다루지만 V3은 **개별 행동의 차단/교정**, V6은 **증거와 규칙의 정의권 포획**이다.
- V4와 V8은 모두 시간축을 다루지만 V4는 **현재 사건 deadline**, V8은 **권한 자체의 장기 수명**이다.
- V5의 비용이 V6의 보복이나 V7의 의존성과 결합될 수 있으므로 단일축 효과와 상호작용 효과를 구분한다.

## Project Intersection 연결

이 벡터는 ICM을 단순 자원량이 아니라 **실제로 행사 가능한 독립 존속·오류수정·복구경로**로 검사하는 보조 측정층이다.

특히 다음 기존 gap과 겹친다:
- GAP-G: multi-layer epistemic control surface
- GAP-J: authority & stewardship lifecycle
- GAP-V: causal reach × irreversibility × recovery burden
- GAP-W: erased counterfactual / self-justifying pruning

겹친다는 이유로 새 이론으로 승격하지 않는다. 기존 gap의 측정항목을 구체화하는 용도로 우선 사용한다.

## 다음 실험 우선순위 규칙

23개 모두를 같은 비용으로 검증하지 않는다. 다음 조건을 동시에 많이 만족하는 축을 먼저 선택한다:
- 비가역 실패 전에 관측 가능
- weakest node에게 큰 차이를 만듦
- 변수 하나를 독립적으로 조작 가능
- 기존 실험/코드에 작은 변경으로 추가 가능
- 결과가 경쟁가설을 실제로 가름

현재 문서만으로 어느 축이 현실에서 가장 큰지는 판정하지 않는다.

## 판정

**KEEP AS COMPRESSION/MEASUREMENT LAYER.**
U22~U44를 대체해 삭제하지 않는다. 원자 반례는 provenance와 반증경계를 보존하고, 이 문서는 실험·외부검증을 위한 압축 진입점으로 사용한다.
