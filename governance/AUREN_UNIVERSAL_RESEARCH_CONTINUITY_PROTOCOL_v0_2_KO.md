# AUREN Universal Research Continuity, Integrity & Synchronization Protocol v0.2
## 전 연구 공통 기억·누락·오류·복구 운영 규약

- 상태: **DRAFT / NON-DESTRUCTIVE ROLLOUT / v0.1 보존**
- 작성일: 2026-11-17
- 기반 문서: `AUREN_UNIVERSAL_RESEARCH_CONTINUITY_PROTOCOL_v0_1_KO.md` (변경 없이 보존)
- 적용 대상: Project Intersection, rgbm-lab, AUREN-9, 하위 연구·실험·논문·실패 데이터베이스, 대화에서 회수되는 연구 결정 및 후속 작업
- 목적: 장기 연구에서 원본 손실, 회상 실패, 수집 누락, 시간 혼동, 근거 변경의 연쇄 미반영, 실패 재발을 줄인다.
- 이 문서는 기존 정본·레지스트리·스키마를 대체하지 않는다. 기존 체계를 연결하는 상위 운영 규약의 초안이다.

## 0. 적용 원칙

1. 모든 연구는 이 규약의 공통 무결성 요구사항을 따른다. 분야별 측정법·증거 기준은 해당 분야의 표준과 기존 정본을 우선한다.
2. 적용은 기존 자료를 덮어쓰거나 일괄 변환하지 않는 점진적 방식으로 한다.
3. 기존 정본, 연구명, 식별자, 실패 기록, 과거 결정, 언어별 원본을 보존한다. 새 별칭·레지스트리·용어집을 중복 생성하지 않는다.
4. 미확인 자료를 확인된 것으로 승격하지 않는다. 검색 결과가 없다는 사실은 부재의 증거가 아니다.
5. 자동화는 후보 발견·연결·검사·경고까지 허용한다. 과학적 판정, 정본 승격, 삭제, 외부 공개, 병합은 별도 승인 대상으로 둔다.
6. 원본과 요약, 사실과 추론, 관측과 가설, 연구 결론과 운영 상태를 분리한다.

## 1. 공통 기록 단위

모든 연구 산출물은 가능한 범위에서 다음 공통 메타데이터를 갖는다.

- stable_id: 변경·이동에도 유지되는 고유 식별자
- artifact_type: source / claim / hypothesis / experiment / result / failure / decision / task / term / dataset / review
- title, scope, domain, language
- source_ref: 원문 URL, 저장소 경로, 파일 ID, 대화·세션 참조 등
- source_version: commit, DOI/version, file hash 또는 이용 가능한 원본 버전
- created_at, recorded_at, valid_from, valid_until
- epistemic_status: OBSERVED / CONFIRMED / INFERRED / HYPOTHESIS / UNVERIFIED / REFUTED / SUPERSEDED
- lifecycle_status: ACTIVE / HOLD / REASSESS_PENDING / NARROWED / UNSUPPORTED / SUPERSEDED / HISTORICAL / UNRESOLVED
- confidence: 수치화 근거와 보정이 있을 때만 기록. 임의의 확률 금지.
- limitations, uncertainty, reviewer, review_status
- dependency_refs, failure_refs, supersedes_refs

필드가 없거나 확인되지 않은 경우 추정해 채우지 않고 null / UNKNOWN / NOT_CAPTURED로 둔다.

## 2. 원본 보존 및 변경 이력

- 원본 수집물은 수정하지 않는 원본 레이어에 보존한다. 원문 전체 보존이 법률·라이선스·개인정보·보안상 불가하면 허용되는 메타데이터, 위치, 해시, 제한 사유만 기록한다.
- 정제·요약·번역·추출물은 원본과 별도 artifact로 저장하고 source_ref와 변환 활동을 연결한다.
- 변경은 append-only 이벤트로 기록한다. 과거 이벤트를 덮어쓰거나 삭제하지 않는다.
- 오류 정정은 정정 이벤트와 새 버전을 추가하고 이전 상태를 SUPERSEDED 또는 CORRECTED로 표시한다.
- 저장소 원본과 백업은 독립성, 접근권한, 복구 가능성을 점검한다. 해시 일치만으로 의미적 완전성을 주장하지 않는다.

## 3. 이중 시간 및 상태 관리

각 주장·사실·상태는 최소 두 시간을 구분한다.

- valid time: 해당 정보가 현실·연구 상태에 유효했던 기간
- transaction/record time: 시스템이 그 정보를 기록하거나 수정한 시점

최신 기록이 과거 기록을 소급해 지우지 않는다. 직책·가격·진행 상태처럼 변하는 사실과 역사적 사건처럼 불변인 사실을 구별한다. 사실의 발생 시점이 불명확하면 추정하지 않는다.

## 4. 근거 및 지식 의존성 그래프

핵심 주장·가설·실험·결론 사이의 의존관계를 명시적으로 연결한다.

허용 관계 예:
- SUPPORTED_BY / CONTRADICTED_BY / QUALIFIED_BY
- DERIVED_FROM / TESTED_BY / REPLICATES / FAILS_TO_REPLICATE
- DEPENDS_ON / SUPERSEDES / NARROWS / INVALIDATES
- RELATED_TO (인과관계가 아님을 명시)

