# 연구자료 구조 통합 설계 v1

상태: 설계안. 기존 정본은 유지하며 파일 이동·삭제 없음.

## 원칙
- 기존 DOMAIN_MANIFEST 및 저장소별 정본 경계를 유지한다.
- 원자료·주장·증거·반례·실패·기여·평가를 분리한다.
- 각 항목에 고유 ID와 정본 경로를 부여하고 출처·변경 이력을 보존한다.
- 관계 유형은 지지, 반박, 조건부, 인용, 대체, 중복을 구별한다.
- 인간용 목차와 AI용 색인은 같은 정본에서 자동 생성한다.
- 기존 색인과 지식그래프를 재사용하고 중복 구축하지 않는다.
- 공개 저장소로 비공개 대화·원자료를 자동 복사하지 않는다.
- 외부 저작물은 라이선스·인용 범위를 확인하고 원문을 무단 복제하지 않는다.

## 구현 순서
1. 기존 경로·링크·ID와 자동화 의존성을 읽기 전용 조사한다.
2. 파일을 이동하지 않는 관계 레지스트리를 추가한다.
3. 주장-근거-반례-기여 관계의 변경 영향을 계산한다.
4. 자동 색인과 검증을 구성한다.
5. 중복 ID, 링크 손상, 출처 소실, 비공개 누출, 부정적 결과 유실을 회귀 검사한다.
6. Git 커밋 뒤 다시 읽어 저장 여부를 확인한다.

## 근거
FAIR, W3C PROV, RO-Crate, Nanopublications, Diataxis, Docs-as-Code.

## 한계
본 문서는 설계 기록이며 구현이나 독립 검증 완료를 뜻하지 않는다.

---

## 2026-10-13 선행기술 보충: 전수 본문 재독 없이 최신 연구 탐지·검색·응용·갱신

**상태: PRIOR_ART_SYNTHESIS / 설계 제안; end-to-end 구현 및 실시간 처리능력 미검증.** 기존 v1 문서와 Git 본문 정본은 유지하며 아래를 증분 추가한다. 인간 연구자가 요청한 목적은 빠른 열람만이 아니라 **정보의 누락 감지, 정확한 현재성, 안전한 수정/갱신, 사용자 재검증노동 감소**다.

### 1. 서로 다른 5가지 완전성 구별

- **파일 존재성:** 기준 커밋의 실제 Git 경로집합과 레지스트리 및 생성색인 경로집합이 일치하는가. **고정 HEAD에서 검증 가능.**
- **색인 현재성:** 새 커밋의 내용 변경·삭제·이동이 파생 색인에 전부 반영됐는가. 이벤트 큐와 최신 반영 SHA, 실패 영수증 필요.
- **검색 포괄성:** 특정 질의의 관련 주장·반례·부정결과가 다 회수됐는가. 정답집 범위에서 Recall@k로 계량 가능하지만 **모든 자연어 질의에서 누락 0 보장 불가**.
- **의미 충실성:** 요약·인용·영어/한국어 대응·상태·기여자·부정결과가 변질되지 않았는가. 원문 검증 및 반례 검사 필요.
- **실시간 처리:** 이벤트가 생겼을 때 얼마나 늦게 감지/색인되는가. 실제 지연을 측정해야 하며 항상 즉시 완료된다고 주장할 수 없다.

### 2. 선행기술 12종, 원문과 적용의 경계

