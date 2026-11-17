# AUREN 교차 저장소 정체성·계보 연결 규약 v0.1 — 읽기 전용 감사 초안

- 상태: **DRAFT / READ-ONLY AUDIT / NO CANONICAL PROMOTION**
- 기준시각: 2026-11-17 (Asia/Seoul)
- 목적: 서로 다른 저장소의 연구·주장·실험·사료·증거 ID를 하나의 정본으로 합치지 않고, 출처와 역할을 보존한 채 안전하게 연결한다.
- 적용 경계: 이 문서는 연결 규약 초안이다. 각 저장소의 정본·권한·원문을 변경하거나 일괄 동기화하지 않는다.

## 1. 선행 원칙과 근거

1. **PROV-O**의 Entity / Activity / Agent와 wasDerivedFrom, wasGeneratedBy, used, wasAttributedTo를 provenance 연결의 기본 어휘로 사용한다. 출처, 생성 행위, 책임 주체를 하나의 문서 ID로 합치지 않는다.
2. **SKOS**의 mapping relation은 의미 대응 수준을 구별한다. exactMatch는 transitive이므로 실제 개념 동등성이 높은 경우에만 허용한다. closeMatch는 transitive가 아니며, relatedMatch·broadMatch·narrowMatch도 임의로 추이 확장하지 않는다. 단순히 비슷한 제목·내용이라는 이유로 동일 개체를 선언하지 않는다.
3. Git blob ID는 해당 Git object content의 버전 지문이고 commit SHA는 저장소 이력상의 상태를 가리킨다. 브랜치명·파일명·제목은 이동·변경될 수 있으므로 불변 버전 식별자로 취급하지 않는다.
4. 출처 원본·정본·파생본·색인·요약·공개본은 서로 다른 역할이다. 파일 복제보다 소유자 원본에 대한 버전 고정 참조를 우선한다.

## 2. 식별자 계층

### 2.1 논리 객체 식별자

전역 충돌 방지를 위한 기본 키는 다음 튜플이다.

(repository_full_name, entity_type, native_id)

표시용 정규 키:

github.com/{owner}/{repo}::{entity_type}::{native_id}

예:
- github.com/gmodrasa7-rgb/rgbm-lab::research_node::I-02
- github.com/gmodrasa7-rgb/rgbm-lab-improvements::claim::OCP-C001
- github.com/gmodrasa7-rgb/project-intersection-public::evidence_record::PI48-R01
- github.com/gmodrasa7-rgb/P-CHRONICLE::archive_event::S005
- github.com/gmodrasa7-rgb/AUREN-9::claim::clm_<local-id>

위 예는 ID namespace가 관측됐음을 보여주는 표기 예다. 각 ID 사이에 의미상 동일성이 확정됐다는 뜻은 아니다.

### 2.2 아티팩트와 버전

파일은 아래를 별도로 기록한다.
- repository_full_name
- path_at_observation
- ref_or_branch (탐색 위치일 뿐 불변 식별자 아님)
- commit_sha
- git_blob_sha
- observed_at
- visibility
- readback_status

파일 경로는 locator다. 같은 경로의 내용이 바뀌면 새 blob revision이며, 파일이 이동하면 명시적 alias/rename lineage가 확인되기 전까지 동일 아티팩트라고 추정하지 않는다. GitHub의 현재 blob SHA는 저장소 내부 버전 재조회 지문으로 사용하되, Git SHA-1 자체를 악의적 충돌에 대한 독립 암호학적 인증으로 취급하지 않는다. 강한 무결성 보증이 필요한 경우 별도 SHA-256 manifest, 서명된 attestation, 독립 보관본을 함께 사용한다.

### 2.3 외부 출처

DOI는 검증된 논문 출처의 식별자로 사용하고, PI-DLMS의 LIT-... 또는 AUREN-9의 src_...는 해당 저장소 안의 source-record ID로 유지한다. source-record ID와 논문 자체는 동일한 개체가 아니다. DOI가 없는 자료는 검증된 URL·발행자·버전·접근시각을 보존하고 URL만으로 저자·판본 동일성을 추정하지 않는다.

## 3. 관계 유형 — 의미를 섞지 않는다

