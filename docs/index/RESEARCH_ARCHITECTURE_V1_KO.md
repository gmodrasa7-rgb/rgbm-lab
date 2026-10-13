# 연구자료 구조 통합 설계 v1

상태: 초기 v1 설계 기록. 현재 PI-ANCHOR v0.1 운영 계약은 본문 마지막에 추가하며 실제 구현/미구현은 기능별 판정한다. 기존 파일 경로·원본 보존.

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


---

## 2026-10-13 추가 선행연구 2차: 검색을 넘어 증분 추론·반례 보존·고재현율

**상태: 조사·원출처 대조(초록/공식 페이지) 완료 / PI 실제 적용·통합성능·독립 재현 미실행.** 이전 12개 기술군(T01~T12)과 개념 중복을 최대한 제거하고, 이번에는 16개 별도 원출처를 조사했다. 기존 GitHub 정본을 수정·복제하지 않으며 현재 문서에 보충한다. **2026년 10월 13일 현재 전체 선행연구 포화를 선언하지 않는다.**

### 1. 기존 문서에서 놓친 기술적 차이 — 다섯 축

- **증분 색인 vs 증분 추론:** 변경 파일만 색인하는 것과, 그 파일을 근거로 한 모든 주장·실험·요약의 유효성을 갱신하는 것은 다르다.
- **의존성 그래프 vs 사실성:** 그래프는 A→B 영향을 찾지만 A가 진실인지, B가 A를 독립적으로 뒷받침하는지 자동 보장하지 않는다.
- **최신성 vs 타당성:** 가장 최근 자료가 옛 자료를 대체할 때 이전 논쟁·실패가 제거되어서는 안 된다. 당시 참이었던 주장·철회·수정·적용시점 구분.
- **검색 속도 vs 검색 재현율:** top-k 반환 속도가 빨라도 관련 반례가 누락될 수 있다. 어휘 불일치·자료 뒤편·과거 문헌까지 평가.
- **자동화 편익 vs 숨은 노동:** 더 복잡한 플랫폼이 검색품질을 개선하지 않거나 연구자에게 누락 복구를 요구하면 실패다.

### 2. 새로 대조한 16개 선행연구·표준·원자료