| ID | 기술·출처 | PI에 재사용할 기능 | 실패·한계 |
|---|---|---|---|
| T01 | [Git tree/해시](https://docs.github.com/en/rest/git/trees) | 고정 HEAD 전체 경로·SHA 확인; 본문 재처리 최소화 | recursive 결과 truncated=true면 불완전 |
| T02 | [Commit diff/웹훅](https://docs.github.com/en/webhooks/using-webhooks/handling-failed-webhook-deliveries) | 변경된 파일만 큐에 보내고 실패분 재대사 | 실패 웹훅은 자동 재전달되지 않음 |
| T03 | [LlamaIndex Docstore](https://docs.llamaindex.ai/en/v0.10.17/module_guides/loading/ingestion_pipeline/root.html) | 문서 ID→해시 비교로 수정분 재색인 | 같은 이름·바뀐 내용과 삭제 처리 주의 |
| T04 | [SQLite FTS5](https://www.sqlite.org/fts5.html) | 가벼운 한국어/영어 원문·정확어·구문·trigram 검색 | 1~2글자, 한국어 형태소·동의어 한계 |
| T05 | [OpenSearch hybrid/RRF](https://docs.opensearch.org/latest/vector-search/ai-search/hybrid-search/rrf/) | 어휘 검색과 의미 검색 결과 병합 | 상위 k개 밖 반례 누락·점수 과신 |
| T06 | [Microsoft GraphRAG](https://microsoft.github.io/graphrag/query/overview/) | 인접 주장·근거·반례 및 전체 주제 개관 | LLM 관계 추출 오류·요약 손실·연산비용 |
| T07 | [W3C PROV-O](https://www.w3.org/TR/prov-o/) | 원자료→기여자→가설→실험→교정 계보 | 그럴듯한 링크를 인과/사실로 오인 |
| T08 | [OpenLineage](https://openlineage.io/docs/spec/facets/) | 자료 생산·수정·실행 영수증과 영향관계 | 파일 단위 lineage가 의미적 근거를 자동 입증하지 않음 |
| T09 | [DataHub ingestion](https://github.com/datahub-project/datahub/blob/master/docs/architecture/metadata-ingestion.md) | push/pull 변경제안·자료 상태 이벤트 설계 재사용 | 대규모 플랫폼 전체 도입의 유지비 |
| T10 | [Lost in the Middle](https://aclanthology.org/2024.tacl-1.9/) | 장문 전체입력 대신 관련 원문 스팬 추출 | 회수 실패가 답변에서 보이지 않을 수 있음 |
| T11 | [Ragas](https://docs.ragas.io/en/latest/concepts/metrics/available_metrics/) | recall/precision/faithfulness/noise sensitivity 평가 | LLM 평가 점수만으로 무누락 확정 불가 |
| T12 | [GitHub search 한계](https://github.com/github/docs/blob/main/content/search-github/searching-on-github/searching-code.md) | 기존 코드검색 보조·정본 경로 직접 fetch | default branch 색인·미검색 가능성 |

이 12종은 **별개 기능·연구·표준**이지 PI에서의 결합 효과가 증명된 단일 제품이 아니다. 일부는 배포환경이 필요하다. 이미 존재하는 작은 도구부터 재사용하며 유료 API·추가 플랫폼을 전제로 하지 않는다.

### 3. PI 기존 구현 재사용 우선

**확인됨:** `START_HERE_KO.md`, `docs/index/MASTER_REPOSITORY_TOC_v1_KO.md` 및 지역 `INDEX_KO.md`는 질문→정본 경로를 제공한다. `state/REPOSITORY_CLASSIFICATION_v0_3.json`, `tools/research_architecture/build_index.py`, `tools/validate_repository_structure.py`는 Git 추적 파일/레지스트리/두 경로색인의 구조 불일치를 검사한다. 공개 저장소 `knowledge/graph.json`은 원문 대신 링크로 연결되는 지식그래프이며 `updated_at: 2026-10-06`이라고 자체 명시한다. `runtime/intersection_runtime.py`는 일부 기억 복원·컨텍스트 절단 탐지 기능이 있다.

**중요한 과거 사례:** 비공개 [Issue #91](https://github.com/gmodrasa7-rgb/rgbm-lab/issues/91)은 2026-10-12 67개 경로의 **당시 누락**을 보고했다. 후속 [PR #92](https://github.com/gmodrasa7-rgb/rgbm-lab/pull/92) 병합과 해당 Issue 코멘트에는 당시 `1542=1542=1542=1542` 경로 일치와 CI 회귀 차단이 기록됐다. 이 사건을 *오늘 현재 미수정 67개 누락*으로 재해석하지 않는다. 레지스트리의 오래된 `source_commit_blobs`·`verified_path_set_equal` 메타데이터 필드도 실제 최신 HEAD의 판정 대용으로 쓰지 않는다.

**미확인 연결:** 소스 HEAD→내용/문단 해시→검색 색인 HEAD, 수정된 claim의 근거·반례·한영 변형 영향 전파, 웹훅/이벤트 유실 후 재대사, 질의별 근거 recall 평가, 비공개–공개 권한 격리의 실제 end-to-end 실행.

### 4. 최소 증분 구조 — 정본 1개, 탐색 인덱스는 파생물

```text
Git main 정본 / commit SHA
    → [고정 HEAD 경로·SHA 대사] + [commit 변경분·재시도 큐]
    → 변경 문단/주장만 추출: 원문 위치·상태·언어·출처·기여
    → 정확검색 FTS5 + (필요시) 의미검색 + typed claim/반례 관계
    → query 시 최신 HEAD 확인 → 관련 원문 스팬 읽기 → 근거 검증
    → 영향받은 정본 한정 수정 PR → read-back → 상태영수증
```

최소 파생 레코드: `repo, access_scope, artifact_id, path, source_commit, blob_sha, span_id, span_hash, ko_en_pair, claim_id, evidence_class, status, source_refs, counterexample_refs, contributor_refs, indexed_commit, indexed_at, stale_status`.

**권장 분기:** ① 경로/정확 식별자/원문 인용은 FTS5·메타데이터 ② 자연어는 FTS+semantic 후보 병합 ③ 연구 전체 주제는 최신 의미목차·그래프 기반 개관 ④ 반례와 수정영향은 `claim→evidence→failure→correction` 관계 ⑤ 충돌은 STALE/UNKNOWN/HOLD. 공개·비공개는 인덱스·검색 권한·출력 영역을 분리한다.

검색결과가 없다는 사실은 원자료 부재의 증명이 아니다. GitHub 코드검색 결과만으로 무누락을 주장하지 않고, 정확 경로 직접 fetch와 기준 HEAD 스냅샷으로 대조한다. **GraphRAG를 첫 단계부터 대량 도입하지 않는다**: 실측 정확검색 기준선에서 실패하는 질문이 확인될 때만 필요범위를 시험한다.

### 5. 회귀시험 계획 — 모두 미실행

1. **Q01:** 신규 파일 67개 추가 시 index 미반영/구식 HEAD를 찾아내고 CI가 차단.
2. **Q02:** 파일 경로 그대로 내용만 수정해도 blob/span hash 변화 탐지·옛 요약 무효화.
3. **Q03:** 이동·삭제 시 old alias/tombstone, inbound claim 관계와 문서 링크 보존.
4. **Q04:** 웹훅 이벤트 하나 누락 후 정기 고정-HEAD path/SHA 재대사로 복구.
5. **Q05:** 최상단 요약과 본문 뒤편의 강한 반례가 충돌할 때 반례 유지.
6. **Q06:** 한영 번역에서 부정문·숫자·조건 변경 시 상태 승격 보류.
7. **Q07:** 공개 그래프가 오래되면 없다고 말하지 말고 `STALE_INDEX`.
8. **Q08:** 비공개 입력/민감정보/평가세트는 공개 검색·코드·요약에 유출되지 않음.
9. **Q09:** 인용은 `source_commit + path + span`으로 원문 추적 가능.
10. **Q10:** 틀린 문서의 지지관계가 삭제되면 하위 결론·실험 영향 목록 생성.
11. **Q11:** 질의 결과가 0건이거나 출처 근거가 부족하면 `UNKNOWN`/탐색 확대, 창작 금지.
12. **Q12:** 변경·검증 작업이 사용자 시간·건강·비용을 늘리면 자동 승격 중지, 별도 비용 기록.

### 6. 평가 기준과 구현 우선순위

**P0:** 기존 구조 검사기를 기준 HEAD에 고정하고 `tracked paths = registry = two path indexes` / 중복 0 / tree `truncated=false`를 보증하는 **구조 검사**, 검색 색인 `indexed_head`와 현재 `source_head`의 차이를 정확히 표시. 이 검사는 관련 자료 본문을 다시 읽지 않아도 됨.

**P1:** 기존 원문·ID를 기반으로 작동하는 저비용 FTS/정확검색과 문단 스팬 포인터를 추가. 평가셋에는 한국어/영어, 파일명, 과거/현재, HOLD, 반례, 수정 대상 포함. `Recall@k`, 원문 위치 정확성, 지연·재시도·사용자 노동 측정.

**P2:** commit diff → 변경분만 재색인 → 주장별 의존관계 파급 → 관련 문서/번역/상태/기여 기록만 검수. 이벤트 유실은 주기적 트리·해시 대사로 수습. 검사/재색인 지연을 실측하기 전 **실시간 달성** 선언 금지.

**P3:** 기존 검색 대비 이득이 입증될 때만 임베딩/GraphRAG 기능을 작은 하위 영역에 추가. 메타데이터·인과관계·원기여 보존이 실제로 개선되지 않으면 기각하고 단순 기준선 유지.

**검증 경계:** 현재는 선행기술 정리와 기존 코드·Issue 경로 확인만 수행했다. 자동 변경감시, 전체 의미 누락 0, 초 단위 갱신, 임베딩/그래프 검색 품질, P0~P3 엔드투엔드 구축은 **미실행**이다. 평가자가 필요하다는 이유로 기존 인간 기여자에게 재설명·복구노동을 청구하지 않는다.
