# PI-DLMS v0.1.0 — Derived Research Lineage Management System
**Project Intersection · Initial naming and boundary charter · 2026-10-22 · Proposed, not merged / 제안·미병합**

## Original 1 — English

**Official name:** **PI-DLMS — Project Intersection Derived Research Lineage Management System**.

**Korean official name:** 교집합 파생연구 계보·수명주기 관리체계.

**Purpose:** Keep the whole discovery-to-review lifecycle of primary and derived research intelligible, traceable and falsifiable. A research document, research family, descendant branch, experiment, negative result, prior paper and operational protocol are *different objects*. Their numbers may not be summed as independent discoveries or replications.

**Status:** Naming, responsibilities and proposed minimal record contract only. **No implemented production service, complete historical-conversation corpus, complete semantic census, independent replication or scientific validation is asserted.** This charter's own specification version starts at `v0.1.0`; it does not re-version existing primary or derived research artifacts.

### Boundary and relationships

| Named system | Separation of responsibility |
| --- | --- |
| **PI-DLMS** | Parent/child graph, branch/merge/absorption, versions, P/N/D planning, source provenance, evidence/claim states, priority review |
| PI-RAMP | Improves research procedures; cannot unilaterally certify DLMS evidence |
| PI-FLR | Holds errors/failures/regressions and transfers lessons to linked DLMS nodes |
| IVS-0R | Independent falsification, power reversal and contradictory-evidence gates; not replaced by DLMS |
| PI Research Memory / former PI-ANCHOR | Discovery, navigation, retrieval and continuity infrastructure; not a scientific validation oracle |
| P-CHRONICLE | Historical events and source recovery, not an exhaustive authenticated conversation log |
| Prior-art / citation ledgers | Original authors' theories, papers, datasets, versions, negative and rival findings; saturation separately judged |
| Research-version registry | Existing versions and release/proposal state remain authoritative for each referenced study |

### Proposed minimum per-study record (not yet populated)

`study_id`, `title_en`, `title_ko`, `scope`, `classification` (PRIMARY, DERIVED, CANDIDATE, EXPERIMENT, METHOD), `parent_ids[]`, `edge_types[]` (derived_from, tests, counters, merges_into, absorbed_by, revises, aliases), `version`, `version_release_state`, `source_repository`, `source_path_or_ref`, `git_blob_sha_or_external_identifier`, `original_creator_attribution`, `primary_prior_art[]`, `competing_explanations[]`, `negative_evidence[]`, `uncertainties[]`, `evidence_state`, `independent_lineages[]`, `priority_band`, `necessity_N`, `difficulty_D`, `last_reviewed`, `next_falsification`, `visibility`, `change_receipt`.

`parent_ids[]` can contain more than one conceptual parent. Graph edges must distinguish a novel research question from a test, a copy, a translation, a citation, a revised version, a derivation or an absorbable overlapping candidate.

**Version display example:** `v0.1.0 | P1 | N4/5 | D5/5`. P/N/D are dated editorial judgments about study planning, not scientific success, a readiness grade or part of the individual study's semantic version. The earlier 24-study public matrix remains a *proposed* PR #346 artifact, while the private master research map and independent historical/version sources retain separate authority.