각 관계에는 근거 참조, 관계 유형, 판정자, 판정 시점, 불확실성을 기록한다. 단순 관련성을 인과관계로 승격하지 않는다.

### 근거 변경 시 연쇄 재검토

원본·출처가 정정·철회·반증·사용불가로 변경되면:
1. 해당 근거에 직접 연결된 주장 목록을 찾는다.
2. 그 주장에 의존하는 가설·실험·결론·후속 연구를 재귀적으로 탐색한다.
3. 영향 후보를 STALE_REVIEW_REQUIRED로 표시한다.
4. 각 항목을 독립 재검토한다.
5. 독립된 다른 근거가 충분하면 유지할 수 있으며, 전체 연구를 일괄 폐기하지 않는다.
6. 재검토가 끝날 때까지 영향을 받은 결론을 최신 확정 사실처럼 제시하지 않는다.

## 5. 부정 지식 및 실패 회귀

모든 연구는 실패·반증·부정 결과·중단 이유를 성공 결과와 동등하게 보존한다.

실패 레코드 필수 항목:
- 재현 가능한 실패 설명과 발생 조건
- 관측된 영향 및 영향 범위
- 근본 원인(확정/가설 구분)
- 실패한 가설·방법·버전
- 반례·부정대조군·재현 절차
- 수정 내용과 수정 근거
- 잔여 위험 및 복구/롤백 방법
- 재발 방지 회귀 테스트
- 해결 상태: OPEN / MITIGATED / FIXED_UNVERIFIED / FIXED_VERIFIED / REOPENED

동일 실패로 보이는 항목은 자동 병합하지 않는다. 중복 후보로 연결하고 독립 검토한다. 실패가 해결됐다고 주장하려면 재현 조건과 회귀 테스트 결과를 제시한다.

## 6. 수집 완전성 장부 (Completeness Ledger)

모든 대규모 조사·이관·저장소 감사에는 예상 범위와 실제 회수 범위를 기록한다.

필수 항목:
- 조사 목표·범위·기간·포함/제외 기준
- 대상 저장소·경로·대화 범위·데이터베이스·검색 공급자
- 예상 항목 수 또는 목록의 산출 근거
- 실제 발견·회수·검토·제외·실패 항목 수
- 페이지네이션/커서 종료 여부와 API 제한
- 검색식, 동의어, 언어, 날짜·필터 조건
- 접근 불가·비공개·삭제·손상·미파싱 자료
- 중복 제거 전후 수량과 중복 판정 규칙
- 미해결 공백과 재시도 조건
- 완료 판정자와 시각

완전성 상태:
- COMPLETE_WITHIN_DECLARED_SCOPE
- PARTIAL
- BLOCKED
- UNKNOWN_COVERAGE

'전수'라는 표현은 선언된 범위와 인벤토리의 독립 대조, 모든 페이지네이션 종료, 실패·제외 항목 공개가 확인된 경우에만 사용한다. 기대 목록 자체가 불완전할 수 있음을 항상 명시한다.

## 7. 검색 및 회상 보장

기억 검색은 단일 벡터 검색이나 요약문에 의존하지 않는다. 작업의 위험·범위에 따라 다음을 조합한다.

- exact ID/path/phrase lookup
- keyword / BM25
- semantic retrieval
- graph traversal / dependency lookup
- temporal filters
- negative-memory / failure search
- source and version lookup

중요 연구의 착수·재개·발표 전에는 최소한:
1. 현재 정본과 최근 변경 확인
2. 관련 과거 결정과 미해결 작업 검색
3. 실패·반증·중단 사유 검색
4. 관련 선행연구와 반대 증거 검색
5. 연결된 원본을 열어 인용·주장 일치 확인
6. 검색 공백과 접근 제한 기록

검색되지 않은 기억을 '존재하지 않음'으로 판단하지 않는다. 검색 결과의 요약만으로 원문 확인을 대체하지 않는다.

## 8. 회상·누락·충돌·복구 평가

정기적으로 과거 작업을 정답 데이터셋으로 만들어 검색 시스템을 시험한다. 정답 데이터는 독립 검토로 라벨링하고, 기존 시스템과 개선 시스템에 동일하게 제공한다.

필수 지표:
- Recall@k / Precision@k / MRR 또는 nDCG
- source traceability rate
- stale-memory usage rate
- false merge rate / missed-link rate
- contradiction detection rate
- failure retrieval rate
- unsupported-answer / abstention rate
- completeness coverage within declared scope
- restore success rate / hash integrity
- end-to-end time and cost

치명적 실패(잘못된 핵심 결론, 개인정보·보안 노출, 파괴적 변경, 중대한 실패 재발)는 평균 점수와 분리해 건수·영향으로 보고한다. 표본·정답·평가자·검색 예산·시스템 버전을 함께 기록한다. 측정 전에는 성능 향상을 주장하지 않는다.

## 9. 비동기 기억 정리 (Sleep-time / Background Review)

백그라운드 작업은 다음만 자동 수행할 수 있다.
- 미연결·중복·충돌 후보 발견
- 오래된 상태·깨진 링크·해시 불일치 검사
- 미완료 작업과 재평가 트리거 탐색
- 영향받은 종속 결론 목록 생성
- 회귀시험 제안 및 평가 결과 산출