| 관계 | 의미 | 자동 추이 적용 |
|---|---|---|
| IDENTITY_CONFIRMED | 동일 논리 개체임을 원본·ID·계보로 확인 | 명시적 동일성 관계에 한함 |
| ALIAS_OF | 이전 ID/경로/표기가 같은 객체를 가리킨다는 명시적 기록 | 자동 추이 금지 |
| VERSION_OF | 특정 revision이 동일 논리 객체의 판본임 | 버전 lineage만 |
| DERIVED_FROM | 파생·수정·요약·변환 계보 | 원본 동일성으로 추론 금지 |
| INDEXES / TRACKS | 색인·관리체계가 다른 저장소 객체를 추적 | 동일성 아님 |
| ARCHIVES | 사료 저장소가 원본/사건을 보존 | 연구 정본 소유권 아님 |
| PUBLIC_MIRROR_OF | 승인된 공개본이 비공개 원본의 특정 범위를 반영 | 공개범위·blob 대응 확인 필수 |
| CITES | 문서/주장이 외부 출처를 인용 | 지지·동의 의미 아님 |
| SUPPORTS / CONTRADICTS / QUALIFIES | 특정 주장에 대한 근거 방향 | 독립성·진실 확정 아님 |
| RELATED_TO | 연관은 있으나 동일성/파생 방향 미확정 | 자동 추이 금지 |

각 연결 레코드는 최소한 양 끝의 namespaced key, relation, 양쪽 버전(commit/blob), 근거 위치, 판정자/행위자, 관측시각, 상태, 제한사항을 포함한다.

## 4. 저장소 역할의 현재 읽기 관측

| 저장소 | 관측된 역할 | 정본/소유 경계 | 현재 연결 상태 |
|---|---|---|---|
| rgbm-lab | Project Intersection / RGBM 본연구 | 본연구 이론·연구·실험·반례·거버넌스 정본 | DOMAIN_MANIFEST.json에서 canonical=true 확인 |
| PI-DLMS | 파생연구 계보·수명주기·우선순위 | 연구군/파생연구 관리 원장. 개별 원본 연구문서의 대체 정본 아님 | README 및 2026-10-29 registry read-back; 전체 최신성은 미확인 |
| rgbm-lab-improvements | OCP | OCP 정본·주장상태·실험 queue | README 및 CANONICAL_INDEX_KO.md 확인 |
| project-intersection-public | 승인된 공개 증거·실험·독립 검토 안내 | 공개 승인 자료만 소유 | README와 PUBLIC_EVIDENCE_INDEX 확인 |
| P-CHRONICLE | 비공개 대화·사료 archive | 원문/사료 보존 전용; 연구 주장 정본 아님 | README, migration manifest, event registry 확인. PRIVATE_ONLY |
| AUREN-9 | 출처·주장·근거·판정·작업기록용 기술 지식 엔진 | 공통 추적·검증 도구 후보; 도메인 연구 원본을 소유하지 않음 | README 및 PR #6/#9의 Draft 구현 확인. 미병합 |
| Coer | 개인 총괄보좌관·운영 맥락 | 개인 운영 데이터의 제한된 정본; 연구 정본 아님 | README만 확인. 민감 파일/세부 데이터는 이 감사에서 열람·복제하지 않음 |

### 4.1 발견된 색인 공백

- rgbm-lab/docs/index/CROSS_REPOSITORY_PORTAL_2026-10-10_KO.md는 기준일이 2026-10-10이며 당시 6개 저장소를 설명한다.
- rgbm-lab/DOMAIN_MANIFEST.json의 현재 peer list에는 OCP, funding, stocks, public만 포함된다.
- 2026-10-10 이후 확인되는 PI-DLMS, P-CHRONICLE, AUREN-9, Coer는 위 두 색인에서 누락되어 있다.
- 이는 저장소가 존재하지 않는다는 뜻이 아니라 **상위 역할·권한 manifest에 최신 등록이 완료됐는지 미확인**이라는 뜻이다.
- 이번 작업에서는 기존 manifest와 portal을 자동 수정하지 않았다. canonical owner/peer role 확인 후 별도 변경 제안으로 처리한다.

## 5. 확인된 ID namespace 표본

| 저장소 | 관측 ID 예 | 종류 | 주의 |
|---|---|---|---|
| rgbm-lab / PI-DLMS가 참조하는 본연구 | I-02, D-037 | 주연구/파생연구 namespace | PI-DLMS 표의 ID와 연구 원본 파일의 동일성은 경로 단위로 별도 확인 |
| PI-DLMS | LIT-20261029-01 | literature record | DOI로 식별되는 논문과 레코드 ID를 동일시하지 않음 |
| OCP | OCP-C001 | claim | OCP claim state 안에서만 유일 |
| OCP | E-OCP-003 | experiment | claim과 experiment를 같은 ID 유형으로 취급하지 않음 |
| Project Intersection public | PI48-R01 | public evidence/observation record | 원저 논문·독립 표본·실험 ID가 아님 |
| Project Intersection public | E007, E008, E009 | experiment | 각 실험 결과의 evidence status/limits를 별도 보존 |
| P-CHRONICLE | S005, A002 | archive event / amendment | PRIVATE_ONLY; 원발화 인증과 전체 대화 완전성을 뜻하지 않음 |
| AUREN-9 | src_*, clm_*, evd_*, adj_*, evt_* | local DB record | 저장소 내부 ID; 외부 ID와 자동 동일시 금지 |
| Coer | 이 감사에서 표본 ID 미수집 | 개인 운영 record | 민감성 때문에 교차연구 ID 수집·복제 제외 |