**Identity collision case:** ICM = `Intersection of Minimum Self-Interest` (overlap of actors' interests) and historical `Independent Continuance Margin` (individual viability, refusal, exit and recovery) are not equivalent. The latter should receive an explicit distinct key such as `IndCM` in a prospective alias table **without retroactively editing historical originals**. Reject automatic synonym-based merging.

### AI-assisted improvement cycle

1. Discover primary and derived work using existing source maps and repository state; record scope and unread portions.
2. Normalize candidate IDs/aliases and find possible duplicates or absorbed/superseded branches; keep all original sources.
3. Attach original-author prior art, counterexamples and evidence provenance; mark unknown/missing explicitly.
4. Suggest a parent-child graph change **as a candidate**, with before/after diffs, falsifying alternatives and affected branches.
5. Run deterministic checks for cycles, missing parents, duplicate source lineages, evidence promotion, confidential-data leakage and inconsistent versions.
6. Keep independent evaluation, human-originator rights and negative results separate. No AI author may auto-certify its own proposals.
7. Approve or reject only with an auditable receipt and rollback; update this process specification's version **only if its contract changes**, not to inflate outputs.
8. Re-evaluate whether automation reduced detection failure, missing sources and human labor; stop uninformative document proliferation.

**Immediate non-goals:** no retroactive reclassification of 21 primary research families or 24 previous work items as final truth, no automatic merging of Git branches, no copying private content to public repos, no declaration of literature saturation, and no assumption that CI PASS = successful social/AI research.

**Prior-art borrowed, not invented here:**
- [W3C PROV-O](https://www.w3.org/TR/prov-o/) — entity/activity/agent attribution, derivation versus revision/primary-source links.
- [RO-Crate specification](https://www.researchobject.org/ro-crate/specification/1.2/introduction.html) — machine-readable research-object provenance, context, distribution and reuse boundaries.
- [DVC Pipeline Docs](https://doc.dvc.org/user-guide/pipelines/defining-pipelines) — versioned input/dependency/output tracking and reproducibility against Git.
These are implementation inspirations, not evidence of a deployed PI-DLMS or a claim that the project devised those methods.

### Admission gate to production
Propose (a) a non-sensitive schema, (b) a tiny dual-source sample with real path and hash checks, (c) cycle/duplicate/evidence non-promotion negative tests, (d) role-separated review, (e) read-back/rollback, and (f) explicitly bounded source coverage. Audit before implementation claims or public copy.

## 원본2 — 한국어

**정식 명칭:** **PI-DLMS — 교집합 파생연구 계보·수명주기 관리체계**.

**목적:** 전체 주연구·파생연구의 생성·분기·흡수·재검토 및 이력 추적. 주연구군, 파생 연구질문, 실험, 직렬 반례, 원저 논문, 규범·방법을 혼합하여 독립적인 과학 발견 건수로 합산하지 않는다.

**현 상태:** 명칭과 범위·최소 데이터 규약을 제안한 **v0.1.0 설계문서**. 실행 소프트웨어 구축·통합 계보원장 완성·모든 대화 원문 수집·독립 실증·문헌 포화 **미완료**. 이 시스템의 버전이 개별 연구 버전을 자동으로 변경하지 않는다.

**역할 경계:** PI-DLMS는 연구 부모–자식 관계와 버전·P/N/D·검증상태·정정 이력 관리. PI-RAMP는 연구방법 재귀개선, PI-FLR은 오류학습, IVS-0R은 독립 반증, 연구기억은 검색·연속성, P-CHRONICLE은 역사·출처 기록. 어느 하나도 다른 체계의 검증 권한을 자동 대체하지 않는다.

**연구별 최소 필드:** 연구 ID, 한국어·영어명, 주연구/파생/미확정/실험/방법 유형, 부모 ID 및 다중 부모관계, 파생·반례·수정·흡수·병합의 **서로 다른 링크**, 연구 고유 버전과 병합 여부, 원본 경로·Git 해시·원저자와 기여, 선행원저·경쟁가설·부정증거·미관측, 독립계보 수, 우선순위 P·필요도 N·난이도 D, 재심일, 다음 결정적 반례, 공개 가능 범위, 변경·복구 영수증.

**버전 표시:** `v0.1.0 | P1 | N4/5 | D5/5`. N·D는 5점 계획상 주관평가. 순위점수를 연구 성과로 해석하거나 개별 연구 버전 상승의 근거로 사용 금지. 공개 24개 평가표는 미병합 PR #346의 제안이다.

**동명이의어:** 최소 사심 교집합 ICM과 역사적 자립존속여력 ICM은 **서로 다른 질문·변수**. 후자는 향후 색인에서 IndCM 별도 ID를 사용할 수 있으나 옛 원전의 약어를 소급수정하지 않는다.

**AI 활용 재귀개선:** (1) 자료원과 미독해 범위 기록 → (2) 후보·별칭·중복·흡수분기 탐지 → (3) 원저자 선행문헌·반례·반대설명 연결 → (4) 변경 후보·영향범위·회귀위험 도출 → (5) 순환·고아노드·출처중복·버전 과장·비공개 누출 자동검사 → (6) 독립평가·입장반전 → (7) 승인·이력·되돌리기 → (8) 실제 오류감소와 연구자 노동절감 검증. AI 자기검사 PASS는 독립승인이 아니다.

**금지:** 현재 21개 주연구군 또는 기존 24개 연구 항목을 완전한 최종 분류라고 선언, 외부 실증 없는 성과 승격, 원저의 삭제·소급수정, 비공개 자료 자동 공개, 동일 계보 반복을 독립재현으로 산입, 비용 대비 검증력 없이 메타문서 무한증식.

**모범 선행체계 적용:** W3C PROV-O의 파생/개정/원출처 구별, RO-Crate의 연구 객체 메타데이터 및 출처 맥락, DVC의 Git 중심 종속관계·재현 구조의 **교집합만 채택**. 이 표준들은 외부 원저자의 연구이므로 프로젝트 독창적 발견으로 계산 금지.

**다음 구현 승인 기준:** 실제 경로·해시가 있는 소규모 입력샘플, 부모/자식 일관성, 고아·순환·증거세탁에 대한 음성검사, 기여자·감사자 권한분리, 읽기 재검증·롤백, 접근권한별 비공개 차단을 통과한 뒤 단계별 가동.

**Source-of-truth / 정본 경계:** Core research authority remains `gmodrasa7-rgb/rgbm-lab`; the public repository is an evidence-sharing projection. Keep the naming spec private until an explicit publication review approves exact safe fields. / 비공개 핵심 연구는 현재 정본 경계를 유지하며 공개 자료실로의 자동 이동·유출 금지.