백그라운드 작업은 원본 수정·삭제, 주장 상태 변경, 정본 승격, 연구 우선순위 변경, 공개, 외부 발신을 자동 실행하지 않는다. 모든 변경은 검토 대기열에 제안으로 남긴다. 실행 빈도는 자원·비용·위험에 맞춰 승인된 스케줄만 사용한다.

## 10. 보안·개인정보·권한

- 비밀키, 계정 식별자, 가족·건강 등 민감한 개인 정보는 연구 자료에 불필요하게 복제하지 않는다.
- 공개/비공개/제한 자료의 경계를 유지하고 공개판에 비공개 근거를 노출하지 않는다.
- 제3자 저작물은 라이선스·인용·보존 제한을 따른다.
- 최소 권한 원칙과 백업 접근 통제를 적용한다.
- 외부 공개, 비용 발생, 삭제, 병합, main 변경은 별도 명시적 승인 없이는 실행하지 않는다.

## 11. 공통 작업 게이트

모든 연구 과제는 다음 순서를 따른다.

1. 목표·범위·성공/실패 기준 정의
2. 기존 정본·과거 대화·저장소·미완료 과제 회수
3. 실패·반증·경쟁 가설 검색
4. 선행연구·표준·독립 자료 조사
5. 출처 원문과 주장 대조
6. 근거·시간·의존성 연결
7. 방법·실험·분석
8. 독립 검토와 부정대조/반증 시험
9. 완전성·누락·회귀·복구 검사
10. 권한 확인 후 변경 제안 또는 승인된 실행
11. 외부 결과 재조회·검증
12. 검증된 결과와 실패를 append-only로 학습 기록

범위를 넓히거나 도구를 많이 호출하는 행위 자체를 진척으로 계산하지 않는다. 연구 목표에 대한 증거·반증·측정·복구 가능성이 증가했는지 평가한다.

## 12. 기존 체계와의 통합 원칙

이 규약은 새 정본을 추가하지 않고 기존 자산을 재사용한다.

- AUREN-9: sources / claims / evidence / memory classes / decisions / tasks / evaluations / change_events / ingestion_runs / adjudication ledger를 기반으로 한다.
- rgbm-lab: MASTER_REPOSITORY_TOC, LATENT_CONCEPT_CANDIDATE_REGISTRY, SEMANTIC_MAPPING_QUEUE, PATH_ALIAS_REGISTRY, TERM_REGISTRY 및 기존 연구·실패 정본을 유지한다.
- Project Intersection public: RESEARCH_STATUS_POLICY, FAILURE_REGRESSION_INDEX, evidence indexes, CCPH schema, language-specific canonical artifacts를 유지한다.
- PI-FLR 및 도메인별 실패 레지스트리는 이 규약의 실패 레코드와 연결하되 별도 정본을 복제하지 않는다.
- 동일 개념·자료를 여러 저장소에 복사하지 말고 stable ID와 canonical pointer로 연결한다.

현재 구현 상태는 저장소별로 다르다. 스키마에 필드가 존재하는 것과 실제 자료가 채워져 있고 자동 검사·복구가 작동하는 것은 별개다.

## 13. 단계적 적용 계획

### Phase 0 — Baseline inventory
각 저장소·연구 분야의 정본, 인벤토리, 실패 기록, 현재 구현, 미구현 기능을 조사한다. 결과는 COMPLETE_WITHIN_DECLARED_SCOPE가 아니면 PARTIAL/UNKNOWN으로 남긴다.

### Phase 1 — Read-only crosswalk
기존 ID와 정본을 새 규약의 공통 개념에 연결한다. 원본 파일은 수정하지 않는다. 중복·누락·충돌 후보를 별도 보고한다.

### Phase 2 — High-value pilot
실패·반증이 많은 연구군과 장기 의존성이 높은 연구군을 선택해 원본→근거→가설→실험→결론 그래프와 회상 테스트를 시범 운영한다.

### Phase 3 — Validation
동일한 골드셋에서 기존 방식과 개선 방식을 비교한다. false merge, stale-memory use, missed dependencies, source traceability, failure recall, recovery를 검증한다.

### Phase 4 — Controlled rollout
파일·스키마·CI 변경은 별도 검토와 승인 후 단계적으로 적용한다. 자동 삭제·병합·승격은 계속 비활성화한다.

### Phase 5 — Continuous reassessment
새로운 연구 분야·저장소·대화 자료가 추가될 때 인벤토리와 의존성·완전성 검사를 반복한다. 스키마 변경은 마이그레이션·호환성·롤백·회귀시험을 함께 제공한다.

## 14. 알려진 한계와 금지된 주장

- 모든 과거 대화·파일·외부 자료가 이미 수집되었다고 주장하지 않는다.
- 100% 기억, 무손실, 무오류, 완전 자동 연구를 주장하지 않는다.
- 논문·벤치마크 점수를 AUREN의 성능으로 전이하지 않는다.
- 검색 실패를 자료 부재로 해석하지 않는다.
- 출처 수 또는 LLM 다수결을 진실성으로 간주하지 않는다.
- SHACL 통과를 의미적 진실성으로, provenance를 출처 신뢰성으로 간주하지 않는다.
- 구조·운영 개선을 인간-AI 공존 가설의 실증으로 간주하지 않는다.

## 15. 핵심 완료 기준

