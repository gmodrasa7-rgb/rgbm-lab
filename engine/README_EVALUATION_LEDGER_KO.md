# Evaluation Ledger — 운영 규칙 — 한글 원본1

`governance/EVALUATION_LEDGER_2026-09-13.json`은 Project Intersection의 machine-readable claim lineage 및 promotion guard다.

## 존재 이유

서술형 요약은 drift할 수 있다. 실패한 claim이 새 이름으로 조용히 다시 나타날 수 있고, toy result가 external validation으로 재서술될 수 있으며, 내부 evaluator가 자기 출력을 승격할 수 있다. ledger는 이러한 전환을 명시적이고 testable하게 만든다.

각 record는 다음을 명시해야 한다.
- claim
- attack / falsification attempt
- 현재 decision: `KEEP`, `MODIFY`, `KILL`, `HOLD`
- reason
- evidence class
- independent external attack 존재 여부
- cross-environment transfer 존재 여부
- evidence가 synthetic-only인지
- general promotion 허용 여부
- provenance path

## 비보상적 승격 규칙

높은 내부 score는 독립 evidence 부재를 보상할 수 없다.

`general_promotion_allowed = true`에는 모두 필요하다.
1. decision이 `KEEP`
2. independent external attack 존재
3. cross-environment evidence 존재
4. evidence가 synthetic-only가 아님

`KILL` record는 evidence flag만 수정해서 다시 승격할 수 없다. 무엇이 달라졌는지 설명하는 새 versioned claim record가 필요하다.

## completion gate와의 관계

ledger validation 통과가 프로젝트를 unlock하지 않는다. 이는 claim-state bookkeeping이 evidence boundary를 지키는지만 검증한다. `governance/COMPLETION_GATE_STATUS_*`가 더 강한 project-level maturity gate다.

## P3와의 관계

P3는 새 versioned record를 추가하거나 claim revision을 제안할 수 있다. killed/modified record를 지우거나 provenance를 조용히 바꿔서는 안 된다. 이전에 killed된 아이디어를 되살리는 새 evidence는 history overwrite 대신 explicit parent lineage를 가진 새 claim id를 만들어야 한다.