## 6. 충돌·누락·회수 규칙

1. 같은 native ID가 다른 repository/entity_type에서 발견되면 namespaced key가 다르므로 별개로 유지한다.
2. 제목 유사도, 본문 유사도, 동일한 요약, 파일명 접미사만으로 identity를 자동 확정하지 않는다.
3. UNMAPPED, CANDIDATE, AMBIGUOUS, CONFLICT, OWNER_UNVERIFIED를 유효한 상태로 보존한다. 미검색은 없음이 아니다.
4. 양쪽의 content version이 확인되지 않으면 연결은 CANDIDATE 이하로 유지한다.
5. 변경된 원본은 새 version event로 기록하고, 기존 crosswalk edge를 덮어쓰지 않는다.
6. private archive에서 public repository로는 승인된 공개본의 특정 범위만 연결한다. 원문·요약·개인정보를 자동 복제하지 않는다.
7. canonical owner가 확인되지 않으면 대상 저장소에 쓰지 않는다.
8. 충돌 해결은 양쪽 원본을 보존하고 새 resolution record로 남긴다. last-write-wins 금지.

## 7. 도입 전 검증 게이트

- 저장소 전체 목록과 visibility를 다시 조회한다.
- 각 저장소의 최신 canonical manifest/index를 확인한다.
- ID별 native type, namespace, owner, path, blob, commit을 추출한다.
- 같은 ID·같은 제목·유사 본문에 대한 false-link 표본을 만든다.
- 수동 정답셋으로 entity-resolution precision/recall을 측정한다.
- IDENTITY_CONFIRMED는 exact provenance match가 가능한 표본에서만 사용한다. 그 외는 관계를 낮춰 기록한다.
- public/private boundary와 민감정보 누출 회귀시험을 통과하기 전에는 cross-repository payload transfer를 금지한다.

## 8. 현재 판정

**READ-ONLY ROLE INVENTORY: PARTIAL / NAMESPACE SAMPLES: OBSERVED / VERIFIED ARCHIVE CONTENT EDGES: 8 / CROSS-REPOSITORY LOGICAL IDENTITY EDGES: 0 / AUTOMATIC WRITE: HOLD**

이 문서는 정본 통합 완료나 연구 성능 향상을 주장하지 않는다. 다음 단계는 저장소별 manifest 갱신권한과 stable ID의 원본 위치를 확인하고, read-only crosswalk을 작은 표본부터 검증하는 것이다.

## 9. 선행 표준

- W3C PROV-O: https://www.w3.org/TR/prov-o/
- W3C SKOS Reference: https://www.w3.org/TR/skos-reference/
- Git object data model: https://github.com/git/git/blob/master/Documentation/gitdatamodel.adoc
- GitHub REST Git Blobs: https://docs.github.com/en/rest/git/blobs

위 표준은 표현·출처·버전 연결의 설계 근거다. AUREN 또는 Project Intersection에서 자동 연결의 정밀도·재현율이 실증됐다는 뜻이 아니다.


## 10. 읽기 증거 스냅샷

아래는 2026-11-17에 실제 read-back한 Git blob SHA다. 이는 각 파일 내용의 Git object 버전 지문이며 repository HEAD commit SHA나 원저자 진위의 독립 인증을 뜻하지 않는다. Git SHA-1 blob ID는 read-back 식별자이지 서명·발신자 인증·충돌저항성 보증이 아니다. private 자료는 비공개 저장소 내부 참조로만 유지한다.

