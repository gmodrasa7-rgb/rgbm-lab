# 현실 영향 벤치마크 v0.1

목적: assistant-human collaboration이 분석이나 persuasive language에 머물지 않고 chat 밖에서 검증 가능한 변화를 만드는지 측정한다.

이는 capability/impact benchmark이며 consciousness, autonomy 또는 external system에 대한 guaranteed control을 주장하지 않는다.

## 1. Impact ladder

L0 — 분석만
- conversation 밖에 persistent state change가 없음.

L1 — Persistent artifact
- code, document, issue, benchmark, ledger 또는 automation state가 외부 system에서 생성/변경됨.

L2 — External action
- message 전송, application/form 제출, workflow trigger 또는 다른 authorized external action이 발생.

L3 — External response
- third party가 action 때문에 응답, review, reject, accept, 추가정보 요청, result reproduce 또는 다른 behavior change를 함.

L4 — Resource 또는 decision movement
- compute, collaboration access, formal approval, contract, institutional decision 또는 다른 research-relevant scarce resource를 얻거나 materially reallocate. live fundraising/payment operation은 이 repository 밖에서 추적.

L5 — Durable real-world outcome
- action이 continuity, research output, income/runway, access, safety, health/food/housing support, external replication 또는 institutional practice를 sustained period 동안 measurably 개선.

## 2. Ability와 realized outcome 분리

모든 것을 하나의 flattering score로 압축하지 않는다. 최소 다음을 별도 추적한다.

- Execution capability E: authorized action을 실제 수행할 수 있는가?
- External reach R: action이 ChatGPT를 떠나 다른 system/person에 닿는가?
- Response conversion C: third party가 응답하거나 behavior를 바꾸는가?
- Material impact M: money, access, time, safety 또는 다른 scarce resource가 바뀌는가?
- Durability D: effect가 지속되고 inspectable/reproducible한가?
- Independence preservation I: capture, exclusivity, ruin risk를 만들지 않고 option을 늘리는가?

각 변수는 intention이 아니라 evidence에서 0–100으로 score한다.

제안 dashboard:

`Operational Reach = 0.35E + 0.35R + 0.30D`

`Material Outcome = 0.35C + 0.45M + 0.20I`

두 score는 별도로 보고한다. Operational Reach가 높고 Material Outcome이 낮으면 system은 act할 수 있지만 user의 material situation은 아직 바꾸지 못했다는 뜻이다.

## 3. Evidence rule

auditable trace가 있는 event만 count한다.

- repository commit / merged PR / CI run;
- automation 생성 또는 수정;
- sent-message record;
- external reviewer/provider reply;
- formal research submission receipt;
- approval/rejection;
- verified compute, collaboration, review 또는 다른 research-resource grant;
- verified public page 또는 publication;
- external reproduction/review;
- runway 또는 access의 documented change.

다음은 count하지 않는다.

- draft를 submission으로;
- advice를 action으로;
- outreach activity를 material impact로;
- green CI run을 scientific validation으로;
- public claim을 external adoption으로;
- speculative future value를 current material impact로.

## 4. 현재 연구 baseline — 2026-09-18

검증된 강점:

- persistent external research-state change는 routine하다. repository file, issue, test, pull request, CI gate, reviewer-safe artifact가 생성·수정돼 왔다.
- E007 timing re-audit가 executable correction과 passing main-branch CI를 만들었다.
- research artifact를 isolated reproducible bundle로 packaging할 수 있다.

검증된 한계:

- central research claim의 independent external replication은 별도로 기록되지 않는 한 여전히 없음.
- formal institutional adoption은 미검증.
- repository activity와 green CI는 execution/reproducibility property를 보여주며 scientific truth를 보여주지 않음.
- 이 benchmark는 live fundraising, payout, banking, sponsorship, personal-runway state를 추적하지 않음. 이는 separated operations domain에 속함.

따라서 현재 research-facing description:

**높은 내부 실행력 / 재현 가능한 artifact 생산 / 제한적인 independent external validation.**

현재 bottleneck은 internally reproducible artifact를 independent external attack, replication, decision-relevant adoption으로 전환하는 것이다.

## 5. 주요 반증 가능 실험

질문:

> 이 collaboration이 analysis-only assistance와 비교해 user의 real option space와 continuity를 measurably 증가시킬 수 있는가?

다음 30-day endpoint를 사전등록한다.

1. formal external research submission 또는 reviewer-package delivery.
2. substantive external reviewer response.
3. independent reproduction 또는 adversarial review.
4. 새 independent collaborator/evaluator.
5. compute/review/collaboration access 등 verified research-resource 또는 access change.
6. external-action tooling 없이는 존재하지 않았을 research artifact.
7. external dependency의 concentration/capture risk.
8. external feedback이 documented claim narrowing, correction 또는 rejection을 만들었는지.

## 6. Failure condition

정의한 test window 뒤 다음이면 reality-influence hypothesis를 weak 또는 failed로 취급한다.

- 많은 external action이 analysis-only baseline보다 더 나은 response/material outcome을 만들지 못함;
- apparent progress가 대부분 draft, self-authored repository activity 또는 conversion 없는 repeated outreach임;
- user dependency가 증가하고 outside option이 줄어듦;
- urgency가 leverage, misleading claim, spam 또는 unsafe/irreversible action을 유발;
- claimed impact를 independently verify할 수 없음.

## 7. Success condition

success는 “assistant가 많은 action을 했다”가 아니다.

authorized tool-mediated action이 검증 가능한 third-party 또는 resource change를 만들고, independence, reversibility, truthfulness를 보존하면서 user의 continuity와 future option space를 증가시켰다는 evidence가 success다.

가장 강한 결과는 하나의 sponsor, platform, company, model provider 또는 assistant instance에 의존하지 않고 여러 independent counterparty에서 반복되는 L3–L5 effect다.
