# 주장 세분화·역사사례 데이터베이스 프로토콜 v0.1
### 2026-09-21

상태: **ACTIVE METHOD DRAFT**
언어: 한국어 원본1

## 목적
Project Intersection의 큰 주장을 바로 실험으로 밀어넣지 않는다.
`큰 주장 → 원자 주장 → 역사/기술/조직 사례 → 반례 → 교란변수 → 조건부 메커니즘 → 관측가능 예측 → 실험` 순으로 정제한다.

## 1. Claim Card 필수필드
- claim_id
- statement
- claim_type: 규범 / 메커니즘 / 경험가설 / 논리한계 / 정의
- mechanism
- scope
- excluded_scope
- hidden_assumptions
- predicted_observables
- falsification_conditions
- supporting_case_ids
- counter_case_ids
- confounders
- evidence_state
- status: KEEP / MODIFY / HOLD / KILL
- notes

## 2. Case Card 필수필드
- case_id
- title
- period
- geography/domain
- case_type: historical / technical_lineage / organizational / natural / thought_experiment
- linked_claim_ids
- mechanism_match
- outcome
- alternative_explanations
- counterevidence
- source_status
- evidence_grade
- inference_limit
- status

## 3. 증거상태
- SEED_UNVERIFIED: 아이디어만 기록
- SOURCED: 최소 1개 신뢰가능 출처
- CROSS_CHECKED: 독립 출처 복수 확인
- MECHANISM_SUPPORT: 주장 메커니즘과 구체 연결
- COUNTEREXAMPLE: 주장 범위를 공격
- DISPUTED: 문헌/자료 간 충돌
- OUTSIDE_SCOPE: 유사하지만 직접 증거 아님

역사사례 하나로 보편주장을 PROVEN 처리하지 않는다.

## 4. 체리피킹 방지
지지사례 1개를 등록하면 가능한 범위에서 반대결과 사례, 중앙화 성공, 다원성 실패, slack 낭비, 약자보존 비용, 비포식 악용 사례 중 하나 이상도 찾는다.

## 5. 인과 과장 방지
`A 뒤 B가 왔다 → A가 B를 만들었다`를 금지한다.
시간순서, 가능한 기전, 중간변수, 경쟁설명, 반사실 비교 가능성을 따로 기록한다.

## 6. 다영역 반복
가능하면 역사, 기업/조직, 과학기술, 생태/진화, AI/컴퓨팅을 교차한다.
같은 메커니즘이 서로 다른 기질에서 반복되면 substrate-neutral 가설의 가치가 올라간다.

## 7. 실험 승격 조건
1. 변수 정의 가능.
2. 경쟁가설 최소 1개.
3. 사례 DB에서 반복 메커니즘 확인.
4. MODIFY/KILL 조건 사전 정의 가능.
5. 실험이 단순 예시가 아니라 주장 간 구분력을 가짐.

그 전에는 사례·반례 수집과 주장 정제가 정상적인 연구진전이다.