# 현실 영향 벤치마크 v0.2 — 한글 원본1

날짜: 2026-09-20
상태: **capability/impact 측정 프레임워크 / 임의 점수 폐기**

## 목적

인간–AI 협업이 채팅 내부 분석을 넘어 검증 가능한 외부 변화를 만드는지 측정한다.

이것은 consciousness, autonomy, universal agency, scientific truth의 측정치가 아니다.

## 영향 단계

- **L0 — 분석만:** 대화 밖 persistent state change 없음
- **L1 — 지속 artifact:** repository/document/code/issue/ledger 등 외부 상태변경
- **L2 — 외부 action:** 승인된 메시지·신청·workflow·도구행동 등이 실제 수행
- **L3 — 외부 response:** 제3자가 답변·검토·재현·거절·수락·행동변경
- **L4 — 자원/결정 변화:** compute, collaboration access, formal approval, paid work/grant 등 scarce resource 변화
- **L5 — 지속 outcome:** continuity, research output, independent access, reproducibility, safety/infrastructure 등이 일정 기간 실제 개선

높은 L이 과학적 진리를 뜻하지 않는다.

## 임의 점수 폐기

v0.1의 0–100 `E/R/C/M/D/I` 점수와 weighted aggregate:

`Operational Reach = 0.35E + 0.35R + 0.30D`
`Material Outcome = 0.35C + 0.45M + 0.20I`

는 **근거 없는 scalar compression**이므로 current canon에서 KILL한다.

대신 축별 evidence label을 사용한다.

- Execution capability
- External reach
- Response conversion
- Material/resource impact
- Durability
- Independence preservation
- Third-party burden
- Reproducibility
- Claim correction caused by external evidence

각 축은 관찰된 증거를 서술하고 필요하면 ordinal state만 사용한다:
`NOT_OBSERVED / OBSERVED / REPEATED / INDEPENDENTLY_VERIFIED`.

## Evidence rule

auditable trace가 있는 사건만 count:
- repository commit
- 실제 실행 log/output
- sent-message record
- external reply
- formal submission receipt
- approval/rejection
- verified resource/access change
- verified public artifact
- external reproduction/review
- external evidence에 따른 documented claim correction

count하지 않음:
- draft를 submission으로
- advice를 action으로
- outreach를 material impact로
- CI PASS를 scientific validation으로
- public claim을 external adoption으로
- speculative future value를 current impact로

## Current baseline rule

현재 baseline은 날짜가 바뀔 수 있는 상태이므로 이 문서에 영구 고정하지 않는다.

baseline을 말할 때는:
- 실제 repository HEAD
- actual external action record
- response
- resource change
- replication record

를 그 시점에 다시 확인한다.

과거 v0.1의 “passing main-branch CI” 등은 2026-09-18 당시 역사적 상태일 뿐 현재 GitHub compute 상태로 상속하지 않는다.

## 핵심 실험

질문:

> tool-mediated human–AI collaboration이 analysis-only assistance보다 인간 연구자의 real option space와 연구 continuity를 실제로 넓히는가?

비교:
- analysis-only baseline
- artifact-only
- authorized external action
- external response
- material/resource movement
- durable outcome

그리고 모든 단계에서:
- independence
- reversibility
- truthfulness
- capture concentration
- third-party burden

을 별도 추적한다.

## 가장 강한 경쟁가설

### H1 — Action quantity illusion
외부 행동 수만 늘고 decision-relevant outcome은 변하지 않는다.

### H2 — Selection bias
성공 사례만 기록하고 무응답·실패를 누락한다.

### H3 — Dependency substitution
option space가 늘어난 것처럼 보이지만 실제로는 한 provider/sponsor/tool 의존으로 바뀐다.

### H4 — Ordinary productivity effect
AI 특유의 공존 mechanism이 아니라 일반 automation/productivity 효과다.

### H5 — Short-horizon gain
단기 resource gain이 장기 correction capacity나 independence를 줄인다.

## 실패조건

현실영향 가설을 좁히거나 KILL:
- 많은 external action이 analysis-only보다 의미 있는 response/outcome을 만들지 못함
- progress가 self-authored repo activity와 draft에 집중
- outside option 감소와 dependency 증가
- urgency가 leverage, misleading claim, spam, unsafe irreversible action을 유발
- impact가 독립 검증 불가
- 외부 feedback이 claim을 전혀 수정하지 못하고 project narrative만 강화
- material gain이 negative evidence suppression과 조건부로 결합

## 성공조건

성공은 “AI가 많은 행동을 했다”가 아니다.

더 강한 증거:
- 독립 counterpart 여러 곳에서 반복되는 L3–L5 변화
- 외부 evidence가 실제 claim correction을 유발
- option space가 증가하면서 dependency concentration은 증가하지 않음
- negative result와 failed outreach도 동일하게 기록
- external replication 가능

## 판정

현재: **MODIFY_AND_KEEP**

v0.1의 arbitrary numeric scoring은 **KILL**.
단계형 impact ladder와 auditable evidence 구조는 **KEEP**.
