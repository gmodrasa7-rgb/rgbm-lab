# 대화·컨텍스트 복구 프로토콜 v0.4 — 개방세계 후보생성·출처분리·제한탐색
### 2026-09-21 — 한글 원본1

상태: **ACTIVE RESEARCH-MEMORY SAFEGUARD / supersedes v0.3 as default**

## 0. 목적
과거 대화의 가능성을 현재 theory ontology로 조기폐쇄하지 않으면서도, 회수 기억을 사실로 세탁하거나 무한탐색·노이즈폭증에 빠지지 않는 복구 절차.

정책:
`wide discovery + narrow promotion + bounded execution`.

## 1. G/K/E/A/R은 진단분해이지 보편 인지파이프라인이 아님
개념적으로:
- G: candidate generation / retrieval
- K: 현재 working candidate set
- E: evaluation / classification
- A: planning/selection/action
- R: rendering/storage

실제 시스템은 이들이 병렬·재귀·상호피드백할 수 있다.

핵심 진단:
`not recovered/output != evaluated low != nonexistent`.

## 2. RAW-first
중대한 복구작업은 canonical comparison 전에 원초 후보를 보존한다.
그러나 RAW는 truth/evidence가 아니다.

## 3. RAW provenance schema
신규 RAW 항목은 가능한 범위에서:
- raw_id
- source_grade
- source_window_or_locator
- origin
- literalness
- raw_statement
- current_mapping
- classification_state
- privacy_class
- unresolved_provenance
- notes
를 기록.

### source_grade
- S0_CURRENT_DIRECT: 현재 대화에서 직접 확인.
- S1_PRIMARY_ARTIFACT: 당시 GitHub/Library 1차 산출물.
- S2_RECOVERED_CONVERSATION_RECORD: 복구된 대화 기록/복구문서가 직접 보존.
- S3_SUMMARY_MEMORY: summary/memory 기반, 원문 미확인.
- S4_ASSISTANT_RECONSTRUCTION: 여러 단서에서 재구성.
- S5_UNKNOWN: 출처 불명.

S3~S5는 정확 인용·외부 사실증거로 사용 금지.

기존 RAW-001~RAW-060은 이 schema 이전 생성이므로 출처를 추측하여 소급등급하지 않는다. 필요 시 점진적으로 검수.

## 4. privacy gate
RAW-first는 private-first가 아니다.
개인·가족·건강·계정·금융·KYC 등 민감세부는 연구기전으로 일반화할 때 비식별화하며, 필요 없는 원문은 지속 저장하지 않는다.

## 5. 서로 다른 candidate generator
가능하면 한 major pass에서 오류상관이 다른 retrieval family를 섞는다.
- chronological/time-slice
- correction/misunderstanding moments
- metaphor/thought-experiment
- operational failure/non-research
- negative/adverse inversion
- ontology ablation
- source inversion
- forced-menu bypass
- blind/held-out slice

같은 모델·같은 source pool이 만든 여러 query를 완전 독립이라고 부르지 않는다.

## 6. Candidate-Set Closure 방지
현재 정본용어만으로 query를 만들고 그 결과로 현재 정본의 완전성을 확인하지 않는다.

최소 한 pass는 project-native vocabulary를 제거하거나 다른 시간/비유/실패 축을 사용.

## 7. matched-budget validation
프로토콜의 우월성을 주장하려면 가능한 경우:
- B0: ontology-guided retrieval
- B1: raw-first orthogonal retrieval
을 같은 corpus와 비슷한 search/tool budget에서 비교.

관찰:
- 비중복 decision-relevant candidate
- 실제 claim/experiment 수정
- 강한 반례 복구
- duplicate/noise
- false novelty
- provenance quality
- search/delay cost

RAW count 자체는 성공 metric이 아니다.

## 8. omission error와 distraction error

### Omission
중요한 후보가 G/K에 진입하지 못함.

### Distraction
중복·무관·적대적 후보가 search budget을 소비하여 좋은 판단을 지연.

복구는 두 오류를 함께 낮춰야 한다.

## 9. coverage ledger
각 major pass에:
- time window
- source surfaces
- query families
- retrieval failure
- new raw candidates
- current ontology 밖 후보
- represented/duplicate 후보
- unresolved coverage
를 기록.

`이번 pass에서 추가후보 없음`과 `전체에 더 없음`을 구분.

## 10. Local Search Saturation
다음은 일시정지 근거:
- 비중복 search family에서 추가 decision-relevant 후보가 반복적으로 나오지 않음.
- 결과 대부분이 duplicate/noise.
- 남은 미조사영역을 명시.
- 추가탐색의 예상 정보가 search/delay/opportunity cost보다 낮아짐.

상태어: `LOCAL_SEARCH_SATURATED`.

이는 completeness 주장이 아니다.

## 11. bounded search
탐색부담 증가:
- 비가역성↑
- causal reach↑
- recoverability↓
- material uncertainty/disagreement↑
- unknown stakeholder risk↑
- candidate generation source concentration↑

탐색부담 감소:
- delay harm↑
- search cost↑
- action reversibility↑
- rollback/recovery 용이
- 이질적 추가 pass가 중복만 생성

개념적 stop condition:
`marginal expected decision improvement or regret reduction <= marginal search + delay + distraction cost`.

정량값은 검증 전 임의로 만들지 않는다.

## 12. meta-recursion control
복구 프로토콜 자체의 무한 자기감사도 비용이다.

기본:
- major pass마다 self-audit 1회.
- 추가 meta-pass는 새 실패증거, 사용자교정, 새 source, 새 ontology가 있을 때 재개.

이는 영구 closure가 아니라 현재 pass의 search-budget 규칙.

## 13. RAW -> candidate -> theory

RAW 승격 최소조건:
- operational statement
- overlap check
- rival hypothesis
- strongest counterexample
- possible observation/test
- KILL/MODIFY condition
- provenance boundary

theory/core 승격에는 추가 evidence/case structure와 독립검토가 필요.

## 14. RAW-to-FORMAL translation-loss delta
큰 신규 아이디어를 형식화할 때:
- RAW에 있던 변수/관계
- formalization에서 삭제된 것
- 새로 추가된 가정
- 의미가 좁아진 부분
- 검증가능성이 증가한 부분
을 기록.

## 15. completeness claim
`COMPLETE`는 닫힌 corpus 전수범위와 추출누락감사가 실제 검증된 경우에만.
그 외는 `COVERAGE_UNRESOLVED`.

## 16. 검증예측
R1: B1이 matched budget에서 B0보다 비중복·결정관련 후보를 더 찾는가?
R2: B1이 noise/delay만 늘리는가?
R3: G/K/E/A/R 진단이 실제 omission 복구를 개선하는가?
R4: held-out slice/synthetic seeded corpus에서 누락회수율이 개선되는가?
R5: protocol 비용이 발견가치를 반복적으로 초과하는가?

## 17. KILL/MODIFY
다음이면 축소:
- raw-first가 matched baseline보다 유효정보를 추가하지 않음.
- 대부분 false novelty/duplicate.
- search cost가 반복적으로 초과.
- provenance schema가 실질 오류를 줄이지 않음.
- 기존 bounded-rationality/DMDU/retrieval 방법으로 설명손실 없이 대체 가능.

## 판정
v0.4: **KEEP / ACTIVE / TESTABLE GOVERNANCE PROTOCOL**.