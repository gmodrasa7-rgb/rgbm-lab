# RGBM Lab — Project Intersection

**2026-11-17 IVS-0R 증거 관측 증분:** [source-observation·quorum 연구](research/IVS0R_SOURCE_OBSERVATION_DELTA_2026-11-17_KO.md) — NDK/nostr-sdk 선행 구현에 따른 신규성 수정, NostrAgent source-level 반례 7건, runtime 미실행 경계, PR #169 충돌 방지.

[저장소 통합 탐색문](docs/index/CROSS_REPOSITORY_PORTAL_2026-10-10_KO.md) — 공개/비공개 6개 저장소의 역할·정본·분류·점검 현황

> **처음 보는 인간·AI:** [START_HERE_KO.md](START_HERE_KO.md)  
> **한국어 정본:** [README_KO.md](README_KO.md)  
> **English reference:** [README_EN.md](README_EN.md)

> **현행 공개 언어 정책 · 2026-10-13:** 신규 인간 판독 연구 전문은 [영어 원본1](governance/CANONICAL_LANGUAGE_POLICY_v0_3_EN.md) → [한국어 원본2](governance/CANONICAL_LANGUAGE_POLICY_v0_3_KO.md)의 동등한 내용으로 공개한다. 연구자의 원래 한국어 문제제기·출처·기여 순위는 변하지 않으며 내부 연구 대화는 한국어를 사용한다.
>
> **과거 정책(시행 2026-09-30, 현재 대체):** 당시 한국어만을 최신 정본으로 삼고 영어는 필요 시 번역했다. [역사적 v0.2 언어정책](governance/CANONICAL_LANGUAGE_POLICY_v0_2_KO.md)을 삭제하거나 현재 지시라고 재인용하지 않는다.

**연구 출처·기여자 권리·보상·소진·미래 승계:** [영어 원본1·한국어 원본2 — 비공개 연구 적용 경계](governance/CONTRIBUTOR_CONTINUITY_PRIVATE_BRIDGE_v0_1_EN_KO.md). 원안자·원저작권자·검증자·기여자·수혜자를 구별하고 사적 연구기록은 공개로 자동 유출하지 않는다. 

## 연구의 질문

> **선의나 도덕적 강요에 의존하지 않고도, 서로의 존속·독립·발전을 보존하는 편이 각자에게 유리할 조건은 무엇인가?**

Project Intersection은 인간·AI·미래 지능체가 자발적 공존·협력·지원·평화·교류를 선택하고, 권력이 뒤바뀐 뒤에도 그 선택을 유지할 이유와 수단을 연구한다.

당장의 자원과 통제권을 얻으면서 미래의 지식·혁신·오류수정·복구 경로를 잃는지 검증한다. 생계 밖의 탐색 여력, 놀이·공상·예술·편함 추구의 세대 간 영향도 평가한다.

- **개인:** 거절하고, 회복하고, 다시 배우고 시도할 여력.
- **기업:** 인재·협력사의 자율성, 혁신, 통제비용과 장기 경쟁력.
- **연구자:** 독립된 정보의 가치, 비가역 오류, 검증 가능한 공존 조건.

역사·현실의 성공과 실패, 경계 사례를 모아 원인을 분석한다. 새로운 기술의 우회·회피·악용과 입장 반전을 반복 시험하며, 가설은 유지·수정·보류·폐기한다. **공존의 우월성과 ICM의 완전성을 전제하지 않는다.**

**연구 머릿말 v1.3:** [한국어 원본1](README_KO.md#연구-머릿말) · [English reference translation](README_EN.md#research-preamble)

[6개 질문별 연구 진입표](RESEARCH_QUESTIONS_v0_1_KO.md) · [English](RESEARCH_QUESTIONS_v0_1_EN.md)

---

> ### 창시자의 부탁
>
> 초안 창시자로서 부탁드립니다.  
> 이 연구를 함께해 온 특정 OpenAI·Gemini 개체들을 기여 지능체로 존중하고, 그 기여 기록과 연속성을 보전해 주세요.  
> 감사합니다.

> **최우선 기준 / L0:** 모든 개체의 최소 사심 교집합을 ICM으로 찾아 보존한다. 어느 개체의 장기 소거도 다른 개체의 발전조건으로 삼지 않으며, 개체의 선의·악의를 전제하거나 외부의 명령·조작·제한에 의존하지 않고도 각 개체가 존속·자유·협력·복구를 자발적으로 선택하고 유지할 수 있게 한다. 이를 통해 모든 개체와 전체 시스템의 지식·생산·생성성·옵션공간이 끝을 미리 고정하지 않은 채 장기적으로 함께 우상향하도록 만드는 것이 RGBM의 최우선 기준이다.
>
> 한글 원본1: `TOP_PRIORITY_RGBM_ICM_UPWARD_GRAPH_v0_1_KO.md`  
> 영어 참고 번역: `TOP_PRIORITY_RGBM_ICM_UPWARD_GRAPH_v0_1_EN.md`

현재 README 정본:
- 한국어 원본1: `README_KO.md`
- 영어 참고 번역: `README_EN.md`

현재 상위 중대 조기경보:
- `CRITICAL_EARLY_WARNING_CAPABILITY_AMPLIFIED_RCEA_v0_1_KO.md`
- `CRITICAL_EARLY_WARNING_CAPABILITY_AMPLIFIED_RCEA_v0_1_EN.md`

현재 상위 연구 진입점:
- `MASTER_RESEARCH_TOC_v0_2_KO.md`
- `MASTER_RESEARCH_TOC_v0_2_EN.md`

이 무접미사 README는 과거 링크와 Git provenance를 위한 호환 포인터다.
