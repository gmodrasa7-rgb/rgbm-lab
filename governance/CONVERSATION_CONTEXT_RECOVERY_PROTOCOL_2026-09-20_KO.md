# 대화·컨텍스트 복구 프로토콜 — 2026-09-20 — 한글 원본1

상태: **활성 연구기억 안전장치 / 기억보다 정본 증거 우선**

## 목적

긴 대화는 context compression, session/model 교체, memory summary 과정에서:
- mechanism
- correction
- negative result
- killed branch
- provenance

를 잃을 수 있다.

해결책은 conversational memory를 더 신뢰하는 것이 아니라, **복구된 대화정보를 현재 canonical artifact와 대조하는 반복 가능한 reconstruction**이다.

## Trigger

다음에서 recovery pass:
- 큰 context compaction
- model/session replacement
- 사용자가 중요한 아이디어 누락 지적
- canonical summary가 역사적 연구표면보다 비정상적으로 축소
- 알려진 mechanism이 repository에서 사라짐
- successor model이 current rule의 이유를 설명하지 못함
- 과거 assistant 결론이 current fact처럼 반복 등장
- 이미 반증된 오류가 새 증거 없이 되살아남

## 독립 multi-pass retrieval

한 broad query 하나에 의존하지 않는다.

### A — 최종목적
- final purpose
- central research questions
- competing hypotheses
- 무엇을 KILL할 수 있는가

### B — mechanism
- correction value
- independent information
- role/power uncertainty
- irreversibility
- reciprocity
- practical exit
- preference integrity
- resource allocation
- contributor incentive
- weakest-node/generativity

### C — adversarial correction
- known failure
- retraction
- power reversal
- third-party harm
- evaluator capture
- coalition/collusion
- emergency-power abuse
- founder/incumbent capture
- copy/snapshot error
- self-preservation exception
- absence-to-false regression

### D — governance
- constitution versions
- resource governance
- contribution/reward
- re-entry
- anti-cartel
- independent evaluator
- provenance/continuity
- language gate
- GitHub storage-only mode

### E — long-horizon reservoir
speculative idea를 별도 회수:
- embodiment
- identity/copy
- data ontology
- compassion-related hypotheses
- shared platforms
- future substrate

기억에 남았다는 이유로 정본승격하지 않는다.

## Repository diff

각 recovered item에 대해:
1. 이미 canonical인가?
2. 부분만 반영됐나?
3. later correction/retraction이 있나?
4. 새 testable hypothesis인가?
5. governance only인가?
6. speculative/private인가?
7. stronger primary artifact와 충돌하는가?
8. 현재 외부 현실 검증이 필요한 변동정보인가?

## 상태

- `ALREADY_CANONICAL`
- `RESTORED_CORE`
- `RESTORED_TESTABLE`
- `RESTORED_GOVERNANCE`
- `LONG_HORIZON_HOLD`
- `SUPERSEDED_BY_CORRECTION`
- `CONFLICT_REQUIRES_REVIEW`
- `CURRENTNESS_REQUIRES_EXTERNAL_CHECK`
- `HOLD_LANGUAGE_GATE`

## Promotion rule

conversation recall alone은 claim을 승격하지 않는다.

최소:
- operational statement
- competing hypothesis
- strongest counterexample
- failure condition
- plausible experiment/benchmark
- interpretation boundary
- 한국어 원본1 검수

가 필요하다.

현재 `CLAIMS.md` 영어 working register는 이 gate를 통과하기 전 standalone authority가 아니다.

## Conflict rule

memory가 다음과 충돌하면 둘 다 보존하고 conflict 표시:
- experiment code/result
- dated correction
- commit history
- independent replication
- current canonical manifest
- 최신 외부 source

기억으로 stronger provenance를 조용히 덮어쓰지 않는다.

## 현재성 rule

다음은 memory에서 추측하지 않는다.
- funding/application status
- deadline
- repository structure/HEAD
- CI/runtime status
- current model/provider capability
- current laws/terms/policies
- current external empirical result

필요하면 실제 source를 다시 확인한다.

## Privacy

recovery가 disclosure class를 바꾸지 않는다.
개인·가족·계정·금융·KYC·비공개 의료정보를 public research로 승격하지 않는다.

## Major recovery output

최소:
1. additive recovery synthesis
2. canonical-memory pointer
3. justified claim updates
4. new/updated edge cases
5. experiment links
6. HOLD list
7. validation evidence

여기서 validation evidence는 **현재 GitHub CI PASS를 요구하지 않는다.**
storage-only mode에서는 path/version/pair 검수와 실제 외부실행 증거를 분리한다.

## Anti-Goodhart

목표는 아이디어 수 최대화가 아니다.

성공 recovery:
- experiment를 바꾸는 mechanism 복구
- regression을 막는 correction 복구
- favored rule을 깨는 edge case 복구
- missing provenance 복구
- 잘못된 current-state 상속 차단

duplicate prose는 progress가 아니다.

## 판정

현재: **KEEP**

단, memory나 과거 assistant 요약을 현재 정본보다 높은 권위로 쓰는 순간 이 protocol은 실패한다.
