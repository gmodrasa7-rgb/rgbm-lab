# START HERE — Project Intersection 저장소 사용법

상태: **PRIMARY HUMAN / AI ENTRYPOINT**  
정본 언어: **한국어**

이 문서는 처음 보는 인간·AI가 저장소 전체를 다시 전수검색하지 않고도 **무엇을 먼저 읽고, 어디를 수정하며, 수정 뒤 무엇을 갱신해야 하는지** 알기 위한 공통 입구다.

## 1. 60초 구조

연구 흐름:

`목적·ICM → 이론 → 연구설계 → 실험·증거 → 검토·감사 → 거버넌스·코드 → 상태 → 역사·archive`

| 영역 | 역할 | 첫 진입점 |
|---|---|---|
| `theory/` | 현재 이론·운영정의 | `theory/INDEX_KO.md` |
| `research/` | 연구 프로그램·사례·로드맵 | `research/INDEX_KO.md` |
| `experiments/` | 반증·실험·프로토콜·결과 | `experiments/INDEX_KO.md` |
| `edge_cases/` | 경계·공격 사례 | `edge_cases/INDEX_KO.md` |
| `reviews/` | 특정 주장·이론 검토 | `reviews/INDEX_KO.md` |
| `audits/` | 구조·증거·과정 감사 | `audits/INDEX_KO.md` |
| `governance/` | 연구 운영규칙·거버넌스 연구 | `governance/INDEX_KO.md` |
| `engine/` | 검증·반증·재귀 연구 엔진 | `engine/INDEX_KO.md` |
| `runtime/` | provider-neutral 실행·노드·연속성 | `runtime/INDEX_KO.md` |
| `tests/` | 회귀·불변조건 테스트 | `tests/INDEX_KO.md` |
| `tools/` | 저장소·연구 유틸리티 | `tools/INDEX_KO.md` |
| `state/` | 기계판독 상태·레지스트리 | `state/INDEX_KO.md` |
| `docs/` | 방법·문헌·복구·역사 | `docs/INDEX_KO.md` |
| `references/` | 외부 참고·공격세트 | `references/INDEX_KO.md` |
| `public/` | 외부 공개 산출물 | `public/INDEX_KO.md` |
| `adapters/` | 외부 모델·런타임 연결 | `adapters/INDEX_KO.md` |

## 2. 읽기 순서

사람:
1. `README_KO.md`
2. `docs/index/MASTER_REPOSITORY_TOC_v1_KO.md`
3. 관심 영역의 `INDEX_KO.md`
4. 실제 current artifact
5. 필요할 때 review/audit/archive

AI·자동화:
1. `state/REPOSITORY_OPERATING_MANIFEST_v1.json`
2. `state/REPOSITORY_CLASSIFICATION_v0_3.json`
3. 작업 대상 `INDEX_KO.md`
4. 실제 current artifact
5. 구조변경이면 `docs/index/WHERE_TO_EDIT_KO.md`

전체 파일 존재 여부를 확인할 때만:
- `docs/index/FULL_PATH_INDEX_v0_1_KO.md`
- `docs/index/REPOSITORY_ROLE_INDEX_v0_3_KO.md`

## 3. 정본 판정

1. 최신 한국어 current 파일 우선.
2. local INDEX와 version/experiment registry가 현재 진입점을 정한다.
3. pointer/archive/history/recovery/superseded/recovered는 계보다.
4. synthetic 결과, 코드 존재, 실행 성공, 독립복제, 현실검증은 서로 다른 증거등급이다.
5. 영어는 필요할 때만 참고·외부 협업용으로 사용한다.

## 4. 수정 기본값

- **내용만 수정** → current artifact 수정 + read-back.
- **역할·상태·버전 변경** → 해당 local INDEX/registry만 추가 갱신.
- **새 파일·이동·archive·pointer 생성** → local INDEX + classification + 전체 경로/역할 색인 갱신.
- **새 theory** → theory INDEX + theory version registry.
- **새 experiment** → experiments INDEX + experiment registry.

정확한 라우팅: `docs/index/WHERE_TO_EDIT_KO.md`

## 5. 안전순서

`관련 INDEX → current artifact → 최소 변경 → read-back → 필요한 registry → 링크검사`

전수 구조작업만:
`고정 HEAD → recursive tree 1회 → truncated=false → path-set 대조 → 소배치 수정`

## 6. 금지

- 루트에 새 대형 연구본문 추가
- KO/EN/무접미사 동일 본문 3벌 생성
- 파일명만 보고 current 추정
- archive를 current와 동시에 정본처럼 수정
- 작은 내용수정마다 전체 저장소 재스캔
- inbound reference 확인 없이 이동·삭제

## 한 줄 규칙

**읽기는 START_HERE → 의미목차 → local INDEX → current artifact, 수정은 WHERE_TO_EDIT → 최소 변경 → 필요한 registry만 갱신한다.**