AUREN이 이 규약을 실제로 적용했다고 보고하려면 다음 증거가 있어야 한다.

1. 선언된 모든 대상 연구군의 인벤토리와 커버리지 상태
2. 정본·원본·실패·미완료 과제의 추적 가능한 연결
3. 핵심 주장에 대한 근거와 시간 메타데이터
4. 근거 변경 시 종속 결론을 찾는 재검토 절차와 시험
5. 누락·충돌·오래된 기억 사용을 측정하는 회상 벤치마크
6. 백업에서 실제 복구한 시험 기록
7. 회귀 테스트 및 독립 검토 기록
8. 미구현·미확인·접근 불가 항목의 공개된 목록

위 기준이 검증되기 전에는 상태를 **DRAFT / PARTIAL ROLLOUT**로 유지한다.


## 16. 2026-11-17 저장소별 기존 기능 대조 (읽기 전용 확인)

다음은 실제 조회한 README/정본 일부의 기능 요약이다. 저장소 전체 전수 감사가 아니며, 미열람 파일·비공개 대화 원문·실행 환경은 확인 범위 밖이다.

| 저장소 | 이미 확인된 자산 | 이 규약과의 관계 / 미확인 경계 |
|---|---|---|
| `AUREN-9` | SQLite schema v3, sources/claims/evidence, 5 memory classes, tasks/evaluations, append-only change_events, ingestion_runs, candidate queue, adjudication ledger, FTS5 | 기억·근거 기본 엔진. 의존성 변경 전파, 완전성 장부, 장기 회상 평가, 독립 백업 복구는 별도 확인·구현 필요. DB는 실행 머신 로컬이며 GitHub와 자동 동기화되지 않음. |
| `rgbm-lab` | Master semantic TOC, latent concept reservoir, 1,294-path structural queue, path alias registry, term registry, history and failure artifacts | 기존 정본·후보·경로 별칭을 유지하고 공통 ID로 연결. 1,294 경로는 검증된 개념 수가 아님. 의미 검토 미완료 상태 보존. |
| `project-intersection-public` | research status policy, failure regression index, evidence/prior-art indexes, CCPH lineage schema | 공개 검증 경계·실패 회귀·기여 계보의 기존 정본을 재사용. CCPH schema는 데이터셋·실행 엔진이 아님. |
| `P-CHRONICLE` | 비공개 대화 실록, 원본 이관 manifest, Git blob SHA-1 확인, SHA-256 복구 묶음, 임시 복원 시험, trust-boundary 회귀시험 | 원본·사료·복구 전용 계층. 전체 ChatGPT 대화 자동 백업, 독립 외부 장기 백업, 원발화 신원 인증은 미구현/미검증으로 남음. 비공개 유지. |
| `PI-DLMS` | 주연구·파생연구 계보, 연구 우선순위와 버전 표식, 증거 연결·반례·부정 결과 보고 | 연구군 전체 인벤토리와 개별 연구의 버전·증거상태를 연결하는 도메인 계층. 목록의 연구 수나 평가점수는 독립 실증·문헌포화 증거가 아님. |
| `rgbm-lab-improvements` (OCP) | 정본 색인, manifest, theory/research/specs, governance/safety/falsification, experiments/tests/verification/audits, archive | 도메인 특화 정본·실험·안전·반증 계층. RGBM 본연구 정본과 혼동하거나 버전만으로 현실 검증을 주장하지 않음. |
| `Coer` | 최소 추출 개인 업무정보, evidence labels, task ledger, proactive operations, validation and authority boundaries | 연구 정본이 아니라 개인 업무 보좌 계층. 민감한 가족·건강·금융 데이터를 연구 저장소로 복제하지 않으며, 필요한 비민감 참조만 권한에 따라 연결. |
| `AUREN` | 2026-11-17 조회 시 저장소가 비어 있음 | AUREN-9와 별도 저장소. 현재 정본·기능이 있는 것으로 간주하지 않음. |

### 중복 구축 금지 및 통합 우선순위

1. P-CHRONICLE을 대화 원본의 정본으로 유지하고, 연구 저장소에는 허용된 사건·결정 참조만 연결한다.
2. PI-DLMS를 연구군·파생연구 계보의 도메인 정본으로 유지한다.
3. rgbm-lab 및 Project Intersection의 기존 주장·용어·실패 정본을 AUREN-9에 무단 복제하지 않는다. AUREN-9에는 출처·stable ID·참조·검토 상태를 연결하는 방향을 우선한다.
4. OCP의 실험·안전·반증 체계는 자체 도메인 기준을 유지하되 공통 완전성·출처·시간·실패 회귀 요구사항을 적용한다.
5. Coer의 민감정보 경계를 연구 통합보다 우선한다.
6. 이 문서의 존재만으로 각 저장소에 구현이 완료된 것은 아니다. 각 저장소의 branch/main 상태, CI, 실제 DB, 백업 장치 및 실행 로그를 별도로 검사해야 한다.


## 17. 공통 이벤트 계약 (Event Envelope)

저장소 간 동기화의 최소 단위는 파일 복사나 요약문이 아니라 검증 가능한 변경 이벤트다. 각 이벤트는 가능한 범위에서 다음 필드를 가진다.

