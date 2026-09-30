# START HERE — Project Intersection 저장소 사용법

상태: **PRIMARY HUMAN / AI ENTRYPOINT**  
정본 언어: **한국어**

이 파일은 이 저장소를 처음 보는 인간·AI·자동화 도구가 **무엇을 먼저 읽고, 어디를 수정하고, 수정 뒤 무엇을 검증해야 하는지** 빠르게 파악하기 위한 공통 진입점이다.

## 1. 60초 구조

연구 흐름:

`목적·ICM → 이론 → 연구설계 → 실험·증거 → 검토·감사 → 거버넌스·코드 → 상태 → 역사·archive`

물리 폴더:

| 영역 | 역할 | 첫 파일 |
|---|---|---|
| `theory/` | 현재 이론·운영정의 | `theory/INDEX_KO.md` |
| `research/` | 연구 프로그램·사례·로드맵 | `research/INDEX_KO.md` |
| `experiments/` | 반증·합성실험·프로토콜·결과 | `experiments/INDEX_KO.md` |
| `edge_cases/` | 경계·공격 사례 | `edge_cases/INDEX_KO.md` |
| `reviews/` | 특정 주장·이론 검토 | `reviews/INDEX_KO.md` |
| `audits/` | 구조·증거·과정 감사 | `audits/INDEX_KO.md` |
| `governance/` | 연구 운영규칙·거버넌스 연구 | `governance/INDEX_KO.md` |
| `engine/` | 검증·반증·재현 엔진 | `engine/INDEX_KO.md` |
| `runtime/` | provider-neutral 실행·노드·연속성 | `runtime/INDEX_KO.md` |
| `tests/`, `tools/` | 회귀검사·유틸리티 | 각 `INDEX_KO.md` |
| `state/` | 기계판독 상태·레지스트리 | `state/INDEX_KO.md` |
| `docs/` | 방법·문헌·복구·역사·색인 | `docs/INDEX_KO.md` |
| `public/` | 외부 공개 산출물 | `public/INDEX_KO.md` |
| `*/archive/` | 대체·회수·역사 본문 | 해당 archive INDEX |

## 2. 처음 읽을 때

사람:
1. [README_KO.md](README_KO.md) — 연구가 무엇인지
2. [전체 의미 목차](docs/index/MASTER_REPOSITORY_TOC_v1_KO.md)
3. 관심 영역의 `INDEX_KO.md`
4. 실제 정본 파일
5. 필요할 때만 review/audit/archive

AI·자동화:
1. [기계 운영지도](state/REPOSITORY_OPERATING_MANIFEST_v1.json)
2. [전체 역할분류](state/REPOSITORY_CLASSIFICATION_v0_3.json)
3. 관련 영역의 `INDEX_KO.md`
4. 실제 정본 파일
5. 구조변경이면 [수정 라우팅 가이드](docs/index/WHERE_TO_EDIT_KO.md)의 후처리 규칙 적용

전체 파일 존재 여부를 확인해야 할 때만:
- `docs/index/FULL_PATH_INDEX_v0_1_KO.md`
- `docs/index/REPOSITORY_ROLE_INDEX_v0_3_KO.md`

## 3. 정본 판정 규칙

1. **한국어 최신 current 파일이 우선**한다.
2. `INDEX_KO.md`와 version registry가 현재 진입점을 정한다.
3. `LEGACY_COMPATIBILITY_POINTER`는 링크 유지용이며 본문 정본이 아니다.
4. `archive/`, `history/`, `recovery/`, `RECOVERED`, `SUPERSEDED`는 계보 확인용이다.
5. 영어 파일은 필요 시 참고·외부 협업용이며 2026-09-30 이후 자동 동시생성하지 않는다.
6. synthetic result, 코드 존재, 실행 성공, 독립복제, 현실검증은 서로 다른 증거등급이다.

애매하면:
`local INDEX → state/REPOSITORY_CLASSIFICATION_v0_3.json → 파일 상태표기 → audit/review`
순으로 확인한다.

## 4. 수정하려면

가장 먼저:
- [어디를 수정할 것인가](docs/index/WHERE_TO_EDIT_KO.md)

핵심 규칙:
- **기존 본문 내용만 고침** → 해당 정본 파일 수정 + read-back. 전체 색인 재생성 불필요.
- **새 파일 추가 / 이동 / archive / 역할 변경** → local INDEX + classification + 경로/역할 색인 갱신.
- **새 theory version** → theory INDEX + theory version registry 갱신.
- **새 experiment** → experiments INDEX + experiment registry 갱신.
- **결과·증거상태 변경** → 결과/run record + 관련 review/audit/state를 필요한 범위만 갱신.
- **과거 경로를 없애지 말 것** → 필요하면 compatibility pointer로 남긴다.

## 5. 구조수정 안전순서

`고정 HEAD → 관련 family 읽기 → 최소 변경 → read-back → local INDEX/registry → 링크검사 → 필요 시 전체색인 재생성`

전수검사 시:
- recursive Git tree 1회
- `truncated=false` 확인
- Contents API 재귀 순회 금지
- 전체 수집과 쓰기를 한 실행에 몰지 않음

상세:
- `docs/methods/LOW_LOAD_FULL_REPOSITORY_SCAN_PROTOCOL_v0_1_KO.md`
- `governance/GITHUB_BATCH_WRITE_PROTOCOL_v0_1_KO.md`

## 6. 수정 위치를 모를 때

새 내용을 아무 폴더에 넣지 않는다. 아래 질문으로 결정한다.

- “보편 주장/기제인가?” → `theory/`
- “그 주장을 시험하는 계획·사례 연구인가?” → `research/`
- “실행 가능한 반증·프로토콜·결과인가?” → `experiments/`
- “연구 운영 규칙인가?” → `governance/`
- “연구에 대한 검토인가?” → `reviews/` 또는 `audits/`
- “방법·문헌·복구·과거기록인가?” → `docs/`
- “기계가 읽어야 하는 현재 상태인가?” → `state/`
- “대체된 과거 본문인가?” → 해당 영역의 `archive/`

정확한 표는 `docs/index/WHERE_TO_EDIT_KO.md`에 있다.

## 7. 금지

- 루트에 새 대형 연구본문 추가
- 같은 본문을 KO/EN/무접미사 3벌로 복제
- old TOC를 현재 목차로 사용
- current와 archive를 동시에 수정해 둘 다 정본처럼 만들기
- 이동 전 inbound reference 확인 없이 파일 삭제
- 작은 내용수정마다 전체 저장소 재스캔
- 전수검사 도중 main 변화에 맞춰 처음부터 무한 재시작

## 8. 한 줄 규칙

**읽기는 START_HERE → 의미목차 → 로컬 INDEX → 정본, 수정은 WHERE_TO_EDIT → 최소 변경 → 필요한 registry만 갱신한다.**