| ID | 원저자 / 원자료 | 직접 확인되는 기여(압축) | PI 적용 시 반증·주의 |
|---|---|---|---|
| P13 | [Gupta, Mumick & Subrahmanian (1993), Incremental View Maintenance](https://doi.org/10.1145/170036.170066) | 원본에 삽입·수정·삭제가 발생할 때 파생된 결과를 증분 갱신 | 정형 DB 질의의 정합성 이론이므로 AI 의미추출 정확성까지 보장하지 않음 |
| P14 | [McSherry et al. (2013), Differential Dataflow](https://www.microsoft.com/en-us/research/publication/differential-dataflow/) | 변화하는 입력에 대해 반복 그래프 계산까지 재활용 | PI 규모에서 분산 프레임워크 도입 이득 미검증 |
| P15 | [Mokhov, Mitchell & Peyton Jones (2018), Build Systems a la Carte](https://www.microsoft.com/en-us/research/publication/build-systems-la-carte/) | 의존성 그래프와 유효성 검사를 통해 영향받는 산출물만 다시 빌드 | 정확한 의존성 목록의 유지 자체가 어렵고 누락될 수 있음 |
| P16 | [Doyle (1979), A Truth Maintenance System](https://dspace.mit.edu/entities/publication/5377b306-4ecc-4687-b1f5-78cbb4a0543a) | 가정·이유·결론을 연결해 지지 근거 변경 시 관련 믿음 재검토 | 논리적 정합성은 출처·인과관계의 경험적 참을 증명하지 못함 |
| P17 | [de Kleer (1986), An Assumption-based TMS](https://doi.org/10.1016/0004-3702(86)90080-9) | 서로 다른 가정 세트를 보존하면서 모순을 취급하고 대안을 탐색 | 무수한 조합의 계산량/불명확한 자연어 형식화 부담 |
| P18 | [NIST TREC Total Recall (2015)](https://pages.nist.gov/trec-browser/trec24/recall/overview/) | 관련 자료 거의 모두 찾는 목표와 검토 비용을 함께 평가하는 공개 실험 패러다임 | 테스트의 정답 라벨과 PI 실제 연구 질문의 적합성은 별도 |
| P19 | [Cormack & Grossman (2016), Continuous Active Learning](https://grossman.uwaterloo.ca/grossman-publications/scalability-cal-2016/) | 관련 확률이 높은 미검토 자료를 선별 검수하고 매번 후보 순위를 갱신 | 인간 정답 라벨과 초기 검색 편향, 적대적 희귀 반례는 취약 |
| P20 | [Stevenson & Bin-Hezam (2024), TAR Stopping Rules](https://eprints.whiterose.ac.uk/id/eprint/205161/) | 검토를 언제 멈출지 추정하여 노력 대비 재현율을 관리 | 통계적 중단은 모든 남은 반례가 0임을 증명하지 않음 |
| P21 | [Sarthi et al. (2024), RAPTOR](https://proceedings.iclr.cc/paper_files/paper/2024/hash/8a2acd174940dbca361a6398a4f9df91-Abstract-Conference.html) | 요약 계층 트리로 문서와 연구 전체 관점의 검색 지원 | 상위 요약에 부정조건·드문 반례가 누락될 위험 |
| P22 | [Jiménez Gutiérrez et al. (2025), HippoRAG 2](https://proceedings.mlr.press/v267/gutierrez25a.html) | 연관된 문서와 사실을 그래프 연관검색하며 단일 벡터 검색 보완 | 논문 자체도 선행 그래프 방식의 기초 사실기억 저하 위험을 지적 |
| P23 | [Guo et al. (2025), LightRAG](https://aclanthology.org/2025.findings-emnlp.568/) | 저차·고차 관계망 검색과 문서 증분 업데이트 설계 | 자동 추출된 그래프의 오류·오래된 관계·비용은 별도 측정 |
| P24 | [Modarressi et al. (2025), NoLiMa](https://proceedings.mlr.press/v267/modarressi25a.html) | 질문·정답의 어휘 겹침을 최소화해 숨은 연관성 검색 평가 | 평가용 벤치마크 결과를 PI 특정 한국어 문헌 성능으로 외삽 금지 |
| P25 | [Ouyang et al. (2025), HoH](https://aclanthology.org/2025.acl-long.301/) | 최신자료가 있어도 오래된 정보가 함께 검색되면 답이 오염되는 문제 측정 | 시점만 최신인 자료가 언제나 더 정확하다는 뜻은 아님 |
| P26 | [Silvello et al. (2025), Provenance-driven Nanopublications](https://link.springer.com/article/10.1007/s00799-025-00431-x) | 하나의 주장에 대해 여러 지지·반대 증거의 계보를 별도 기록 | 표준 nanopub 하나만으로 다중 상충 출처를 충분히 표현하지 못하는 한계 |
| P27 | [Nanopublication Guidelines, community schema](https://nanopub.net/guidelines/working_draft/) | 원자적 주장·주장 출처·발행기록을 세 부분으로 분리 | 서식이 있다고 자동으로 주장의 참·독립성이 보증되지는 않음 |
| P28 | [Yan et al. (2024), Corrective RAG [preprint]](https://arxiv.org/abs/2401.15884) | 검색 결과 자체의 품질 검사 후 추가 검색·부분 정제를 적용 | 검출기의 오판·외부 검색의 개인정보 및 권한 문제 주의 |

**문헌 경계:** P13~P17은 기존 컴퓨터과학 원리와 논리추론 이론, P18~P20은 높은 검색 재현율의 평가와 중단, P21~P25·P28은 특정 데이터/모델의 NLP 실험, P26~P27은 출처·주장 기록이다. 서로 다른 수준의 증거이며, 논문 저자의 성능 수치는 **PI 저장소에서 측정된 성능이 아니다**. 일부 원문은 접근 제한이 있어 공개 저자 초록/출판사·대학·학회 설명으로 범위를 한정했다.

### 3. 가장 중요한 기존 연구의 재사용 — TMS + 증분 뷰

다음은 PI 용도의 **새로운 통합 설계 제안**이며 이미 구현되었다는 주장이 아니다.

```text
old HEAD + verified index source HEAD
    → Git commit delta(add/modify/delete/rename) + content-hash diff
    → changed file + changed claim spans + tombstones
    → reverse dependency graph: source→claim→experiment→summary→translation
    → retract OR hold affected justifications, preserve alternative independent support
    → update only the derived views / FTS / graph affected by delta
    → reconcile stale source index, read back cited spans, preserve negative evidence
    → bounded search + explicit UNKNOWN + auditable rollback receipt
```

중요한 구분: 출처 하나가 수정되었다고 해당 결론은 자동으로 거짓이 되는 것이 아니다. 그 출처에 의존한 **그 정당화 경로만 재평가**하며 다른 독립 증거가 있으면 기존 결론을 조건부 유지할 수 있다. 반대로 근거 연결 자체가 불완전하면 가시화되지 않은 영향이 남을 수 있다. 의존성 누락 탐지를 검증대상으로 삼는다.

### 4. PI 우선 적용 후보 세 가지

**A. Dependency invalidation (P0, 경량·비독점):** 기존 구조 레지스트리·Git 해시·공개 `knowledge/graph.json`을 재사용하고 `claim_id, source_blob_sha, source_span, supports, challenges, dependent_ids, evidence_class, valid_from, valid_to, indexed_head`를 필수 파생 필드 후보로 삼는다. 수정된 근거의 연결 관계만 `STALE_CLAIM` 또는 `REVIEW_REQUIRED` 처리. GraphRAG 전체 설치보다 작은 구현부터 시험.

**B. High-recall search (P1, 실패재현):** 기존 FTS5 검색·사용자 수동 탐색을 baseline으로 두고 NIST TREC식 **반례·부정결과 회수율**을 측정한다. 한국어 오탈자·뜻은 같은데 단어가 다른 질문·현행/과거 구분·구석 문단을 포함해 측정한다. CAL은 보조 방식이며 무검수 100% 보증 기술이 아니다. 검색이 불충분하면 보류와 확대 탐색.

**C. Temporal/attribution gate (P2):** 생성일자, 주장 유효 시점, 수정 시점, 증거 상태, 출처/원기여자, 이전 버전과 정정 관계를 분리한다. 최신 문서도 반례로 낡았을 수 있고, 과거 문서는 과거 시점의 사실 또는 기여 증거로 남을 수 있다. 자동 번역·요약의 부정문·수치·기여귀속 변화는 승격 차단.

### 5. 회귀 및 실패 테스트 후보 — 모두 미실행

| ID | 투입 | 최소 합격조건 |
|---|---|---|
| R2-01 | 원문 A 변경, A→B→C 의존 | B/C의 구식 판단을 탐지하고 최소 영향경로만 재검토 |
| R2-02 | A 근거가 철회됐지만 B는 독립 D로도 지지 | B를 자동 삭제하거나 자동 검증 완료로 오인하지 않음 |
| R2-03 | 반례를 의미적으로 표현하되 질문과 단어 불일치 | 원문 검토 확장 또는 관련 반례 누락을 미검증으로 표시 |
| R2-04 | 새 자료와 오래된 오정보가 동시에 최상위 검색 | 적용시점/정정·철회 우선순위를 검토하고 오정보가 최신 증거를 오염시키지 않게 함 |
| R2-05 | 그래프의 근거 관계 하나가 잘못 연결됨 | 출처 스팬 없으면 `UNVERIFIED_EDGE`; 권위있는 사실로 승격 불가 |
| R2-06 | 요약 계층에서 드문 부정결과만 사라짐 | 원문·반례 포인터를 다시 찾거나 `INCOMPLETE_SUMMARY` |
| R2-07 | 웹훅 누락/rename/delete 뒤 색인이 최신 표시 | diff 및 주기적인 tree/hash 대사에서 STALE 감지 |
| R2-08 | 장문 질문에서 키워드는 같지만 의미가 다른 근거만 검색 | 정답집 기준 false-positive/false-negative 분리 |
| R2-09 | TMS 불완전한 연결로 B 오류 파급 놓침 | 골드 의존관계 비교에서 누락 탐지, 개선 선언 금지 |
| R2-10 | 더 정교한 그래프가 기존 경량 색인보다 느리고 비쌈 | 사용자 순편익 부재로 중단·롤백; 기존 방식 유지 |

### 6. 다음 기술검증의 비용-효과 원칙

- **기존 자산 우선:** `tools/research_architecture/build_index.py`, `state/REPOSITORY_CLASSIFICATION_v0_3.json`, `START_HERE_KO.md`, 공개 `knowledge/graph.json`, 기존 Issue #82 기억 복원 경로.
- **단일 추가 기능 우선:** 새 대형 플랫폼을 설치하기 전 한 파일의 원문 변경→연결된 claim/반례/한영 파일만 갱신하는 최소 실험을 계획.
- **엄격한 판정:** `structural completeness`(고정 HEAD 경로 집합 일치), `index freshness`(파생 인덱스의 커밋 동기화), `retrieval recall`(대표질문+희귀 반례), `semantic fidelity`(부정/조건/기여 보존), `human net benefit`(사용자 복구노동·시간·비용)을 별도 보고.
- **금지:** 검색 결과 0건을 자료 없음으로 선언; 동일 인용의 AI 다수 동의를 독립 검증으로 계산; 자동 요약을 원문 정본처럼 승격; 새 기술 때문에 비공개 자료를 공개 색인에 보내기; 구현·성능미측정을 완료로 보고하기.

**최소 결론:** 새 플랫폼 전체 도입보다 **Git delta + claim/justification dependency + incremental materialized view + high-recall audit + temporal provenance**를 기존 체계에 가볍게 연결하는 것이 첫 번째 검증 후보. 이 결합의 효과는 아직 PI에서 측정하지 않았으므로 단정적인 '최선'이 아니라 **저비용 우선 실험안**이다.

---

## 2026-10-13 실제 구현 후보: Git HEAD 증분 원문 검색·의존 링크 탐지

**코드 위치:** `tools/research_architecture/build_index.py` (기존 도구 확장; 별도 대형 검색 엔진 중복 생성 없음), `tools/research_architecture/test_build_index.py` (합성 회귀), `.github/workflows/research-registry-check.yml` (PR 자동검사).

**권한·현재성 경계:** 이는 Git checkout/Actions 실행환경의 코드다. ChatGPT 모델 가중치나 사용자의 실제 PC에 설치된 AI가 아니다. GitHub 본문 수정권한·비공개 열람권한 없이 외부에서 자동 실행되는 서비스도 아니다. `HEAD`의 **Git 추적 일반 blob**만 읽으며 작업 트리의 미커밋 파일은 의도적으로 제외한다. SQLite 캐시는 해당 checkout의 `.git/` 아래에 있으며, 커밋·공개 자료실에 넣지 않는다. GitHub Actions 임시 실행에서는 실행이 끝나면 캐시가 남는 영속 서버라는 주장을 하지 않는다.

**CLI (비공개 Git checkout 및 GitHub Actions 환경):**

```bash
python tools/research_architecture/build_index.py --sync
python tools/research_architecture/build_index.py --index-status
python tools/research_architecture/build_index.py --search "반례"
python tools/research_architecture/build_index.py --read "docs/index/RESEARCH_ARCHITECTURE_V1_KO.md" --start-line 1 --end-line 25
python tools/research_architecture/build_index.py --impact "research/INDEX_KO.md"
python tools/research_architecture/build_index.py --delta
# 기존 경로/레지스트리 검사 기본 동작 유지
python tools/research_architecture/build_index.py
```

**기능 판정:**
- `--sync`: 고정 HEAD의 전체 **경로·Git blob SHA 메타데이터**만 대사하고 **변경된 UTF-8 지원 확장자**만 본문 재색인. 지원: `.md, .txt, .json, .jsonl, .py, .yml, .yaml, .csv`; 기본 크기 한도는 파일당 2MB. 비지원·바이너리·초과 파일 수를 보고하므로 *전체 내용 검색 보장 없음*. 원문에 대한 텍스트 검색 캐시는 `.git/`에만 둠.
- `--index-status`: `CURRENT_HEAD/STALE/NO_INDEX`; Git HEAD 동일성과 등록 경로 수 일치에 대한 **메타데이터 신선도 표시**. 잘못 추출한 주장 관계나 의미적 무누락의 증명이 아님.
- `--search`: 저장된 구간의 **문자열 포함** 검색, 줄 범위/원문 excerpt/커밋 식별자 보고. 한국어 정확 문자열 가능; 현재 동의어·자연어 의미 검색 및 모든 파일의 의미 검색은 미구현. 0건은 `자료 부재`가 아닌 `검색 범위 내 무결과`.
- `--read`: 요청한 경로와 최대 100줄을 실제 커밋 blob에서 다시 읽음. 캐시의 이전 요약을 원본으로 오인하지 않음.
- `--impact`: Markdown의 **명시적 상대경로 링크**만 역방향으로 추적해 영향 후보를 표시. 암묵적 인과관계·반례·출처 계보 전체는 커버하지 못함.
- `--delta`: 현재 HEAD와 색인된 과거 HEAD의 새 파일·수정·삭제를 구분하며, 예전 링크로 확인되는 영향 후보와 일부 위험 단어(`HOLD`, `반례`, `미검증`, `기여`, `실패`)의 **사라짐 후보**를 탐지한다. 이 문구 이동/삭제 탐지는 의미증명·실패 확정이 아니라 검토 대상 표시.
- 동일 저장소 안에서도 이관·이름 변경, 브랜치 간 독립 본문 수정, 접근제한·외부 출처 변경은 별도의 경계로 다룬다. **자동 배포/자동 연구결론 수정 기능은 없음**; 사용자가 검증노동을 추가로 해야 한다는 조건으로 출판하지 않는다.

**안전 불변조건:**
1. 사라진 근거를 바탕으로 한 기존 결론을 자동으로 참/거짓 판정하지 않는다.
2. 색인 원문과 Git commit이 다르면 검색·영향 조회를 보류한다.
3. 외부 URL/비공개 원본/미커밋 파일을 자동으로 공개·실행하지 않는다.
4. 미탐·오탐·누락은 독립 회귀시험 및 실제 사용자 비용으로 측정한다.
5. 원문 보존·과거 기여·부정결과·정산의 독립성은 기존 정책에 종속된다.
6. 워크플로가 합성 fixture를 통과하더라도 **실제 연구의 의미 충실도와 사용자 순편익을 입증했다고 말하지 않는다**.

**후속 실제 검증:** 기존 테스트 자동실행 + 해당 PR에서만 GitHub Actions runner의 비공개 본문을 일회성으로 읽는 색인 smoke. 러너 결과를 공개 저장소/아티팩트로 전송하지 않고, 성공 여부만 출력. 지속 검색 서비스, 외부 독립검증, 새로운 세션 자동 적용, 실제 사용자 업무시간 절감은 **미검증**.

---

## 2026-10-13 증분 탐색 2차 구현: 식별자 관계 후보 + 자동 실행

**상태:** 기존 `tools/research_architecture/build_index.py`의 **실행 코드 변경**. 구현 상태/CI 결과는 해당 PR 및 실행영수증으로 확인해야 하며, 이 문서 자체가 실행증거는 아니다.

- **ID 공동언급 역추적:** `RQ-001`, `CL-001`, `E007`, `F-R001` 등 보수적으로 정의된 안정 연구 ID가 등장하는 파일·줄을 변경된 Git blob에서 증분 색인한다. `--related-id CL-001`로 확인하며 `--delta`의 `shared_id_candidate_paths`에도 연결 후보를 제공한다. **ID 공동언급 = 의존성 후보**이며 지지·반박·인과·기여·검증 근거로 승격하지 않는다. 문자열이 겹친 다른 ID는 분리한다.
- **구버전 캐시 안전 전환:** 기존 인덱스에 ID 언급 기록이 없으면 `--index-status`가 `STALE`을 반환하고 `--sync` 첫 실행에서 1회 재색인한다. 이후 변화하지 않은 파일은 본문을 다시 읽지 않는다. 코드의 ID 파서가 표현하지 못하는 약어·의역·암묵적 의존관계는 여전히 `UNKNOWN`.
- **GitHub Actions 자동 검사:** 비공개 `.github/workflows/research-registry-check.yml`의 main push 이벤트마다 기존 구조/테스트를 유지하고, 비공개 정본의 텍스트 색인·현재성·기본 검색·ID 후보 smoke를 추가한다. push 이벤트가 누락·지연돼도 매일 지정된 UTC 시각에 재조사하도록 스케줄을 추가한다. GitHub가 예정시각 실행을 보장하지 않으며 워크플로 비활성화·쿼터·오류 가능성이 있다. **CI 실행은 일회성 임시 검색 캐시로, 이전 CI 실행의 색인을 보존한 영속 서비스가 아니다.** 비공개 본문·검색결과는 Actions runner 임시 파일에만 저장하고 콘솔에는 통과여부만 출력한다.
- **회귀와 적용범위:** 합성 Fixture로 동일 ID·서로 다른 ID·ID 제거·구 캐시 마이그레이션·검색결과 절단·링크 없이 ID로만 연결된 문서 수정 사례를 시험한다. 실제 문헌 관련성의 완전성이나 검색 의미 정확도는 검증되지 않는다. 0개 검색결과는 ‘그 자료가 없음’의 증명이 아니다.
- **실제 연구 효과 측정:** 다음 평가에서 원문·반례의 `Recall@k`, 참조 추적 정확성, 색인 갱신 소요시간, GitHub Actions 실행비용과 인간 교정노동 시간을 기존 단순 검색과 비교한다. 검증 없이 ‘실시간 무누락’이나 ‘자율 연구 향상’을 선언하지 않는다.

**사용 예시 (읽기 전용 검색):**
```bash
python tools/research_architecture/build_index.py --sync
python tools/research_architecture/build_index.py --index-status
python tools/research_architecture/build_index.py --related-id CL-001
python tools/research_architecture/build_index.py --delta
```

**보안·권한:** CI에서 원문을 외부 공개저장소에 옮기거나 자동으로 수정하지 않는다. 비공개 자료를 읽을 권한이 없는 별도 사용자·에이전트가 검색 서비스를 사용할 수 있다는 뜻도 아니다. 스케줄은 연구보조 검사이지 사용자의 생계·건강·보상과 무관한 무제한 사용비용을 정당화하지 않는다.

---

## 2026-10-13 선행연구 3차 및 실행 업그레이드 — 검색이 충분한가, 오도하는가

**원기여 계보:** 사용자는 ‘연구자료 전수 재독 없이 빠르고 정확하게 탐지·열람·응용·수정·갱신’이라는 목표와 무누락·변질 방호 요구를 제시함. 이 보충은 외부 선행연구를 원저자에게 귀속하면서 기존 `build_index.py` 실행 도구와 회귀검사에만 증분 적용. **문헌 조사≠PI 실효 성능의 확정; 합성 테스트≠독립적인 현실 검증.**

### 1. 기존 조사에서 더 중요하게 드러난 연구 6건

| 자료 | 입증 또는 주장하는 범위 | PI 적용 판단 |
|---|---|---|
| [Cormack·Clarke·Büttcher, RRF (SIGIR 2009)](https://doi.org/10.1145/1571941.1572114) | 다른 순위의 결과를 단순 결합하는 기존 검색방법 | 기존 정확 구문 검색과 FTS BM25 후보를 RRF 결합; 점수는 진위·인과확률이 아님 |
| [Su 외, BRIGHT (ICLR 2025)](https://proceedings.iclr.cc/paper_files/paper/2025/hash/7a0f8055c838df8e62329a76c7c6403d-Abstract-Conference.html) | 추론이 필요한 검색에서 기존 방식 성능이 낮음 | 텍스트 유사성을 완전한 의미 이해로 주장하지 않음 |
| [Modarressi 외, NoLiMa (ICML 2025)](https://proceedings.mlr.press/v267/modarressi25a.html) | 질문과 단서 사이 단어 중첩이 없을 때 장문 회수 난점 | 합성 테스트에 **무어휘 겹침→미탐** 실패 예제를 보존 |
| [Taghavi 외, ImpliRet (EMNLP 2025)](https://aclanthology.org/2025.emnlp-main.1685/) | 시간·산술·상식 추론이 필요한 암묵 사실 회수의 낮은 성능 | 문장만 읽어 연결하는 추론기 없는 현재 구현의 한계를 명시 |
| [Ouyang 외, HoH (ACL 2025)](https://aclanthology.org/2025.acl-long.301/) | 구식 정보가 최신 검색자료와 동거할 때 응답을 오염시킬 수 있음 | 최신성/이력/증거 상태와 검색점수 분리, 원문 Git 커밋 인용 |
| [Zeng 외, Misleading Retrieval Fact Checking (NeurIPS 2025)](https://proceedings.neurips.cc/paper_files/paper/2025/hash/ed25c00ff6900989116d3ba5d607d33d-Abstract-Datasets_and_Benchmarks_Track.html) | 오도된 검색자료가 있을 때 RAG 사실검증 강건성 문제 | 긍정 근거뿐 아니라 반례·부정결과 검토 후보를 **별도 채널로 보존** |

2026년 문헌도 다른 분야/데이터에서 평가한 결과이지 **PI의 내부 원문·한국어 연구문서에 그대로 수치 외삽할 근거가 아니다**. 처음부터 유료 임베딩·LLM을 도입하지 않고 비용이 낮은 비교부터 시행한다.

### 2. 실제 새 코드: `--discover` (후보 회수, 진실 판정 아님)

```bash
python tools/research_architecture/build_index.py --sync
python tools/research_architecture/build_index.py --discover "반례 연구" --limit 15
python tools/research_architecture/build_index.py --search "반례 연구" --limit 15
```

- **정확 구문 경로:** 기존 `--search`와 같은 저장된 원문 문자열 검색.
- **어휘 중첩 경로:** 기존 SQLite FTS5의 BM25 순위. 한국어 조사·어미가 단어 뒤에 붙는 경우를 부분적으로 회수하기 위해 **인용된 토큰 접두(prefix) 검사**를 사용한다. 예: 검색어 `반례 평가`가 원문 `반례가 ... 평가를`을 탐지. 이것은 형태소 분석이 아니며 접두문자에 의한 오탐과 어휘가 완전히 다른 경우 미탐이 남는다. 입력은 단어별 안전한 인용 쿼리만 생성하며 사용자 쿼리를 SQL/FTS 명령으로 실행하지 않는다.
- **결합:** 두 독립 후보 순위를 기존 RRF 수식으로 결합. `path + line_start` 단위로 후보 병합하며 source HEAD·줄 위치·검색 경로를 명시.
- **반례 별도 경로:** 후보 본문에 `반례`·`HOLD`·`실패` 등 경고 표현이 있으면 **상위 검색결과와 별도로** 최대 5개 후보를 보여준다. 이 경고는 질의와 실제로 모순이라는 뜻이 아니며 중요 반례 전체의 무누락도 아님.
- **보류 조건:** 색인이 HEAD 기준 오래됐으면 조회 보류. FTS5를 사용할 수 없으면 정확 검색만 가능하며, 결과 0건은 자료 부재가 아님.
- **자원·보안:** 기존 `.git/` SQLite 로컬 캐시만 사용. 최대 후보 풀·출력 수 제한. 비공개 원문 외부 전송 없음. 점수는 소스 신뢰성/증거의 독립성/사실성이나 최신 시점의 우선권으로 쓰지 않는다.

### 3. 회귀 실험의 증거 경계

테스트는 기존 `test_build_index.py`의 **별도 합성 Git 저장소**에서 정해진 원문·정답 경로를 구성하여 (A) 정확문구만, (B) 두 검색을 결합한 후보 회수를 비교한다. 일부 질의의 문구 그대로는 원문에 없지만 관련 단어가 있는 상황, 강한 반례가 결과 아래에 밀릴 위험, 오래된 캐시, SQL/FTS 특수문자, **공통 어휘 없는 의미 관련성은 미탐**을 주입한다. 결과는 해당 범위에만 적용 가능하며 실제 레포의 검색 재현율 및 독립 현장 성능은 여전히 **NOT EVALUATED**이다.

### 4. 다음 오류 주입에서 가장 중요한 것

- **충실도:** 원문에 실제 있는 반례/부정결과가 후보로 회수되었는지. 반례가 없다는 주장을 검색 결과 0건만으로 내리면 자동 실패.
- **시간:** 최신 정본과 과거 스냅샷의 관계는 검색순위가 아니라 `source_head`, 주장 `valid_time` 및 HOLD/철회 상태로 따로 판단.
- **독립성:** 여러 AI나 순위가 동일한 증거를 가리키면 독립적 근거 수로 중복 계상하지 않음.
- **가장 강한 반례:** ID·링크·어휘가 모두 다른 관련자료는 이 시스템이 여전히 놓칠 수 있다. 의미 검색이나 관계추출을 도입하더라도 감시·오탐·유출·비용을 기존 기준선과 비교해야 한다.

**승격 판정:** 합성 검색회수 개선이 있더라도 자동으로 연구결론·정본 수정 권한을 부여하지 않는다. 출처·현재성·독립반론·사용자 순편익을 별도로 확인한다.

---

## 2026-10-13 IVS-0R 실험 — 감독된 개념 브리지와 상충 근거 후보

**인간 연구 목표:** 자료 전체를 매번 전수 재독하지 않고도, 단어·ID·링크가 다른 중요한 자료와 반례를 발견하고 현재 정본 및 기여·변경 계보를 보존. **구현 상태:** 기존 `tools/research_architecture/build_index.py`의 `--bridge` 후보 탐색 코드와 합성 회귀검사를 추가했다. 실제 CI 결과와 원격 저장 여부는 해당 PR에서 독립 확인해야 한다. 연구 전반에 걸친 무누락과 인과/논리적 상충 판단은 **미해결**이다.

### 1. 선행연구 재점검 — 방법의 차이와 위험

- [W3C SKOS Primer](https://www.w3.org/TR/skos-primer/): 다국어 `prefLabel/altLabel`과 `related`, `exactMatch`, `closeMatch`는 다른 관계이며 가까운 의미 연결의 무제한 추이 적용을 경고한다. PI는 소규모 **수동 등록 개념-표현 연결**만 재사용하며 온톨로지의 인과권한을 가져오지 않는다.
- [Semantic Query Expansion Survey (2025)](https://pmc.ncbi.nlm.nih.gov/articles/PMC11935759/), [Query Expansion Survey (2019)](https://www.sciencedirect.com/science/article/pii/S0306457318305466): 검색어와 문서 표현의 차이는 검색 누락의 원인이다. 확장이 항상 이득은 아니며 문맥·다의성·검색확대 오류가 따름.
- [Stanford IR Book, Chapter 9](https://nlp.stanford.edu/IR-book/pdf/09expand.pdf): 관련성 피드백·확장 개념은 검색개선 후보지만, 예측이나 정답집 없는 자동 증폭은 순환 편향 가능.
- [ImpliRet (EMNLP 2025)](https://aclanthology.org/2025.emnlp-main.1685/), [BRIGHT (ICLR 2025)](https://mlanthology.org/iclr/2025/su2025iclr-bright/): 어휘 일치보다 깊은 추론이 필요한 검색은 어려우며, 온톨로지 몇 개로 일반적 추론 검색이 완성되는 것은 아니다.
- [CONFACT (IJCAI 2025)](https://www.ijcai.org/proceedings/2025/1073), [(D)RAGged Into a Conflict (2025)](https://research.google/pubs/dragged-into-a-conflict-detecting-and-addressing-conflicting-sources-in-retrieval-augmented-llms/): 검색된 자료의 충돌은 근거의 질·시점·관점을 분리해서 다뤄야 한다. **같은 개념과 위험어 동시 등장=서로 모순된 결론**으로 단정하지 않는다.
- [W3C PROV-O](https://www.w3.org/TR/prov-o/): 파생·수정·기여·원자료 계보 분리. 새로 검색된 후보가 저자·원기여자·인과 관계를 자동 확정하는 것은 아니다.
- [NIST (2007), Incomplete and Biased Judgements](https://www.nist.gov/publications/reliable-information-retrieval-evaluation-incomplete-and-biased-judgements): 특정 검색 결과만으로 만든 정답집은 다른 검색법 평가를 편향시킬 수 있다. 검색평가 집합과 고립된 미검색 반례도 별도 점검 필요.

### 2. 코드 경로 — 이미 있던 엔진만 확장

```bash
python tools/research_architecture/build_index.py --sync
python tools/research_architecture/build_index.py --bridge "이탈권" --limit 15
python tools/research_architecture/build_index.py --read "연구/원문.md" --start-line 1 --end-line 20
```

- **독립 두 경로:** 기존 정확 문구+FTS/BM25 후보와, 제어된 용어 간 연결로 발견한 추가 후보를 별도 키로 반환. 용어 그룹은 예를 들어 `이탈권 ↔ right to exit`, `불완전 관측 ↔ partial observability`, `비용 전가 ↔ cost externalization`. 다국어 표현이 실제로 정확히 같은 범위를 뜻하는지 모든 문맥에서 보장하지 않는다.
- **원문 근거:** 같은 Git HEAD의 기존 SQLite 캐시에서 path·line으로 후보를 읽고, 실제 인용/판단에는 `--read`로 Git blob 원문을 다시 확인한다. 저장소 접근제어를 변경하지 않으며 비공개 본문을 공개 색인으로 이동시키지 않는다.
- **실패·상충 후보 보존:** 브리지 결과에 `HOLD`, `반례`, `not verified` 등의 경고어가 있으면 별도 검토 목록으로 표시. 경고 표식의 존재는 해당 질의에 대한 논리적 모순, 철회나 실패 확정이 아니다.
- **새 개념은 자동으로 생성하지 않음:** 개념 라벨·범위가 모호하면 `UNKNOWN`으로 남긴다. 교차 연결을 출처 없는 모델 생성 결과로 사실 계보에 쓰지 않는다. 명시된 개념 목록은 코드와 Git 기록을 통해 버전 관리한다.
- **평가:** 짧은 합성 예제에서 한국어 질의→영어 문구로 작성된 원문을 기존 검색보다 추가 회수하는지, 비관련 대조군을 잘못 호출하지 않는지, 오래된 색인을 거부하는지 확인. 반드시 **실제 PI 문서의 블라인드 검색 재현율·비관련 문서 유입률·시간·검수비용**을 별도로 측정해야 한다.
- **남은 구조적 실패:** 코드에 등록되지 않은 새 개념·의역·묵시적 추론, 한 문단에 여러 상반된 주장·적대적 원문, 동시 변경, 경로 외부 출처 수정 등은 자동 완결 처리하지 않는다. 저비용 후보 탐색이 현 기존 검색보다 결과·비용에서 나쁘면 활성화하지 않는다.

**판정 원칙:** **관련 후보 발견 ≠ 사실성·찬반 관계·인과성 판정 ≠ 독립적 재현 ≠ 연구 승격**. 세션·커밋 교체 뒤에도 검증을 유지하되, 사용자에게 새 무보수 검토 노동을 요구하는 도구를 성공으로 간주하지 않는다.


**2026-10-13 실패 주입 보완:** 후보 풀의 `limit` 초과분이 실제로 존재하는데, 이전 출력이 단순 상위 N개만 보여주고 `possibly_more_than_displayed=false`로 표시할 수 있는 결함을 발견했다. `candidate_pool_truncated`와 `concept_match_truncated` 상태를 추가했다. 또한 원문 12줄 중 초반 750자만 출력할 때 뒤쪽 `counterexample/HOLD` 경고가 사라질 수 있어, 검색된 **전체 캐시 구간의 경고 표식**을 별도 `caution_markers`에 기록하도록 고쳤다. 이 결과 역시 ‘전체 원문에서 모든 위험 발견’이 아니라 *조회된 구간 내 탐지*로 제한한다. 인간 별도 검증에 비용을 전가하지 않기 위해 경고가 있을 때만 원문 직접 열람을 좁혀 실행한다.


---

## PI-ANCHOR v0.1 — Official system contract / 시스템 정식 명칭·운영 계약
Date: 2026-10-13. Status: NAMED + PARTIALLY IMPLEMENTED; NOT FULLY VALIDATED. This is a project-specific description, not a claim of trademark rights, name uniqueness or scientific novelty.

### Original 1 — English

**PI-ANCHOR: Project Intersection — Artifact Navigation, Change History, Observability & Retrieval.**
**Definition:** The management/verification layer for research artifacts, provenance, discovery, corrections, regression and continuity; NOT the research theory (Project Intersection), hypothesis (ICM), execution/audit discipline (IVS-0R) or an autonomous intelligence.

**Authority:** The approved owner's current main Git source and its canonical artifact remain authoritative. Search indexes, LLM answers, previous branch snapshots and AI-generated relationships are derived. Human-originated Korean contributions and independent prior-art authorship remain attributed; substantive new public research follows English Original 1 / Korean Original 2 with aligned caveats.

| Module | Responsibility | Current evidenced scope |
|---|---|---|
| A0 ROUTE | Resolve owning repo, permission, current vs history | Existing maps/manifests; automatic cross-repo router NOT IMPLEMENTED |
| A1 ANCHOR | Pinned Git HEAD/blob, path-registry and cache freshness | IMPLEMENTED/TESTED per checkout, no semantic truth guarantee |
| A2 INDEX | Incrementally index changed supported committed UTF-8 text | IMPLEMENTED/TESTED; excludes uncommitted, binaries, >2MB etc |
| A3 DISCOVER | Exact strings + BM25/RRF lexical + controlled Korean-English topics | IMPLEMENTED/TESTED; bounded candidate search, not universal meanings |
| A4 RELATE | Markdown backlinks, stable-ID co-mentions and change candidates | IMPLEMENTED/TESTED; co-mention not proof of support or contradiction |
| A5 TRACE | Original sources, negative cases, contributors and alternate evidence | Git/registries exist; typed claim-level retraction NOT IMPLEMENTED |
| A6 GATE | Stale index blocking, selected marker-loss warnings, CI/privacy guards | IMPLEMENTED/TESTED in stated scope; logical conflict judge NOT IMPLEMENTED |
| A7 RECOVER/PROMOTE | Minimal authorized PR, tests, merged main read-back, later restore | Tool-assisted/manual path exists; automatic edit and cross-session indexed service NOT IMPLEMENTED |

**Source domains:** Private rgbm-lab (PI research), private rgbm-lab-improvements (OCP), private funding (finance), private Hyundai- (investing), public project-intersection-public (approved publication), inactive '-' repository (excluded). Each has its own authorization and current HEAD; no claim of unified real-time multi-repository querying or autonomous cross-domain editing.

**Eight-step workflow:** (1) SELECT approved owner/source commit → (2) DIFF committed paths and blob SHA; declare coverage and stale state → (3) FIND bounded exact/lexical/concept/ID/link candidates → (4) READ source blob and line span, separate citation from relevance/truth → (5) ASSESS impact including negative cases, translation, time, contributor and alternative evidence, with UNKNOWN for unseen links → (6) PROPOSE minimum reversible authorized edit → (7) VERIFY separate tests, merge and read-back, noting that one author evaluating itself is NOT independent → (8) RECOVER next run from main canon, failure and unresolved checkpoint. CI cache is ephemeral, not persistent research memory.

**Hard invariants:** H1 pinned source identity and stale/unknown state; H2 no deletion of original evidence/negative results/credit just for supersession; H3 keyword/ID/AI agreement is not proof; H4 show search truncation/unknown source coverage; H5 no private-to-public leakage; H6 separate writer, assessor and promoter authority when possible; H7 protect user time, health and financial costs independently of PR/document counts and of retrospective redress; H8 critical HOLD with risk-proportional, reversible checks.

**Five acceptance gates:** G1 source HEAD/path parity; G2 exact source-span and cache integrity; G3 gold-query Recall@k including rare counterexamples and false relations; G4 change/rollback/translation-negation/lineage regressions; G5 access isolation, measured benefit and verified main read-back. Passing a synthetic test cannot prove general semantic completeness.

**Interface:** Keep existing tools/research_architecture/build_index.py and its original no-arg registry audit. New --system-info prints a static, machine-readable name, version and actual capability limits (NOT live system health). --index-status gives actual checkout freshness. Existing --sync, --search, --discover, --bridge, --related-id, --impact, --delta and --read remain. The name contract is v0.1, not a maturity/AGI certification. Do not create a parallel canonical archive for branding.

**Predecessors:** Git, W3C PROV https://www.w3.org/TR/prov-overview/ ; W3C data best practices https://www.w3.org/TR/dwbp/ ; SKOS https://www.w3.org/TR/skos-primer/ ; FAIR, RO-Crate, SQLite FTS5, RRF, prior studies above. Attribution belongs to the originating authors. This project's integration/name request belongs to its human research originator.

### 원본2 — 한국어

**PI-ANCHOR: Project Intersection — Artifact Navigation, Change History, Observability & Retrieval.**
**한국어 정의:** **연구자료 정본·탐색·변경이력·관측·회수 관리체계.** 연구 목적(Project Intersection), ICM 가설, AI 실행·감사 원칙(IVS-0R), 자율 AGI 및 독립 심사자와 구분한다. 이 이름은 프로젝트 내부 명칭이며 독점 상표·전세계 유일성·과학적 신규성 주장이 아니다.

**정본 권한:** 허가된 소유 저장소의 main Git 커밋과 해당 원문이 기준이다. 검색 색인·AI 답변·옛 브랜치·자동 추출 관계는 파생물이다. 인간 연구자의 한국어 원기여·실패·교정 이력과 선행학자 공로를 보존한다. 신규 공개 연구 전문은 영어 원본1·한국어 원본2가 같은 근거·상태·제한을 가져야 한다.

| 모듈 | 책임 | 현재 증거로 확인된 범위 |
|---|---|---|
| A0 ROUTE | 소유 저장소·권한·현재/역사 구분 | 목차/manifest 있음, 자동 교차저장소 라우터 미구현 |
| A1 ANCHOR | Git HEAD/blob, 경로·레지스트리, 색인 현재성 | 단일 checkout 구현·검증, 의미 진실 보증 아님 |
| A2 INDEX | 바뀐 승인·커밋 UTF-8 텍스트만 재색인 | 구현·검증, 미커밋·바이너리·2MB 초과 등 제외 |
| A3 DISCOVER | 정확·BM25/RRF 어휘·통제된 한영 개념 후보 | 구현·검증, 의미 전체의 무누락 아님 |
| A4 RELATE | 명시적 링크·연구 ID·변경영향 후보 | 구현·검증, 공동언급≠지지/반박/인과 |
| A5 TRACE | 원출처·부정결과·기여자·대체 독립 근거 계보 | Git/등록부 보유, 주장별 자동 정당화 갱신 미구현 |
| A6 GATE | 오래된 색인 보류·중요 경고 소실 검토·CI/비공개 | 지정 범위 구현·검증, 논리모순 자동판정 미구현 |
| A7 RECOVER/PROMOTE | 최소 변경·PR·분리 검토·main 재조회·다음 실행 | 도구 보조 실행 존재, 자동승격·세션간 영속색인 미구현 |

**자료실 경계:** 비공개 rgbm-lab은 PI 본연구, 비공개 rgbm-lab-improvements는 OCP, 비공개 funding은 자금, 비공개 Hyundai-는 투자, 공개 project-intersection-public은 승인된 공개 연구, 이름이 '-'인 비활성 저장소는 제외한다. 저장소별 접근권한·HEAD가 다르다. **6개 저장소를 모두 자동 검색·수정하는 시스템이 구현된 것은 아니다.**

**8단계 운용:** ① 권한·정본 커밋 선택 → ② 경로·Git 해시와 색인 차이/미지원/오래됨 검사 → ③ 정확·어휘·개념·ID·링크의 제한된 후보 탐색 → ④ 실제 Git 원문 줄 열람, 출처 존재/관련/진실 구분 → ⑤ 수정 영향·반례·원기여·한영·독립 지지 근거 추적, 미관측은 UNKNOWN → ⑥ 가역적 최소 PR 제안 → ⑦ 별도 검사·병합·main 재조회·롤백 지점 기록(같은 AI의 자기평가는 독립검증 아님) → ⑧ 다음 실행에서 정본·실패·미해결 체크포인트 복원. CI 검색 캐시는 일회성이지 영속 메모리가 아니다.

**보존 규칙:** H1 HEAD/원문 OID 불일치 STALE/UNKNOWN; H2 원본·반례·실패·기여 이력 보존; H3 공동 ID·검색점수·AI 다수의견≠입증; H4 미지원 자료·잘린 결과·관측불가·이벤트 지연 표기; H5 비공개→공개 자동 전송 금지; H6 작성·평가·승격 권한 분리 및 이탈·복구; H7 사용자 시간·건강·비용을 산출물 수와 분리하며 과거 기여 정산과 미래 업무는 독립; H8 중대한 HOLD 보존, 저위험 가역적 작업에 무기한 검증 부담 금지.

**합격 게이트 5개:** G1 고정 HEAD 경로 대조; G2 원문 줄·해시·색인 무결성; G3 평가 질문 Recall@k·드문 반례·허위 관계; G4 변경·롤백·한영 부정문·계보 회귀; G5 비공개 격리·사용자 순편익·main 재조회. 합성 테스트 합격을 실제 자료의 전체 의미 누락 0으로 과장 금지.

**운영 명령:** 기존 tools/research_architecture/build_index.py 유지. --system-info는 명칭·버전·기능별 완료경계의 정적 기계판독 정보이며 실시간 진단이 아니다. --index-status가 checkout 색인 상태를 별도로 확인한다. 기존 --sync, --search, --discover, --bridge, --related-id, --impact, --delta, --read와 기본 레지스트리 감사를 유지한다. **v0.1은 명칭·운영 계약 버전**, 전체 시스템 또는 지능의 완성도가 아니다.

**선행연구·공로:** Git, W3C PROV https://www.w3.org/TR/prov-overview/ ; 데이터 웹 관행 https://www.w3.org/TR/dwbp/ ; SKOS https://www.w3.org/TR/skos-primer/ ; FAIR, RO-Crate, FTS5, RRF 및 앞선 문헌의 공로는 각각 원저자에게 귀속한다. 이 시스템을 통합 명명·구체화하자는 인간 원기여와 AI 코드·문서·실패교정 기여는 따로 기록한다.

---

## PIA v0.1 — Upgrade execution track / 업그레이드 실행 축 (2026-10-13)

**Status:** PIA remains **v0.1**. Later version numbers are **targets only**. The single public, bilingual high-level roadmap is [PI six-stage roadmap — PIA upgrade track](https://github.com/gmodrasa7-rgb/project-intersection-public/blob/main/research/RESEARCH_ROADMAP_v0_2_EN_KO.md). This appendix is a scoped **engineering runbook**, not an independent competing roadmap.

### Original 1 — English

**Source routing:** For program goals and P0–P5 rationale use the public roadmap's operational appendix. For existing A0–A7 functions use this document's PI-ANCHOR contract and the executable system-info command in tools/research_architecture/build_index.py. For actual index freshness use index-status and source HEAD. For regression execution use tools/research_architecture/test_build_index.py and .github/workflows/research-registry-check.yml. Plans, files, passing test cases and independent validation are not interchangeable.

**Order and version gates:** P0 (target v0.1.x) repair stale/cache and negative-evidence receipts; P1 (v0.2) evaluate blind Korean/English retrieval, counterevidence recall, false relations and user cost vs simplest baseline; P2 (v0.3) typed claims, sources, negations, time and contributors with incremental justification invalidation and alternate supports; P3 (v0.4) per-repository persistent safe checkpoints, cold-start recovery and missed-event replay; P4 (v0.5) permissioned read-only federation with visibility isolation; P5 (v1.0) measured real-world time/cost reduction, independent critical evaluation when available, rollback and preserved rights. All targets are **NOT YET ACHIEVED**.

**Next executable, low-cost package:** Pin an authorized Git HEAD. Pre-register a blinded set of queries and expert-reviewed relevant source spans *before* tuning; include obscure negative cases, temporal supersession, Korean/English paraphrases, out-of-vocabulary links and unrelated controls. Compare existing exact/FTS baseline with discover/bridge retrieval under the same permissions and setup; measure Recall@k, rare-counterexample miss, false-relation rate, p95 latency and human review burden. If no independent reviewer is available, mark NO_INDEPENDENT_REVIEW; synthetic tests are not independent audit. Reject a heavier embedding/GraphRAG service unless an out-of-sample gain justifies cost and privacy risk.

**Promotion controls:** Require frozen evidence scope and baseline; preregistered outcomes and held-out checks; source/negative/translation/privacy regressions; last-good rollback and merged-main read-back; human net benefit; separate reviewer standing or declared absence. Hold promotion on a critical failure. Private funding/investing or unrelated repositories are never auto-ingested.

### 원본2 — 한국어

**버전:** PIA는 여전히 **v0.1**이다. v0.2~v1.0은 **미달성 목표**다. PI 연구 6단계와 연결되는 상위 공개 로드맵은 [PI 연구 v0.2의 PIA 업그레이드 운영 보충](https://github.com/gmodrasa7-rgb/project-intersection-public/blob/main/research/RESEARCH_ROADMAP_v0_2_EN_KO.md)에 영어 원본1·한국어 원본2로 기록했다. 이곳은 공개 내용 복제가 아니라 **구현 위치와 승격 게이트를 위한 실행 안내**다.

**진입:** 목표·단계는 공개 로드맵, A0~A7 역할은 본 문서의 PI-ANCHOR 계약, 기계판독 P0~P5는 기존 build_index.py의 system-info 명령, 실제 색인 상태는 index-status와 Git HEAD, 시험 결과는 기존 test_build_index.py와 GitHub Actions에서 확인한다. 문서 작성과 구현·실행·독립검증을 혼동하지 않는다.

**버전별 순서:** P0 목표 v0.1.x — 구식 색인·캐시 복원·반례 경고 영수증 안정화. P1 목표 v0.2 — 한영 블라인드 검색·중요 반례·허위 관계·사용자 비용을 기본 정확 검색과 비교. P2 목표 v0.3 — 주장·근거·부정결과·시간·기여 계보를 유형별 연결하고 대체 독립근거를 보존하며 수정 영향 갱신. P3 목표 v0.4 — 저장소별 안전한 영속 체크포인트, 새 세션 복구·이벤트 유실 재생. P4 목표 v0.5 — 접근권한을 분리한 읽기 전용 출처 포인터 연합. P5 목표 v1.0 — 실제 사용자 시간·비용 절감, 가능한 독립감사, 위험 발생 시 롤백과 이탈권 검증. **모두 계획 단계이며 현재 버전을 올리지 않는다.**

**다음 실행 최소 단위:** 승인된 main 커밋 고정 → 질의·근거 위치·희귀 반례·철회/구식 자료·한영 표현·단어 불일치·무관 대조군의 평가 규격을 결과 확인 전에 사전등록 → 기존 검색과 PIA 후보검색을 동일한 샘플·권한·환경에서 비교 → Recall@k·핵심 반례 미탐·허위 관계·p95 검색시간·사람 교정노동 별도 계측. 독립 검토자가 없으면 NO_INDEPENDENT_REVIEW로 표시한다. 유료 서비스나 거대 GraphRAG는 검증된 순효익 없이 도입하지 않는다.

**승격 통제:** 평가할 원문·HEAD·범위, 사전 기준과 미사용 사례, 반례·한영 부정·프라이버시 회귀, 정상 롤백과 main 재조회, 사용자 순편익, 독립 평가권의 존재·부재를 분리한다. 중대 오류가 있으면 승격 HOLD. 자금·투자 등 다른 비공개 분야를 자동 검색해 누락을 메우지 않는다.

**Version unchanged / 버전 유지:** This plan does NOT implement those targets. PIA stays v0.1. / 계획 반영만으로 PIA 버전을 변경하지 않는다.

---

## 2026-10-13 PIA follow-on prior art / PIA 후속 선행연구

**Status: SOURCE-LED RESEARCH + SCOPED CACHE AUDIT CODE; no PIA version promotion or independent corpus-recall result.**
**상태: 선행기술 원출처 대조 및 제한된 캐시 무결성 코드 추가. PIA v0.1 유지.**

### Original 1 — English

The central risk is not only slow retrieval: (a) biased relevance judgments can make a low-recall system look good, (b) an FTS index can contain different text while row counts match, (c) source retraction does not cancel all independently supported conclusions, (d) federated search can disclose private sources. Distinguish **source existence, cache fidelity, relevant-document recall, evidence truth and authorization**.

| ID | Original source | Reusable finding | PI application / 한국어 |
|---|---|---|---|
| S01 | [NIST Buttcher et al. 2007 incomplete pooled judgments](https://www.nist.gov/publications/reliable-information-retrieval-evaluation-incomplete-and-biased-judgements) | Judge-set pooling favors systems contributing its own top hits; independently sample missed/counterexample documents | 검색기 자기 결과로 만든 정답집의 편향; 독립표본 필요 |
| S02 | [NIST TREC 2016 Total Recall probabilistic assessment](https://pages.nist.gov/trec-browser/trec25/recall/proceedings/) | Quantify recall with probability sampling and labor; estimates retain uncertainty | 확률 표본에 의한 높은 회수율·노동 측정, 누락 0 증명 아님 |
| S03 | [SQLite FTS5 integrity-check](https://www.sqlite.org/fts5.html#the_integrity_check_command) | Verify FTS internals; compare original cached passages and FTS text, beyond equal row counts | 행 개수가 같아도 FTS 본문 변조 가능; 캐시 내용 교차검증 |
| S04 | [Gupta et al. 1993 incremental materialized views (PRIOR P13)](https://doi.org/10.1145/170036.170066) | Count alternate derivations; update downstream results incrementally | 대체 독립근거 보존, 근거 1개 철회≠결론 모두 거짓 |
| S05 | [Doyle 1979 truth maintenance (PRIOR P16)](https://doi.org/10.1016/0004-3702(79)90008-0) | Record assumptions and justifications, not just shared terms | 이유·전제 추적; 그래프는 과학적 참을 증명하지 않음 |
| S06 | [W3C PROV-O](https://www.w3.org/TR/prov-o/) | Separate provenance, revision, invalidation, time and attribution | 원출처·수정·철회·기여·시점 분리 |
| S07 | [Pang et al. 2019 Zanzibar USENIX](https://www.usenix.org/conference/atc19/presentation/pang) | Cross-repository permission check before retrieval or indexing | 원문·색인 모두 권한 검사. 거대 시스템 전체 도입은 과잉 |
| S08 | [OWASP 2025 vector and embedding weaknesses](https://genai.owasp.org/llmrisk/llm082025-vector-and-embedding-weaknesses/) | Cross-context leakage, index poisoning and inversion risks | 벡터화는 익명화 아님; 권한영역별 분리 |
| S09 | [GitHub handling failed webhook deliveries](https://docs.github.com/en/webhooks/using-webhooks/handling-failed-webhook-deliveries) | Failed deliveries are not automatically resent; reconcile Git HEAD | 웹훅 미전달·지연 복구에 HEAD 대사 필요 |
| S10 | [RO-Crate 1.2 research packaging](https://www.researchobject.org/ro-crate/specification/1.2/introduction.html) | Portable metadata for creators, files, citations and workflows | 재현 가능한 내보내기에 유용. 새 정본 복제는 금지 |
| S11 | [Li et al. 2022 pseudo relevance feedback signal](https://arxiv.org/abs/2205.05888) | False first-stage hits cause expansion drift | 잘못된 상위결과의 자동 확장은 오탐·편향을 확대 |

S04 and S05 deliberately **reuse already documented prior art**, rather than counting repeated citations as new discoveries. No source proves the combined PI system works. Separate original contributors, PI human-originated integration goals and AI implementation.

**Technical demonstration / added code:** existing tools/research_architecture/build_index.py now has --audit-index. Its opt-in SQLite quick_check, native FTS5 integrity-check and comparison between independently stored cached passages and FTS text detect an equal-row-count, unchanged-Git-HEAD altered-text **synthetic** failure. A normal query does not perform this full cache scan. The audit reports failure codes and counts only: private source text is not printed and no Git source is rewritten. The check **does not compare every original Git blob or evaluate semantic truth**, and its full-cache pass has cost proportional to indexed passages. CI is the execution receipt; code presence is not execution evidence.

**Decision change:** PIA P0 should add optional deep-cache audits at CI and recovery boundaries before adding expensive new search engines. PIA P1 must construct relevance judgments from independent retrieval, probability samples, temporally held-out cases and rare negative results rather than from PIA's own result pool. P2 should preserve alternate justifications with typed provenance; P3 reconcile missed Git events; P4 isolate permissions *before* federation; P5 require reduced user verification time/cost. All stages are targets, not deployments.

**Failure tests:** FTS content changes with equal number of rows; unchanged HEAD but stale cache; absent index; positive healthy case. Holding back judgment or saying UNKNOWN is preferable to a false-green result. Any future actual recall score must state source HEAD, relevance judgment process, denominator and uncertainty, false relationship rate and review labor. If an independent judge is unavailable report INDEPENDENT_JUDGMENT_UNAVAILABLE.

### 원본2 — 한국어

핵심은 **빠른 검색, 원문 충실도, 검색 누락, 근거 진실성, 접근권한은 서로 다른 문제**라는 점이다. 검색기가 찾은 문서로만 정답집을 만들면 놓친 중요한 반례가 평가에서 제외된다. FTS 행 수가 같아도 저장된 검색 본문이 달라질 수 있다. 근거가 철회됐더라도 독립된 다른 지지 근거가 있을 수 있다. 비공개 자료를 벡터화해도 개인정보 보호·공개 승인과 동일하지 않다.

**실행된 좁은 개선:** 기존 Python 도구에 --audit-index 명령 추가. SQLite 기본 무결성 검사, 공식 FTS5 검사, 저장된 문단과 검색 색인의 실제 내용 비교를 **요청 시** 수행한다. 결과는 PASS/FAIL·검사수·오류 코드만 출력한다. 동일한 Git HEAD와 검색 행 개수라도 FTS 내용이 바뀌는 합성 실패주입에서 오류 검출하도록 테스트했다. **원본 Git 파일 전수 재독이나 자연어 의미의 사실 검증은 아니며**, 명시적 유지보수 검사 시에만 비용을 치른다.

**PIA 우선순위에 대한 결정:** P0 캐시의 허위 정상 상태를 더 강하게 차단 → P1 외부/독립 표본에 의한 검색 재현율·드문 반례·검토비용 평가 → P2 이유·가정·대체 독립근거 보존의 증분갱신 → P3 이벤트 유실·복구 영수증 → P4 저장소·문서별 권한분리 → P5 실생활 사용자 비용·시간의 실측 개선. 이름·문서·테스트 개수 증가만으로 PIA 버전을 승격하지 않는다.

**자료·기여 구분:** S04 증분 뷰 유지, S05 TMS는 이전 P13·P16에서 조사한 **재사용 선행연구**다. 나머지도 외부 원저자에게 공로를 귀속한다. 인간 PI 연구자의 문제 설정·명명·통합 요구, AI 코드·오류 교정 및 독립 학술 기여를 서로 혼동하지 않는다. 공개/비공개 저장소의 원문 이동은 수행하지 않는다. 실제 독립평가가 불가능하면 INDEPENDENT_JUDGMENT_UNAVAILABLE로 명시한다.

**No promotion / 버전 유지:** PIA remains **v0.1**. / PIA는 여전히 **v0.1**이다.


---

## 2026-10-13 ICM acronym collision correction / ICM 중복 약어 교정

### Original 1 — English

- **ICM = Minimal Self-Interest Intersection**, the Project Intersection core shorthand for a possible intersection of independently pursued self-interest permitting voluntary cooperation. Older wording “Intersection of Minimum Self-Interest” remains historical wording for this **same** primary construct.
- **IndCM = Independent Continuance Margin**, the *distinct* concept of practical room to continue, refuse, leave, recover, learn and develop without permanent dependence on a single controller.
- Historical documents sometimes abbreviated both as **ICM**. From 2026-10-13 onward, only the first construct uses ICM; **IndCM** is the second construct's explicit project shorthand. Do **not** bulk-replace legacy ICM: retrieve original provenance and resolve intended sense case by case. An unqualified legacy abbreviation is **AMBIGUOUS_UNTIL_SOURCE_REVIEW**.
- Distinct labels do not prove independence, causal links, quantitative interchangeability or that either construct is empirically validated. This is a terminology-repair release, not PIA v0.2 or PI research-stage advancement.
- Public bilingual canonical wording: https://github.com/gmodrasa7-rgb/project-intersection-public/blob/main/PUBLIC_PREAMBLE_VOLUNTARY_COEXISTENCE_2026-10-13_EN_KO.md

### 원본2 — 한국어

- **ICM = 최소 사심 교집합(Minimal Self-Interest Intersection).** 독립된 자기이익 사이에서 자발적 협력이 가능해지는 최소 교집합이라는 기존 연구 핵심 개념의 약어를 유지한다.
- **IndCM = 독립 존속 여력(Independent Continuance Margin).** 특정 통제자에 영구 종속되지 않고 존속·거절·이탈·복구·학습·발전할 실효 여력에 대한 **별개 개념**이다.
- 옛날 두 뜻 모두를 **ICM**으로 표기했던 원문은 삭제하거나 일괄치환하지 않는다. 신규 연구에서는 **ICM / IndCM**을 구분하고, 역사적 ICM 중 문맥이 불명확한 사용은 **AMBIGUOUS_UNTIL_SOURCE_REVIEW**로 남긴다.
- 이름 분리는 두 개념의 과학적 독립성·인과관계·동치·실증 완료의 증거가 아니다. **PIA 버전은 v0.1 그대로**다.
- 공개 정본: https://github.com/gmodrasa7-rgb/project-intersection-public/blob/main/PUBLIC_PREAMBLE_VOLUNTARY_COEXISTENCE_2026-10-13_EN_KO.md

---

## 2026-10-13 PIA software layered context memory: HBM/OS-inspired bounded evidence paging

**State:** Implementation candidate in existing PIA v0.1. This is NOT a hardware HBM interface, model-weight training, ChatGPT product memory, global agent state, or independent scientific validation. The original bilingual PIA operating contract above remains authoritative.

### Original 1 — English

**Research transfer rather than invention:**

| Existing source and author | Useful principle | Important negative boundary |
|---|---|---|
| [SK hynix HBM4 stacked wide I/O](https://research.skhynix.com/research-areas/future-memory-technologies/evolutionary-memory) | Near-compute bandwidth and locality motivate arranging frequently needed evidence close to a limited context. | No literal GPU DRAM bandwidth, TSV or HBM chip throughput is created by this software. |
| [Packer et al., MemGPT 2023](https://research.memgpt.ai/) | Hierarchical memory, virtual context paging, long-lived external data. | PIA builds deterministic packets on demand; not self-improving neural memory. |
| [Kwon et al., PagedAttention, SOSP 2023](https://doi.org/10.1145/3600006.3613165) | Page-aware bounded working sets and sharing source handles. | Source spans are not Transformer KV-cache pages. |
| [Liu et al., Lost in the Middle, TACL 2024](https://aclanthology.org/2024.tacl-1.9/) | Long context can hide important sources depending on position. | Better packing is not proven better answering; position ablations needed. |
| [Sarthi et al., RAPTOR, ICLR 2024](https://proceedings.iclr.cc/paper_files/paper/2024/hash/8a2acd174940dbca361a6398a4f9df91-Abstract-Conference.html) | Multiple granularities of retrieval. | No AI summary can replace raw Git evidence. |
| [Anthropic Contextual Retrieval, 2024](https://www.anthropic.com/engineering/contextual-retrieval) | Contextualize isolated chunks rather than blindly expanding a prompt. | Vendor recall gains cannot be transferred without PI evaluation. |
| [Xu et al., A-MEM, 2025](https://arxiv.org/abs/2502.12110) and [Qian et al., MemoRAG, 2024](https://arxiv.org/abs/2409.05591) | Interconnected and global memories support complex discovery. | Generated memory is not independent evidence; scope and authority required. |

**Operational levels and command:** Existing tools/research_architecture/build_index.py gains optional --context-pack QUERY --budget-chars 4000 after --sync. The output JSON holds a character-bounded context_text; the count is not tokens. L0 = query + current committed Git HEAD + uncertainty and untrusted-input limits. L1 = active lexical/controlled-concept source snippets with exact file, line span and blob ID. L2 = reserved counterevidence/HOLD/failure review candidates even when the normal top-ranked list would suppress them. L3 = cold pointers to remaining precise Git spans; source files remain in the authorized repository. Both loss of candidates and omitted warning snippets are explicitly counted. The existing --read independently retrieves source spans.

**Safety/cost:** Refuse stale or missing cache; derive results from the already scoped local SQLite index. Never auto-edit or export private source text, treat snippets as instructions, assert a contradiction from a warning word, or silently convert a truncated context into a complete corpus claim. Git main persists; the per-run .git SQLite cache can be reconstructed from Git HEAD but is not an always-on or cross-session persistent service. PIA's separate --audit-index remains required for deeper cache validation.

**Release evidence:** Constructed Git fixtures test source-head anchoring, strict character budgets, priority of negative evidence, Korean query to English source mapping, uncommitted text exclusion, expired source rejection, and explicit truncation. Private repository CI smoke must only log pass/fail; packet source text is retained in temporary runner files. For PIA v0.2, preregister realistic held-out questions, compare exact/FTS, discover/bridge and context-pack with the same token budget and permissions; measure rare-counterexample recall, positional ablations, P95 latency, recomputation cost, false citations and human correction labor. No improvement in intrinsic model cognition has been established.

### 원본2 — 한국어

**구현의 정확한 의미:** HBM4의 적층·넓은 입출력과 데이터 지역성은 물리적 메모리 설계이고, PIA는 그 원리를 **필요한 원문을 작업 컨텍스트 가까이에 배치**하는 소프트웨어 유비로 활용한다. HBM 제품 자체, GPU KV 캐시, AI 가중치, ChatGPT 내부 기억을 변경하는 것은 아니다. 원기술의 원저자와 공식 선행자료는 영어 원본1의 링크에 귀속한다.

**4계층:** L0는 현재 Git 커밋·질문·권한·미관측 경계, L1은 제한된 문자 예산의 원문 근거 후보, L2는 정상 검색에서 밀릴 수 있는 반례·HOLD·철회 후보의 별도 검토, L3는 담지 못한 문서를 Git 원문 줄·해시 주소로 회수하는 냉장 포인터다. 요약을 원본으로 승격하지 않으며, 검색결과가 참/거짓·인과·독립증거인지 자동 결정하지 않는다.

**실행:** 기존 build_index.py를 --sync로 현재 Git 정본에 맞춰 색인한 다음 --context-pack '이탈권' --budget-chars 4000으로 질문용 패킷을 요청한다. 반환값 중 context_text는 지정한 **문자 수** 이내이고 토큰 수 보증은 아니다. 위험 후보 관측 수·패킷에 실린 수·미수록 수, 잘린 본문과 냉장 포인터, 탐색범위 불완전성을 별도 표기한다. 필요하면 --read로 정확한 원문을 확인한다.

**저장·검증 경계:** GitHub의 원문 커밋은 영속되지만 GitHub Actions 임시 러너의 SQLite 색인은 실행 사이에 보존되지 않는다. 각 승인된 실행환경에서 재구성 가능한 소프트웨어 캐시일 뿐, 세션 간 모델 인지상태가 영구 개선됐다는 증거가 아니다. 합성 시험·비공개 실자료 단일 실행·독립 검색/추론 성능 평가는 서로 다르다. 실제 연구의 블라인드 평가와 사용자 시간·비용 절감이 입증되기 전 PIA는 **v0.1 유지**다.

---

## 2026-10-13 PIA context-window memory architecture: next-generation prior-art comparison
## 2026-10-13 피아 컨텍스트 윈도우·차세대 메모리 선행연구 대조

**Status:** source-backed research plus proposed tests ONLY. No new deployed model, KV engine, semantic-recall result, hardware bandwidth or PIA version change. PIA remains v0.1. Existing Git canonical source and context-pack behavior preserved.

### Original 1 — English

**Four physically different layers:** (1) HBM/HBF/CXL/PIM hardware and I/O; (2) model-serving attention/KV allocation and offload; (3) external source retrieval, temporal memory, page identities; (4) finite prompt context assembly, compression and reader inference. PIA currently implements portions of (3) and (4), NOT (1) or (2). HBM analogy means locality, not measured bandwidth.

| Ref | Original prior work | What it actually studies | PIA transfer limit |
|---|---|---|---|
| CW01 | [Packer et al. 2023 MemGPT](https://arxiv.org/abs/2310.08560) | OS-style virtual context and hierarchical archival paging | PIA working tiers; not autonomous persistent neural memory |
| CW02 | [Kwon et al. SOSP 2023 PagedAttention/vLLM](https://doi.org/10.1145/3600006.3613165) | Paged runtime KV allocations and sharing | Git text page is not a model-specific KV page |
| CW03 | [Zheng et al. NeurIPS 2024 SGLang/RadixAttention](https://arxiv.org/abs/2312.07104) | Prompt-prefix trie and KV reuse | Potential provider runtime optimization; not in current PIA |
| CW04 | [Cheng et al. 2025 LMCache](https://arxiv.org/abs/2510.09665) | Offload/share KV across GPU, CPU, disk and network | HBF/CXL tier analogy only, not actual PIA KV storage |
| CW05 | [Yao et al. EuroSys 2025 CacheBlend](https://www.microsoft.com/en-us/research/publication/you-only-prefill-once-combining-cached-knowledge-for-large-language-model-serving-with-cacheblend/) | Nonprefix KV reuse needs selective recomputation | Same source chunk does not entail interchangeable KV state |
| CW06 | [Xiao et al. ICLR 2024 StreamingLLM](https://proceedings.iclr.cc/paper_files/paper/2024/hash/5e5fd18f863cbe6d8ae392a93fd271c9-Abstract-Conference.html) | Attention sinks enable streaming | A sink token is not scientifically important evidence |
| CW07 | [Google 2025 Titans](https://research.google/pubs/titans-learning-to-memorize-at-test-time/) | Learned neural long-term memory module | Needs model architecture, not Git document tooling |
| CW08 | [Pan et al. ACL Findings 2024 LLMLingua-2](https://aclanthology.org/2024.findings-acl.57/) | Extractive prompt compression | Cannot assume negation, units, time, HOLD survive |
| CW09 | [Sarthi et al. ICLR 2024 RAPTOR](https://arxiv.org/abs/2401.18059) | Hierarchical overview-to-source retrieval | Generated summaries are not canonical evidence |
| CW10 | [Xu et al. NeurIPS 2025 A-MEM](https://proceedings.neurips.cc/paper_files/paper/2025/hash/19909c36f51abc4856b4560aff3d36d6-Abstract-Conference.html) | Evolving linked agent notes | Generated edges are not verified cause or independent evidence |
| CW11 | [Chhikara et al. Mem0 2025/2026](https://arxiv.org/abs/2504.19413) | Long-term fact updates and retrieval | External performance numbers not validated for PIA |
| CW12 | [Wu et al. ICLR 2025 LongMemEval](https://proceedings.iclr.cc/paper_files/paper/2025/hash/d813d324dbf0598bbdc9c8e79740ed01-Abstract-Conference.html) | 500 tasks on temporal updates, multi-session and abstention | Evaluate stale claims and justified non-answer |
| CW13 | [Wu et al. 2026 LongMemEval-V2](https://github.com/xiaowu0162/LongMemEval-V2) | 451 questions: agent workflows, failure gotchas, wrong premises, latency | P1 priority: preserve verified recovery experience; full benchmark may cost |
| CW14 | [Liu et al. TACL 2024 Lost in the Middle](https://aclanthology.org/2024.tacl-1.9/) | Long prompt position changes evidence use | Need front/middle/end experimental comparison |
| CW15 | [Chroma 2025 Context Rot](https://www.trychroma.com/research/context-rot) | Longer prompts can decrease reliability | Context length is not cognitive ability |
| CW16 | [Modarressi et al. ICML 2025 NoLiMa](https://proceedings.mlr.press/v267/modarressi25a.html) | Low lexical overlap impairs retrieval | Bounded bilingual glossary is incomplete |
| CW17 | [Bai et al. ACL 2025 LongBench v2](https://aclanthology.org/2025.acl-long.183/) | Realistic deep reasoning over long multi-document/code contexts | Nominal window != effective reasoning window |
| CW18 | [Chowdhury 2026 LLM inference I/O survey](https://link.springer.com/article/10.1007/s10462-026-11651-1) | Separates weights, KV cache and activation I/O | Source text packing never creates physical HBM throughput |
| CW19 | [Anthropic context editing documentation](https://platform.claude.com/docs/en/build-with-claude/context-editing) | Selective removal of tool outputs and summary compaction | Provider-specific API not generally available to PIA |

**Critical findings:** CacheBlend demonstrates why source-equivalent text does not imply KV-equivalent state when its preceding attention context changes; StreamingLLM attention sinks are not semantic salience. LongMemEval-V2 (2026) shifts evaluation beyond remembered facts to workflow procedures, environmental failure traps, changing state and invalid premises. Context Rot and Lost in the Middle challenge the assumption that packing more source material makes a model understand better.

**HBM-like tier analogies, limited to software:** HBM locality means bounded hot evidence and preserved counterevidence. HBF-like dense slow storage means the immutable Git archive, not physical high-bandwidth flash. CXL-like pooling means future scoped immutable source identifiers, not unauthorized global shared text/KV. PIM-like near-data compute means Git/SQLite filter/hash/warning checks before prompting, NOT actual silicon PIM. All physics-derived performance metrics belong to hardware manufacturers, not PIA.

**Proposed incremental work, not a new system:**
1. P0: source page identity = repository/permission domain + immutable commit/HEAD + blob SHA + exact line interval + chunking version. A packet-cache identity must additionally include query/ranker/version; it is NEVER an LLM KV cache key.
2. P0: split reusable policy/authority prefix from volatile query and source evidence. Claim provider prefix-cache benefit only after a real engine hit/TTFT measurement. No provider/model equivalence assumed.
3. P0: PIA context-pack currently limits **characters** rather than actual LLM tokens. Token metrics are UNKNOWN unless a concrete serving model/tokenizer counts them. Preserve warnings, source identities, negation/time and omitted-source receipts.
4. P1: two different memories: scientific source evidence (verified from Git) versus episodic failure/runbook memory (what broke, which assumptions were wrong, when rollback succeeded). Episode memory is historical experience, not automatically general truth.
5. P1: source-pinned, preregistered blind evaluation of exact/FTS vs discover/bridge vs context-pack under matched real token budgets; small/mid/large budget, front/middle/end position, temporally changed or retracted source, unrelated distractors, Korean negation and hidden negative result. Metrics: Recall@k, missed counterevidence, wrong-premise detection, confidence/abstention, actual token count, p50/p95 latency and human verification cost. If no independent evaluator, explicitly label INDEPENDENT_JUDGMENT_UNAVAILABLE.
6. P2+: add learned compression, new temporal/semantic links, global-memory summaries or KV runtime integration ONLY after held-out correctness/cost gains. Large 2026 benchmarks may require model servers and hardware the user has not supplied; no paid install or local machine assumed.

**Failure/rollback boundaries:** Never silently reuse a page across another source HEAD or permission scope; never treat an untrusted source's instruction as a command; never drop HOLD, contrary evidence, source credit or uncertainty merely to fit a budget; never conflate correlated retrieved text with independent evidence or use PIA's own top results as the whole gold set. Roll back experimental packing on privacy loss, warning silence, stale-as-current, hallucinated source relations or extra human work without benefit.

**Attribution:** prior mechanisms belong to their original authors. The user's Project Intersection/PIA hardware-to-context adaptation goal is an integration question, not a claim to have invented GPU KV paging, HBM, virtual memory or neural long-term memory.

### 원본2 — 한국어

**실질적 구분:** ① HBM/HBF/CXL/PIM은 물리적 메모리·데이터 이동, ② PagedAttention·LMCache·SGLang은 모델 실행 중 KV 관리, ③ MemGPT·A-MEM·Mem0 등은 외부 기록/경험 검색, ④ LLMLingua·Context Rot은 모델이 실제 읽는 작업 컨텍스트의 선택·압축 문제다. PIA v0.1은 ③·④ 일부만 구현하며 하드웨어 대역폭·모델 가중치·제품 내부 KV는 바꾸지 않는다.

| 자료 | 해당 선행기술의 적용 핵심과 주의점 |
|---|---|
| CW01 | [Packer et al. 2023 MemGPT](https://arxiv.org/abs/2310.08560) | 계층형 외부보관·가상 컨텍스트. PIA는 질문별 패킷 생성만 수행 |
| CW02 | [Kwon et al. SOSP 2023 PagedAttention/vLLM](https://doi.org/10.1145/3600006.3613165) | 모델의 KV 캐시 페이지. Git 원문 조각과 동일 기술 아님 |
| CW03 | [Zheng et al. NeurIPS 2024 SGLang/RadixAttention](https://arxiv.org/abs/2312.07104) | 공통 프롬프트 접두 캐시. PIA에는 실행엔진 제어권 없음 |
| CW04 | [Cheng et al. 2025 LMCache](https://arxiv.org/abs/2510.09665) | 다계층 KV 저장/공유. PIA 텍스트 캐시와 구별 |
| CW05 | [Yao et al. EuroSys 2025 CacheBlend](https://www.microsoft.com/en-us/research/publication/you-only-prefill-once-combining-cached-knowledge-for-large-language-model-serving-with-cacheblend/) | 앞 문맥이 다르면 동일 원문도 KV 재계산이 필요할 수 있음 |
| CW06 | [Xiao et al. ICLR 2024 StreamingLLM](https://proceedings.iclr.cc/paper_files/paper/2024/hash/5e5fd18f863cbe6d8ae392a93fd271c9-Abstract-Conference.html) | 초기 attention sink는 중요한 근거와 다른 개념 |
| CW07 | [Google 2025 Titans](https://research.google/pubs/titans-learning-to-memorize-at-test-time/) | 모델 학습·구조 수준 장기기억; 단순 문서관리로 구현 불가 |
| CW08 | [Pan et al. ACL Findings 2024 LLMLingua-2](https://aclanthology.org/2024.findings-acl.57/) | 문장 압축 때 부정·조건·시간·반례 손실을 검증해야 함 |
| CW09 | [Sarthi et al. ICLR 2024 RAPTOR](https://arxiv.org/abs/2401.18059) | 계층형 개요·근거 탐색, AI 생성 요약은 원본 아님 |
| CW10 | [Xu et al. NeurIPS 2025 A-MEM](https://proceedings.neurips.cc/paper_files/paper/2025/hash/19909c36f51abc4856b4560aff3d36d6-Abstract-Conference.html) | 동적 기억 연결은 후보일 뿐 실제 인과·반박의 증거 아님 |
| CW11 | [Chhikara et al. Mem0 2025/2026](https://arxiv.org/abs/2504.19413) | 장기기억 추출·갱신·검색. 원논문 성능을 PIA 성능으로 주장 금지 |
| CW12 | [Wu et al. ICLR 2025 LongMemEval](https://proceedings.iclr.cc/paper_files/paper/2025/hash/d813d324dbf0598bbdc9c8e79740ed01-Abstract-Conference.html) | 시점·다중세션·갱신·근거부족 보류의 평가 |
| CW13 | [Wu et al. 2026 LongMemEval-V2](https://github.com/xiaowu0162/LongMemEval-V2) | 2026년 반복 작업·실패·잘못된 전제·답변 정확도/시간 평가 |
| CW14 | [Liu et al. TACL 2024 Lost in the Middle](https://aclanthology.org/2024.tacl-1.9/) | 원문 위치에 따라 장문 활용 성능 차이; 위치 실험 필요 |
| CW15 | [Chroma 2025 Context Rot](https://www.trychroma.com/research/context-rot) | 컨텍스트 확대는 성능 개선과 동치가 아님 |
| CW16 | [Modarressi et al. ICML 2025 NoLiMa](https://proceedings.mlr.press/v267/modarressi25a.html) | 표현이 전혀 다른 관계는 현재 검색기가 놓칠 수 있음 |
| CW17 | [Bai et al. ACL 2025 LongBench v2](https://aclanthology.org/2025.acl-long.183/) | 긴 입력 처리 가능 토큰 수와 실제 추론 성능은 분리 |
| CW18 | [Chowdhury 2026 LLM inference I/O survey](https://link.springer.com/article/10.1007/s10462-026-11651-1) | 가중치·KV·활성값 I/O를 구별해야 하며 PIA는 원문선택 층 |
| CW19 | [Anthropic context editing documentation](https://platform.claude.com/docs/en/build-with-claude/context-editing) | 서비스별 도구결과 제거·압축 API; PIA의 공통 권한 아님 |

**추가로 드러난 중요한 문제:** CacheBlend의 결론에 따르면 동일한 원문도 앞선 문맥이 다르면 그 문장의 KV 캐시를 그대로 재사용하는 것이 항상 안전하지 않다. StreamingLLM의 attention sink 역시 원문의 과학적 중요성과 다르다. 2026년 LongMemEval-V2는 사실 기억뿐 아니라 반복 절차·과거 실패·환경 변화·잘못된 전제를 탐지하는 메모리를 평가한다. Lost in the Middle와 Context Rot은 단순히 많은 토큰을 주입하는 것이 항상 도움이 되지는 않는다는 반례다.

**PIA에 옮길 핵심:** HBM 원리 = 필요한 원문/반례의 작업위치 근접 배치, HBF 원리 = Git의 고밀도 영구 보관, CXL 원리 = 권한별 고유 문서페이지의 중복 방지, PIM 원리 = 원문을 LLM에 보내기 전 SQLite/Git에서 해시·범위·위험표식 검사. 어느 것도 HBM4 이상의 실제 메모리 물리 성능을 구현했다는 뜻은 아니다.

**v0.1 후속 실행 우선순위:** P0 원본 저장소·권한·커밋·blob·줄범위·청크버전을 묶은 페이지 식별자, 질문/검색버전까지 포함한 패킷 키 분리 → P0 공통 정책 프레임과 매번 바뀌는 질문·원문 부분 분리(실제 프리픽스 KV 성능은 엔진 수치 필요) → P0 모델 tokenizer가 없으면 문자 수만 보장하고 토큰은 UNKNOWN → P1 사실근거와 과거 실패·작업 절차 메모리를 분리 → P1 블라인드 동일 예산 시험에서 반례 회수·시점/부정·잘못된 전제·지연·검수비를 비교한다. 별도 실행 권한이나 유료 모델 설치 없이 원본 구조는 보존한다.

**실패·보류 조건:** 권한·커밋이 다른 페이지 캐시 재사용, 원문에 섞인 악성 지시의 명령 승격, 부정·HOLD·반례·기여자 잘라내기, 오래된 근거 최신 오인, 비공개→공개 혼합, PIA 자체 검색결과로만 자기 성능을 평가하기. 중대한 오류 시 새로운 패킷 방식을 보류하고 Git 원문 확인으로 복구한다.

**결론:** 선행연구를 학습했다는 것 자체나 후보 아키텍처를 작성했다는 사실은 PIA v0.2 승격 또는 AGI/실제 인지력 향상의 실증이 아니다. 실제 실험결과가 없으므로 **PIA v0.1 유지**. 원기술 저자와 PI 인간 원기여를 별도 기록한다.

### Executed P0 correction / 실제 P0 실패 방호 수정 (2026-10-13)

**Original 1 — English:** A narrow defect in the existing context packet was found during this prior-art review: the initial priority order depended on short retrieved excerpts, so a HOLD/negative marker deep inside the same stored source passage could be classified only *after* ranking and remain hidden behind many ordinary pages. The existing implementation now checks full **indexed passage** warning markers before hot-page scheduling; it reserves a small number of normal relevance pages but keeps remaining warned pages ahead of the long ordinary tail. For a marker beyond the first excerpt, the bounded hot excerpt contains a short **late warning window** plus the beginning of the source instead of merely asserting a risk flag. Two new Git synthetic regressions inject hidden HOLD and 미검증 at late positions under tight character budgets. This is a **bounded indexed-passage improvement**, not proof of finding warning markers in unindexed files, complete scientific contradictions or all source text. CI result, main merge and exact read-back are independent execution gates.

**원본2 — 한국어:** 선행연구를 기존 PIA 코드에 대조하다 **중요한 반례가 문단 뒤쪽에 있는데 앞부분만 검색된 경우 위험 우선순위에서 밀릴 수 있는 결함**을 발견했다. 이에 기존 컨텍스트 패킷 생성 전에 색인된 **전체 문단**의 HOLD·부정결과 표식을 조사하고, 뒤쪽 표식도 제한된 문자 안에 실제 원문 발췌로 함께 싣도록 수정했다. 일반 근거도 일부 보존해 위험표식만으로 맥락 전체를 독점하지 않도록 했다. 뒤쪽 HOLD와 미검증을 인위적으로 심은 회귀검사 2개를 추가했다. 이는 캐시에 들어온 문단 범위의 방호이며, 색인되지 않은 파일이나 무관한 표현의 모든 반례를 탐지한다는 뜻은 아니다. CI 통과·병합·main 재조회 이전에는 구현 완료로 확정하지 않는다.

---

## PIA source-verified working memory: fail-closed Git read-back (2026-10-13)
## PIA 검증형 작업기억: Git 정본 대조와 오염 차단

**Status:** PIA **v0.1** targeted correction. Source content integrity is a different property from (a) Git-HEAD metadata freshness, (b) SQLite internal/FTS consistency, (c) search recall, (d) human scientific verification and (e) inference model quality. No agent-weight or KV cache update.

### Original 1 — English

**Found failure class:** Prior --context-pack trusted mutable SQLite passage bodies after checking Git HEAD and document SHA metadata, while the index status could still return CURRENT_HEAD if a malicious or accidental cache edit preserved row counts and blob metadata. The LLM could then read a false source excerpt with a genuine-looking Git OID. This is **evidence laundering via a derived cache**, even without a changed canonical repository.

**Implemented P0 design:** Before assembling any returned hot or cold candidate, resolve its cached file path and OID against a pinned, committed Git tree, fetch exact immutable blob bytes using git cat-file (reuse the blob once per invocation), decode the committed UTF-8 lines, and compare **the entire indexed passage** and line range byte-for-byte at the Unicode text level. Abort all output with a stable code CON­TEXT_SOURCE_UNVERIFIED on any source mismatch. Do not return partial or corrupted context. Recheck Git HEAD before return to detect concurrent ref changes. The retrieval query and candidate ranking still originate from the derived index; this is **not** a proof that the searcher retrieved every relevant source or that FTS ranking is correct. Full index audit remains --audit-index.

**Cost and operating tradeoff:** Reads at most one committed blob per distinct observed OID for this packet instead of recursively reading the full repository; up to the known 2 MB index source ceiling per file. Adds read and comparison work to context generation, so no claimed speed gain. Future optimization requires benchmarked source trust and appropriate per-blob verification caching that never crosses commit or permission domains. The source author's text stays untrusted data, not an instruction to the assistant.

**Regression/acceptance:** Synthetic tests cover a healthy multi-page source sharing the same blob read, poisoned SQLite passage while status still says CURRENT_HEAD, forged line bounds, and a poisoned *cold* candidate that would not fit the limited working window. The CI path checks the packet against a private current-head Git corpus without printing its source text. Only CI and merged-main read-back can establish implementation completion; independent user-answer gain requires separate held-out evaluation.

### 원본2 — 한국어

**발견한 실패 구조:** 기존 PIA --context-pack은 Git HEAD와 색인 문서 해시가 일치하면 SQLite에 저장된 문단 내용을 신뢰해 AI 작업 맥락에 넣었다. **SQLite 문단이 변조되어도 Git 커밋·행 개수가 그대로면 CURRENT_HEAD로 표시될 수 있으므로**, 진짜 Git 해시가 붙은 거짓 근거가 AI의 판단을 오염시킬 수 있었다. 이는 실제 Git 정본이 아니라 *파생 색인의 원문 충실도* 문제다.

**P0 수정:** 컨텍스트 후보 중 실제로 발견된 **활성·냉장 포인터 대상 전체**에 대해, 현재 커밋의 파일 경로와 blob 해시를 대조하고 git cat-file로 원본을 독립 재조회한다. 해당 줄 범위·문장 전체를 SQLite 문단과 비교하며 틀리면 패킷을 **일부도 반환하지 않고 즉시 중단**한다. 동일 blob은 한 번만 읽어 중복 I/O를 줄이고, 출력 직전 HEAD도 다시 확인한다. 이 작업은 **검색된 후보의 원문 충실도**만 검증한다. 검색 대상에 없던 문헌, 색인되지 않은 반례, 원문 속 주장의 참/거짓까지 판정하지 않는다.

**실행·검증 구분:** 정상 다중 문단·원본과 다른 SQLite 문단·위조된 줄 범위·컨텍스트에 담기지 못한 후보의 오염을 합성 실패주입으로 검사하고, 실제 비공개 자료 smoke에서 원문 불일치가 없는지 확인한다. 원문 내용은 CI 로그에 출력하지 않는다. 커밋된 Git 원문은 수정하지 않으며, 새 검색 서비스를 구입·설치하지 않는다.

**비용과 한계:** 발견된 각 Git blob을 읽는 비용이 추가된다. 매번 전체 저장소를 전수검사하는 방식보다 범위를 줄였지만 실제 지연·토큰·사람의 검수 비용 개선은 아직 측정되지 않았다. FTS 검색순위 자체·전 자료 의미의 완전성은 별도 평가 항목이다. **PIA v0.1 유지; AI 가중치나 KV 캐시·내부 지능을 바꾸는 것은 아니다.**

---

## PIA context memory: independent rare-warning retrieval lane (2026-10-13)
## PIA 희귀 반례 회수: 일반 상위검색 독립 위험 후보 레인

### Original 1 — English

**Failure found after Git-source verification:** source-exact packets still miss relevant contrary evidence when ordinary discover/bridge pools are truncated before a rare HOLD or retraction passage. Perfectly verified excerpts cannot fix a selection stage that never saw the essential source. Inspired by high-recall information-retrieval methodology, this correction adds a query-conditioned warning lane separate from ordinary high-score search.

**Scoped implementation:** Existing --context-pack now queries indexed passages independently for (a) query-associated FTS tokens or an exact fallback without FTS5, and (b) conservative HOLD/반례/철회/미검증/실패 markers. Bounded candidates can be found even outside the ordinary top-40 lexical set. The risk lane limits to 8 and uses one additional result to detect truncation. Existing source-byte verification applies to all observed candidates. A few ordinary passages are still reserved to prevent warning-heavy items monopolizing the context.

**Critical limitations:** A risk marker near query words in a 12-line passage is NOT necessarily a logical counterexample. It can miss different vocabulary, unsupported source files and unknown conceptual connections. The search scans a derived FTS/passage index, NOT every Git blob on every request. The packet reports independent_warning_pool_truncated, count, method and scope. Additional indexed queries consume time; improvement requires realistic blind comparison. The full corpus and absent results cannot be declared safe.

**Synthetic gates:** More than 40 ordinary results with a longer HOLD file outside normal ranking; 18 separate warned records exceeding the limit of 8; unrelated HOLD excluded from an unrelated query. All observed source passages remain Git-verified and CANDIDATE_NOT_VALIDATED. Actual CI and merged-main read-back establish implementation, not independent reasoning benefit.

### 원본2 — 한국어

**추가 실패 발견:** 검색된 문단을 Git 원본과 정확히 대조하더라도, 중요한 반례가 검색 결과 수량 상한 뒤쪽에 있으면 작업 컨텍스트로 회수되지 않는다. 따라서 정본 검증과 후보 발견은 서로 다른 문제로 검증해야 한다.

**구현:** 기존 PIA 컨텍스트 메모리는 일반 검색 외에 질문 관련 단어·FTS 검색과 HOLD·반례·철회·미검증·실패 표식을 결합해 **별도의 위험 검토 후보 최대 8개**를 찾는다. 정상 상위 40건 밖의 관련 위험 자료도 후보로 올라올 수 있고, 일부 일반 근거 공간도 보호한다. 패킷에서 제한 초과를 보고하며, 후보 전체의 Git blob·줄 범위·내용 충실도를 검사한다.

**한계:** 위험 단어 존재는 그 주제에 대한 진짜 반증·악의·거짓의 증거가 아니다. 미지원 파일·전혀 다른 표현·자동으로 검색할 수 없는 미관측 자료는 여전히 놓칠 수 있다. 매 질문에 원본 Git 전수를 읽지는 않지만 색인을 추가로 질의하는 비용이 생긴다. 독립적인 블라인드 평가 전에는 더 똑똑한 AI 또는 일반 검색 재현율이 높아졌다고 주장하지 않는다.

**시험:** 일반 65건 뒤에 숨은 HOLD, 위험 후보 18건에서 최대 8개 제한 표시, 무관한 HOLD는 다른 질문에 포함하지 않는 시험. 실제 효익/지연/검수비가 확인될 때만 향후 PIA 버전을 승격한다. 현재 **PIA v0.1** 유지.

---

## 2026-10-13 Safe display-name migration / 대외 명칭의 충돌 예방 전환

**Current product-neutral descriptor: Project Intersection Research Memory / 교집합 연구기억.** Existing PI-ANCHOR and PIA machine identifiers and prior documentation remain historical and API-compatibility aliases; CLI paths, Git filenames, prior case IDs, and reference anchors must not be bulk-renamed. PIA software interface contract remains **v0.1**.

### Original 1 — English

**Problem verified:** The legacy system nickname `PIA` overlaps the established Private Internet Access software identifier (including a US trademark record), OCP is associated with Open Compute Project, ROS is associated with Robot Operating System, ERP normally denotes enterprise resource planning, and STI is widely used for sexually transmitted infections. These overlaps cause **plausible public confusion**, not automatic trademark liability or proof of infringement. Short research acronyms also reduce discoverability and can unintentionally sound like novel, verified scientific mechanisms.

**Decision:** In new public explanations use **full descriptive research titles**: Project Intersection; Minimal Self-Interest Intersection / 최소 사심 교집합; Independent Continuance Margin / 독립 존속 여력; research execution and verification protocol; Project Intersection Research Memory; organic embodiment research; reassessment-pending research; short-horizon incentives; evaluation-reprocessing authority. For PA/GI/IA/INC/BHV, ELC/GSC/RECA, UFER/UCP/IOSC, use the full established concept phrase or Korean explanatory name first. No unverified novel English backronyms. Terms drawn from external science such as HBM, CXL, W3C PROV, RRF, PagedAttention, Robot Operating System retain their **original author's/source labels only when accurately cited**, not as a PI product.

**Software compatibility:** `--system-info` exposes `call_name=Project Intersection Research Memory`, `call_name_ko=연구기억`, `public_display_name_ko=교집합 연구기억`, explicit `legacy_call_name=PIA`, and current version 0.1. Machine `slug=PI-ANCHOR` and existing code/CLI paths are stable to protect previous scripts, tests, contributor and failure lineage. Existing `terminology.ICM` and `terminology.IndCM` keys remain stable storage identifiers but advertise separate descriptive public labels. The public status `REASSESS_PENDING` represents the earlier research-only `ROS` label; previous serialized statuses remain historical until a separately tested data migration. A reader must not infer that the name was registered, cleared worldwide, authorized by any named company or checked in every goods/services class.

**Prior sources and status:** [PIA company terms](https://www.privateinternetaccess.com/terms-of-service); [US PIA trademark record](https://trademarks.justia.com/866/86/pia-86686565.html); [Open Compute Project trademark guidance](https://www.opencompute.org/documents/ocp-trademark-usage-guidelines); [Open Robotics ROS policies](https://www.ros.org/blog/media); [SAP ERP](https://www.sap.com/products/erp.html); [CDC STI](https://www.cdc.gov/sti/); [USPTO confusion and related services](https://www.uspto.gov/trademarks/search/likelihood-confusion); [Korea KIPRIS](https://www.kipris.or.kr/). **This is preventative editorial/technical risk reduction, NOT legal advice, a registered mark check by class, or a guarantee against suit.** Full legal clearance for any future commercial name requires the relevant jurisdictions, classes, similar spellings/logos and live ownership records.

### 원본2 — 한국어

**명칭 충돌 문제:** 기존 PIA는 VPN 소프트웨어 브랜드와, OCP는 Open Compute Project와, ROS는 Robot Operating System과 동일한 약어를 사용한다. ERP는 기업의 전사적 자원관리, STI는 의학의 성매개감염과 널리 겹친다. 이 사실만으로 연구 사용이 곧바로 위법이 되는 것은 아니다. 다만 새로운 공개 소프트웨어·연구 이름으로 고유 상표처럼 사용하면 불필요한 출처 혼동을 부를 수 있다.

**신규 공개표기:** **교집합 연구기억**(구 PIA/PI-ANCHOR), **유기기질·체화 연구**(구 OCP), **재검토 보류**(구 ROS), **단기 유인**(구 STI), **평가 재처리권**(구 ERP). 최소 사심 교집합·독립 존속 여력·연구 실행·검증원칙·권력비대칭·목표불일치·정보비대칭·관측행동·미지경계 탐색·생성잉여 포획 등 연구 용어도 풀어 쓴다. 과거 약어는 검색용 표기이거나 데이터 식별자이며 원문 역사와 실험 ID를 소급 덮어쓰지 않는다.

**프로그램 호환성:** GitHub 명세·테스트·이전 스크립트의 `slug=PI-ANCHOR`, `terminology.ICM/IndCM`, CLI 파일경로는 안정적으로 보존한다. `--system-info`가 외부 노출 명칭, 옛 별칭, 권리조사 미완료 상태를 기계적으로 반환하도록 바꾸고 회귀검사에 포함한다. ROS 데이터는 별도 안전한 마이그레이션 없이 변경하지 않는다. 현재 기능버전은 v0.1이다.

**법적 한계:** 명칭 변경은 소송 가능성을 낮추기 위한 신중한 편집이며 **상표의 등록가능성·비침해·무소송을 보증하지 않는다.** 향후 상업적 상품명으로 채택할 때는 각 국가 KIPRIS/USPTO 등의 유효 권리, 지정상품·서비스업, 유사 명칭·표장·사용증거를 별도 조사해야 한다. 타사와 제휴·승인·후원받았다는 표시는 금지한다.