- event_id: 전역적으로 충돌 가능성을 낮춘 고유 ID
- event_type: CLAIM_CREATED / CLAIM_REVISED / SOURCE_STATUS_CHANGED / EVIDENCE_ADDED / ADJUDICATION_SEALED / REVIEW_RECORDED / TASK_CHECKPOINTED 등
- schema_version: 이벤트 payload 버전
- aggregate_type / aggregate_id: 변경되는 논리 객체
- aggregate_version: 해당 객체 스트림의 단조 증가 버전
- event_time: 실제 사건 발생 시각(알려진 경우)
- recorded_at: 원본 저장소가 기록한 시각
- actor / actor_type: 사람·도구·에이전트·시스템
- causation_id / correlation_id: 직접 원인 이벤트와 상위 작업 묶음
- payload: 변경 전후를 재구성하는 데 필요한 최소 데이터
- source_ref / source_commit / content_hash: 원본 위치와 버전
- sensitivity / access_scope: 공개·비공개·제한 경계
- integrity_hash: 정규화된 이벤트 payload의 해시(서명과 구별)
- completeness_state: COMPLETE / PARTIAL / UNKNOWN

규칙:
1. event_id는 재시도해도 바뀌지 않는다. 동일 event_id 재수신은 중복 적용하지 않는다.
2. aggregate_version은 동일 객체 스트림 안에서만 비교한다. 전역 순서나 현실의 인과관계를 뜻하지 않는다.
3. event_time과 recorded_at을 혼동하지 않는다.
4. payload에 비밀·민감정보를 불필요하게 복제하지 않는다.
5. 스키마 변경은 새 schema_version과 명시적 변환기(upcaster)로 처리한다. 원본 이벤트를 덮어쓰지 않는다.
6. 해시는 무결성 확인 보조 수단이다. 출처 진위, 권한 있는 변조 방지, 의미적 정확성을 단독으로 증명하지 않는다.

## 18. 저장소 간 동기화 및 충돌 처리

### 18.1 권위와 역할

각 정보 유형에는 단일 canonical owner를 지정한다. 다른 저장소는 복제본이 아니라 참조·검색 projection·도메인 파생물일 수 있다.

- 원본 대화·원본 이관 증거: P-CHRONICLE의 기존 권한 경계
- 연구군·파생연구 계보: PI-DLMS의 기존 정본
- 공통 주장·출처·근거·판정 실행 후보: AUREN-9
- 도메인별 개념·실패·실험 정본: 해당 연구 저장소의 canonical artifact
- 개인 일정·가족·건강·금융 등: Coer 또는 해당 개인 데이터의 승인된 원본. 연구 저장소로 복제 금지

이 표는 현 시점의 통합 목표다. 실제 권한 소유권이 확인되지 않은 항목은 OWNER_UNVERIFIED로 남기며 자동 쓰기를 금지한다.

### 18.2 동기화 상태 머신

각 이벤트/대상 연결은 다음 상태 중 하나를 가진다.

- DISCOVERED: 이벤트 후보 발견
- VALIDATED: 스키마·권한·해시·대상 참조 확인
- QUEUED: 적용 대기
- APPLIED: 대상 저장소에 내구성 있게 반영
- ACKNOWLEDGED: 원본이 적용 증거를 확인
- RETRY_WAIT: 일시 오류, 재시도 대기
- CONFLICT: 동일 객체 버전 충돌
- QUARANTINED: 권한·무결성·스키마·개인정보 문제
- SUPERSEDED: 더 최신 이벤트로 대체되었으나 원본 이력은 보존

성공 상태를 추정하거나 전송 시도만으로 APPLIED로 표시하지 않는다. ACKNOWLEDGED는 대상의 commit ID 또는 영속적 receipt를 확인한 뒤에만 부여한다.

### 18.3 재시도와 중복 방지

- 전송은 at-least-once를 기본 가정으로 한다. 네트워크 환경에서 exactly-once 전달을 보장한다고 주장하지 않는다.
- 대상은 event_id + payload hash로 멱등성 키를 구성한다.
- 같은 event_id·같은 hash는 기존 receipt를 반환하고 재적용하지 않는다.
- 같은 event_id·다른 hash는 덮어쓰지 않고 QUARANTINED 처리한다.
- 일시 오류는 제한된 exponential backoff와 jitter로 재시도한다.
- 영구 오류·재시도 초과는 dead-letter/quarantine ledger에 원인, 횟수, 마지막 오류, 복구 절차를 보존한다.
- 재시도는 새 사건이 아니라 동일 이벤트 전달의 반복이다. 이벤트 ID를 재발급하지 않는다.

### 18.4 버전 충돌과 동시 편집

- 업데이트 요청은 base_version 또는 expected_head를 포함한다.
- 대상의 현재 버전이 base_version과 다르면 자동 덮어쓰기 대신 CONFLICT로 격리한다.
- last-write-wins는 연구 정본·근거·결론에 사용하지 않는다.
- 자동 병합은 기계적으로 안전한 비의미적 메타데이터에만 제한하고, 주장·범위·근거 방향·판정·실패 원인은 사람이 검토한다.
- 해결 시 원본 양쪽을 보존하고 새 resolution event를 기록한다. 원본 이벤트를 삭제·수정하지 않는다.
- 다중 writer가 필요하면 per-aggregate sequence 또는 version vector를 검토하되, 구현 전 충돌률과 복구 비용을 측정한다.