| 저장소 | 경로 | ref | Git blob SHA |
|---|---|---|---|
| rgbm-lab | README.md | main | c246b7da6c1824be7393f5ba0bc615358586f884 |
| rgbm-lab | DOMAIN_MANIFEST.json | main | c61763d23219fbf0240253a5918f40bda98752c8 |
| rgbm-lab | docs/index/CROSS_REPOSITORY_PORTAL_2026-10-10_KO.md | main | 74766d53a3618dc55c414b433f605daa0b6aa02b |
| PI-DLMS | README.md | main | daeb3817d87938e8211897d469c9bb4245bf0d2d |
| PI-DLMS | registry/research_consolidation_2026-10-29.v1.0.0.json | main | 745d2faba63c60d162a190d568822bf6076ecf8b |
| rgbm-lab-improvements | README.md | main | 4d8e6ea696e2c992f499f8dc81b98ea83743873e |
| rgbm-lab-improvements | CANONICAL_INDEX_KO.md | main | 59ff7cfc2ed46ffe152b594f1c677912677d1106 |
| rgbm-lab-improvements | state/CLAIM_STATE.json | main | 91a5a77dd092ec721880cf4cbb72a50b33329713 |
| project-intersection-public | README.md | main | 1b17caefeffad5457e3779e7ebebc193e4841157 |
| project-intersection-public | research/PUBLIC_EVIDENCE_INDEX_EN.md | main | bb8f749523c5ce3d5d41c0cbc75afa5c7e0fadac |
| P-CHRONICLE | README.md | main | 835868b44198a194fcba6847d0a41b77049cc2a5 |
| P-CHRONICLE | MIGRATION_MANIFEST_v0_2_2.json | main | e87141fb41ad8729fe7d05e59f6fcf9403f238d6 |
| P-CHRONICLE | docs/recovery/chronicle/EVENTS_v0_2_1.json | main | 7fc472880571c1ee74a93b2e8dc97a2021eb9415 |
| AUREN-9 | README.md | main | 003f6ced77f086c658cfe7af6849091913634b82 |
| AUREN-9 | tools/auren_sync.py | validation/outbox-v10-ack-receipt-audit-20261117 | 319e6e2569384b33f1e4b492b570d3696664aace |
| AUREN-9 | database/schema.sql | validation/outbox-v10-ack-receipt-audit-20261117 | cb1dc84754fc71843270609ed82f674d362149b2 |
| AUREN-9 | tests/test_auren_sync.py | validation/outbox-v10-ack-receipt-audit-20261117 | 9b1832bd4edddfaae2cad5fcca356e1fb339b8c0 |
| Coer | README.md | main | c0eb348958e4e6d94fb8633340b0812b269d188f |

Coer는 README 역할·경계 확인만 했다. 개인 운영 세부 파일·task IDs·민감 데이터는 이 목록에 포함하지 않았다.


### 10.1 P-CHRONICLE archive content equality — independently checked subset

Migration manifest v0.2.2 records 14/14 original blob matches. This audit independently re-read a non-transcript structural subset at the source historical commit and destination main. **8/8 checked files had identical Git blob SHA**. This verifies byte-level content equality for this subset, not the completeness of all 14 files or authenticity of the original conversation.

Source: rgbm-lab commit 4536fcfc9415e1e164801dc1c17d4f78ccba33b0  
Destination: P-CHRONICLE main

| Path | Matching Git blob SHA |
|---|---|
| docs/recovery/chronicle/INDEX_KO.md | 635c343172cd2bd3e07ffdcfa85964ebb7df4d6e |
| docs/recovery/chronicle/pi_chronicle_validate_v0_2.py | 5d50230fa74ba441b36dcb1c69822c8e7531daef |
| docs/recovery/chronicle/pi_chronicle_verify_v0_2_1.py | 6470c35dbda6cc8e76a29b333bcaa05a29db08d5 |
| docs/recovery/chronicle/PROVENANCE_AUDIT_v0_2_1_KO.md | 6280ce5ede9b6d8b0931ab8d520e20685139a2a9 |
| docs/recovery/chronicle/PROVENANCE_POLICY_v0_1_KO.md | 7e2df7d9f7c2489ac27edefaf0b29d619bdb9fa9 |
| docs/recovery/chronicle/RECURSIVE_PROTOCOL_v0_2_KO.md | cfa6ac0c0d4de72a6e57643d5d667d4021876a26 |
| docs/recovery/chronicle/test_pi_chronicle_validate_v0_2.py | fead5527e426a3ce351c4f706189e99feb7de83e |
| docs/recovery/chronicle/test_pi_chronicle_verify_v0_2_1.py | 55cf7fde0771c29428e3338456dd3081f93ae74c |

Excluded from this targeted re-read: transcript, event payload, and reconstructed timeline contents. The remaining 6/14 files are therefore not independently checked in this pass. The relationship is ARCHIVES + VERIFIED_CONTENT_EQUALITY, not an assertion that source and archive have identical governance ownership or scientific meaning.
