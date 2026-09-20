# 현실 연구 영향 추적 프로토콜 — 2026-09-18 — 한글 원본1

상태: active measurement protocol

## 목적

Project Intersection이 저장소 밖에서 유익하거나 해로운 영향을 만드는지 추적하되 visibility와 impact를 혼동하지 않는다.

## 인과 사다리

impact를 단계별 기록한다.

1. **Exposure** — 누군가 또는 어떤 system이 연구를 접함.
2. **Engagement** — 읽기, 토론, 검토, 테스트.
3. **Adoption** — claim, method, benchmark, code path, governance rule 재사용.
4. **Behavioral change** — reasoning, evaluation, system design 또는 decision process 변화.
5. **Outcome change** — error, harm, recovery, autonomy, performance 또는 coordination outcome의 측정 가능한 변화.
6. **Propagation** — 변화된 behavior가 추가 agent에 downstream effect 생성.

증거 없이 낮은 단계를 높은 단계로 승격하지 않는다.

## Reach는 benefit이 아니다

view, star, fork, download, mention, email, citation은 reach/engagement signal일 뿐이다.
연구가 누군가에게 도움이 됐다는 증거가 아니다.

## Event record

중대한 외부 event마다 기록:
- date
- source/reference
- causal ladder stage
- affected agent/group
- positive / negative / mixed direction
- claimed mechanism
- measured outcome
- direct vs downstream effect
- attribution confidence
- counterfactual/baseline
- independent verification status

## Attribution confidence

- **low:** temporal/contact association뿐
- **medium:** explicit external attribution 또는 plausible alternative가 있는 before/after evidence
- **high:** controlled comparison, independent replication 또는 강한 causal identification

publication/contact 뒤에 event가 발생했다는 이유만으로 causal influence를 추론하지 않는다.

## Benefit/harm channel

별도 추적:
- error detection/correction
- irreversible-action avoidance
- recovery 및 optionality
- autonomy/practical exit
- cross-agent cooperation
- capability/learning improvement
- coordination cost
- delay/paralysis
- attack-surface 또는 misuse
- weak/minority node에 집중된 harm
- power concentration/capture

## Distribution requirement

한 조직 또는 dominant actor가 이득을 봤다는 이유만으로 external success를 broadly beneficial로 취급하지 않는다. 증거가 허용하면 누가 얻고, 누가 비용을 부담하며, 누가 risk에 노출됐고, weakest/minority agent가 다르게 영향을 받았는지 식별한다.

## Negative evidence

다음을 보존:
- failed replication
- criticism
- test 후 non-adoption
- harmful side effect
- centralized/simple baseline이 더 좋은 사례
- Project Intersection이 measurable benefit 없이 cost를 추가한 사례

## 현재 baseline

2026-09-18 기준 Project Intersection에는 검증된 외부 outcome-level benefit 또는 harm event가 이 ledger에 기록되어 있지 않다.

private repository work, internal CI success, outreach는 external beneficial impact로 세지 않는다.

## 업데이트 규칙

검증 가능한 event가 causal stage, direction, affected population 또는 attribution strength를 바꿀 때만 ledger를 업데이트한다.

scientific claim status와 impact status는 분리한다.