### 18.5 트랜잭션 아웃박스와 수신 영수증

원본 DB 변경과 동기화 이벤트 생성은 동일한 로컬 트랜잭션에 기록한다(transactional outbox). 별도 worker는 outbox를 전달하고 대상은 수신 이벤트와 receipt를 원자적으로 기록한다. 원본은 receipt를 확인한 뒤에만 동기화 완료로 표시한다.

기존 AUREN-9 Schema v9 adjudication seal은 단일 SQLite DB 안의 판정 입력/출력 완결성을 강화한다. 추가로 2026-11-17 작성된 미병합 Draft PR #8은 Schema v10 로컬 동기화 원시 기능을 후보 구현했다: transactional outbox, 수신 inbox, durable receipt, 만료 lease 재시도, 동일 event_id의 payload 변경 격리, receipt 확인 후 ACK, sync integrity audit. exact-head GitHub Actions run #131/#132에서 전체 40개 시험과 Python 컴파일이 통과했다. 그러나 PR #8은 Draft이며 PR #6의 선행 변경 위에 쌓인 상태다. 실제 네트워크 전송, 원격 receipt 전달 채널, 자동 worker/스케줄러, exponential backoff, aggregate-version 충돌 해결, canonical owner crosswalk, cross-repository·multi-device 동기화는 구현되지 않았다. 따라서 'outbox 기반 로컬 원시 기능 후보가 시험 통과'라고만 기록하고, 저장소 간 동기화 완료로 간주하지 않는다.

## 19. 변경 전파 및 종속 연구 재검토

원본·출처·주장·용어·실험 정의가 변경되면 직접 연결뿐 아니라 파생 연결까지 영향 후보를 계산한다.

1. 변경 이벤트에서 stable_id와 이전/새 버전을 추출한다.
2. dependency_refs와 provenance 관계를 따라 역방향 영향 후보를 수집한다.
3. cycle detection과 최대 탐색 깊이/노드 수 제한을 적용한다.
4. 영향 경로마다 원본 이벤트, 연결 관계, 버전, 마지막 검토 시각을 기록한다.
5. 영향받은 노드는 STALE_REVIEW_REQUIRED로 표시하되 정본 내용을 자동 수정하지 않는다.
6. 우선순위는 직접 의존, 핵심 결론, 고위험 실패, 외부 발표 여부, 오래된 검토 순으로 정한다.
7. 재검토 결과는 KEEP / MODIFY / HOLD / KILL / UNSUPPORTED와 근거를 새 이벤트로 기록한다.
8. 상위 결론이 변경되면 하위 파생 연구를 다시 탐색한다. 재검토 대기열이 0이 될 때까지 전체 작업을 완료로 선언하지 않는다.

누락된 dependency edge가 있을 수 있으므로 그래프 탐색 결과를 전체 영향 범위로 단정하지 않는다. 정기적으로 무작위 표본을 원본과 대조해 missed-link rate를 측정한다.

## 20. 작업 생존성·체크포인트·재개

장기 작업은 도구 호출 수나 대화 길이가 아니라 재개 가능한 상태를 남겨야 한다.

각 작업 체크포인트 필수 항목:
- task_id, goal, declared_scope, status
- last_verified_commit / source version
- completed_steps와 증거
- current_step와 미완료 하위 작업
- blocked_by와 실패 원인
- pending tool/action 및 승인 상태
- retry_count, last_error, recovery_action
- next_action과 성공 판정 기준
- checkpointed_at, owner

규칙:
- 외부 변경 전 의도·권한·expected version을 기록한다.
- 외부 변경 후 실제 결과를 다시 읽어 검증한다.
- 작업 재개 시 마지막 대화 요약만 믿지 않고 저장소 상태·정본·미완료 작업·최근 실패를 재조회한다.
- 완료 보고에는 실제 변경, 검증된 결과, 남은 공백을 분리한다.
- heartbeat나 일정 주기 실행은 승인된 스케줄과 비용 한도 안에서만 수행한다.
- 실패한 작업을 무한 재시도하지 않는다. 반복 실패는 중단·격리하고 대체 경로를 검토한다.

## 21. 동기화·회상·완전성 시험

### 동기화 시험
- duplicate delivery: 동일 이벤트를 2회 이상 전달해 중복 적용이 없는지 확인
- altered duplicate: 같은 event_id에 다른 payload가 들어오면 격리되는지 확인
- out-of-order delivery: 버전 역전 시 덮어쓰기 없이 보류되는지 확인
- concurrent update: expected version 충돌이 감지되는지 확인
- partial outage: 재시도 후 receipt와 원본 상태가 일치하는지 확인
- schema evolution: 이전 이벤트가 보존되고 새 projection으로 재생되는지 확인
- permission boundary: 비공개·민감정보가 권한 없는 대상에 전달되지 않는지 확인
- recovery: 백업에서 복원한 후 event replay와 projection 재구축이 일치하는지 확인

### 회상·연결 시험
골드셋에는 정답 문서뿐 아니라 정답 연결(edge), 반례, 과거 실패, 미완료 과제, 변경된 버전, 부재가 아닌 미확인 사례를 포함한다.

