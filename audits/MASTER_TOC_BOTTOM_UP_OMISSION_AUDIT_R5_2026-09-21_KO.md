# Master TOC Bottom-Up Omission Audit R5 — 2026-09-21 — 한글 원본1

상태: **BOTTOM_UP_REVERSE_AUDIT / STRUCTURAL OMISSION CONFIRMED**

## 조사방식
기존 GAP/목차에서 출발하지 않았다.

1. Git tree 944개 blob의 파일명·경로 어휘를 Master TOC와 역비교.
2. 한국어 원본1인데 Master TOC가 직접 호출하지 않는 artifact를 별도 추출.
3. 코드·테스트가 암묵적으로 지키는 invariant를 역추출.
4. 과거 theory version에서 최신판으로 오면서 사라지거나 얇아진 축을 대조.
5. 과거 연구대화의 사용자 채택/교정 개념을 현재 TOC와 역대조.

## 핵심 발견
- 현재 누락은 새 theory GAP뿐 아니라 index dimension 자체의 누락이다.
- 한 개의 hierarchical TOC가 evidence lifecycle, infrastructure, role, time, release, security, physical interface를 가려왔다.
- 특히 연구 연속성 자본, 증거 수명주기, 인간-AI 역할분업, runtime authority/security, bounded physical extension, public reproducibility/impact, Generative Slack, contributor continuity, error-genesis/testing semantics, reserve capacity가 상위 색인에서 부족했다.

## 정정
A~Z를 늘리는 것만으로 해결하지 않는다.
MASTER_RESEARCH_FACET_INDEX_v0_1_KO.md를 추가해 conceptual tree와 orthogonal facet index를 함께 사용한다.

판정: **MODIFY TO MULTI-FACET INDEX / CONTINUE DISCOVERY**.