필수 측정:
- Recall@k / Precision@k / MRR
- entity resolution precision / recall
- missed-link rate / false-link rate
- stale dependency detection recall
- conflict detection precision / recall
- duplicate-apply rate
- event delivery lag / acknowledgement lag
- unacknowledged outbox age
- recovery point objective / recovery time objective
- completeness coverage and unresolved gap count
- task resume success rate

평가 데이터의 생성·라벨링·분할을 기록한다. 같은 대화·문서를 학습과 테스트에 중복 사용해 성능을 부풀리지 않는다. 평균 지표와 별도로 치명적 오류를 보고한다.

## 22. 근거 기반 구현 순서 및 중단 기준

### 적용 순서
1. 단일 저장소 내부의 immutable event/snapshot/seal 및 integrity check
2. canonical ID와 dependency graph의 read-only crosswalk
3. outbox + receiver receipt + idempotent consumer
4. version conflict quarantine와 수동 resolution
5. 영향 전파·STALE_REVIEW_REQUIRED·재검토 큐
6. completeness ledger와 checkpoint resume
7. multi-repository rollout은 파일럿 검증 이후

### 중단 기준
- canonical owner가 확인되지 않으면 자동 쓰기를 중단한다.
- event identity가 안정적으로 보장되지 않으면 sync를 중단한다.
- 개인정보·비공개 경계가 불명확하면 해당 payload를 격리한다.
- 중복 적용 또는 silent overwrite가 1건이라도 발생하면 해당 경로를 중단하고 원인·영향·복구를 검증한다.
- source snapshot이나 event manifest의 검증이 실패하면 결과를 정본으로 승격하지 않는다.
- 복구 시험이 없는 백업을 복구 가능한 백업으로 간주하지 않는다.

## 23. v0.2 변경 요약과 구현 상태

v0.2는 v0.1의 공통 기억·근거·실패·완전성 규약을 보존하면서 다음을 구체화한다.
- 공통 이벤트 envelope와 버전 식별
- 단일 canonical owner 원칙
- 멱등성·재시도·수신 영수증·outbox
- 충돌 격리와 비파괴 resolution
- 종속 연구 변경 전파와 stale 재검토
- 작업 체크포인트와 안전한 재개
- 동기화·회상·완전성 벤치마크
- 실제 구현과 규약 문서 존재를 분리하는 상태 보고

**구현 상태:** 이 문서의 v0.2 규약은 DRAFT다. AUREN-9 PR #9 Draft branch에는 Schema v10 로컬 outbox/inbox/receipt/quarantine 후보 구현이 있으며 exact-head CI run #136에서 전체 40개 테스트와 Python 컴파일이 통과했다. 이 코드는 아직 main에 병합되지 않았고 PR #6의 선행 통합 후보에 의존한다. 네트워크 전송, 원격 receipt 전달, 자동 worker, exponential backoff, aggregate-version 충돌 해결, canonical ID crosswalk, cross-repository/multi-device rollout, dependency propagation, 독립 백업 복구는 미구현 또는 미검증이다. 저장소 간 일괄 적용을 완료했다고 주장하지 않는다.

## 24. 선행 표준·설계 근거

- W3C PROV-O: Entity / Activity / Agent 및 used / wasGeneratedBy / wasDerivedFrom / wasInformedBy 관계를 통한 provenance 모델: https://www.w3.org/TR/prov-o/
- W3C PROV Primer: 버전별 entity, activity, usage/generation, 시간 및 책임 표현: https://www.w3.org/TR/prov-primer/
- W3C PROV Constraints: provenance 이벤트의 상대적 순서와 유효성 제약: https://www.w3.org/TR/prov-constraints/
- AWS Prescriptive Guidance, Event Sourcing: append-only event history, point-in-time reconstruction, optimistic concurrency, idempotency, eventual consistency 및 event versioning의 비용·위험: https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/event-sourcing/event-sourcing.html
- Microsoft Azure Architecture Center, Event Sourcing: event stream, compensating events, optimistic concurrency 및 projection 재생의 주의점: https://learn.microsoft.com/en-us/azure/architecture/patterns/event-sourcing

위 표준·설계 지침은 아키텍처 근거이지 AUREN에서 성능 향상이 실증되었다는 증거가 아니다.


## 25. 2026-11-17 구현 후보 상태 갱신

### AUREN-9 Schema v10 — 로컬 outbox/inbox 원시 기능

- PR: https://github.com/gmodrasa7-rgb/AUREN-9/pull/8 (OPEN / DRAFT / UNMERGED)
- 검증 branch: `validation/outbox-v10-final-20261117`
- exact head: `e78cd1ebf22534673b60dd8c31e2576735f6347e`
- GitHub Actions #131 / #132: SUCCESS; 전체 40개 테스트 및 Python compile 통과
- 추가된 동기화 시험: 17개
- 보존된 실패: 최초 PR #7 run #126에서 기존 마이그레이션 시험 3개가 v9를 기대해 실패. v10으로 기대값을 고친 뒤 후속 exact-head CI가 통과했다. 실패 이력은 삭제하지 않았다.

### 구현 범위
- Outbox 이벤트 본문·해시 불변성
- 호출자 도메인 트랜잭션에 outbox 기록을 함께 넣는 API
- Receiver inbox + apply callback + receipt의 단일 대상 DB 트랜잭션
- 중복 수신의 멱등 처리
- 동일 event_id / 다른 payload hash의 격리
- 만료 lease 회수와 제한 재시도 상태
- durable receipt 확인 이후 ACK, 동일 ACK 반복 호출의 멱등성
- `auren_kb.py check`의 sync 상태 감사

### 미구현·검증 공백
- 실제 네트워크 transport와 원격 receipt 반환 채널
- 자동 delivery worker, exponential backoff/jitter 스케줄러
- aggregate_version 순서 역전·동시 갱신의 receiver-side conflict resolver
- 저장소별 canonical owner 및 stable ID crosswalk
- 개인정보/접근 범위별 실제 전송 정책 검증
- cross-repository / multi-device 배포
- 장애 복구, 백업 복원, replay 및 RPO/RTO 시험

따라서 현재 판정은 **LOCAL_PRIMITIVES_IMPLEMENTED_IN_DRAFT / CI_VERIFIED / DISTRIBUTED_SYNC_NOT_IMPLEMENTED**다. 이 상태는 main 반영이나 운영 배포를 뜻하지 않는다.


## 26. 2026-11-17 sender/receiver receipt 경계 재검토

PR #8의 40개 테스트가 통과한 뒤 독립 정적 검토에서 sender DB와 receiver DB를 구분하지 않는 감사 결함을 발견했다. receiver-local inbox/receipt를 sender DB에도 복제해야만 ACK를 검증하는 기존 구조는 실제 분리 DB 경계와 맞지 않았다.

수정 후보(PR #9):
- Receiver DB: inbox, domain apply callback, durable receipt를 동일 트랜잭션으로 기록.
- Receiver receipt: get_receipt()로 원본 수신 DB에서 읽어 전달 가능한 envelope로 반환.
- Sender DB: 반환된 receipt envelope와 digest를 해당 outbox row에 별도 저장하고 event_id, payload hash, target, outcome을 대조한 뒤 ACK.
- Sync audit: receiver의 inbox↔receipt와 sender의 outbox↔returned receipt를 각각 검증.
- 동일 receipt로 ACK를 재호출해도 결과가 바뀌지 않도록 멱등 처리.

검증:
- PR #9: https://github.com/gmodrasa7-rgb/AUREN-9/pull/9 (OPEN / DRAFT / UNMERGED)
- Exact head: `e76c66ec2390be168e9681342cc6e1821805648a`
- GitHub Actions run #136 / ID `44076054592`: SUCCESS
- 전체 40 tests, 그중 동기화 전용 17 tests; Python compilation 통과.
- PR #8의 선행 40-test 통과 결과는 당시 테스트가 발견하지 못한 결함을 포함한 역사적 결과로 보존한다.

남은 한계:
- receipt envelope의 실제 네트워크 전송·인증은 구현되지 않았다. 현재는 API 경계와 로컬 DB 동작만 검증했다.
- SHA-256은 receipt content consistency 확인이지 발신자 인증 또는 전자서명이 아니다.
- aggregate-version 충돌 감지, 자동 worker/backoff, canonical owner crosswalk, multi-repository rollout은 미구현이다.

판정: **LOCAL_PRIMITIVES_IMPLEMENTED_IN_DRAFT / CI_VERIFIED / REMOTE_RECEIPT_TRANSPORT_NOT_IMPLEMENTED**.


## 27. 교차 저장소 ID·정본 소유권 읽기 감사 — 2026-11-17

- 신규 초안: [AUREN Repository Identity Crosswalk v0.1 (KO)](AUREN_REPOSITORY_IDENTITY_CROSSWALK_v0_1_KO.md) 및 [machine-readable inventory](AUREN_REPOSITORY_IDENTITY_CROSSWALK_v0_1.json).
- 조사한 저장소: rgbm-lab, PI-DLMS, rgbm-lab-improvements(OCP), project-intersection-public, P-CHRONICLE, AUREN-9, Coer.
- 확인된 역할과 namespace 표본을 기록했다. P-CHRONICLE 이관 파일 중 비전사 구조 파일 8개는 source historical commit과 destination main의 Git blob SHA를 독립 read-back해 모두 일치했으므로 ARCHIVES / VERIFIED_CONTENT_EQUALITY 관계로 기록했다. 그러나 cross-repository logical IDENTITY_CONFIRMED edge는 여전히 0개다. 바이트가 같은 archive copy와 논리 연구 개체의 동일성은 다른 판정이다.
- rgbm-lab의 DOMAIN_MANIFEST.json peer list와 2026-10-10 portal은 이후 확인된 PI-DLMS, P-CHRONICLE, AUREN-9, Coer를 포함하지 않는다. 이 누락은 미등록/권한 미확인으로 기록했으며 기존 manifest/portal은 수정하지 않았다.
- Coer는 README만 확인했고 개인 운영 세부 파일·task IDs·민감 데이터는 열람하거나 교차 복제하지 않았다.
- 다음 단계: 각 연구 namespace의 원본 path와 최신 commit/blob 확인 → 양쪽 원본 근거가 있는 edge만 수동 확정 → false-link 표본과 누락 표본으로 precision/recall 시험.
- 현재 상태: **READ_ONLY_INVENTORY_PARTIAL / VERIFIED_IDENTITY_EDGES=0 / AUTOMATIC_WRITE=HOLD**.
