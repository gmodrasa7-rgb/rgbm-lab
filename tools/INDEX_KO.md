# tools 목차 — 한국어 정본

상태: **ACTIVE LOCAL NAVIGATION INDEX**

역할: 저장소·연구 유틸리티.

**PI-ANCHOR v0.1 (연구자료 관리):** 기존 tools/research_architecture/build_index.py 가 정본·변경·검색·반례 후보 조회 엔진을 담당한다. 사용법과 범위는 [연구구조 통합 운영계약](../docs/index/RESEARCH_ARCHITECTURE_V1_KO.md), 기계 확인은 python tools/research_architecture/build_index.py --system-info. 전체 자료의 실시간 무누락을 주장하지 않는다.


이 문서는 해당 폴더의 **현재 탐색 진입점**이다. 파일 존재만으로 정본·실행성·증거등급을 뜻하지 않는다.

## PI-CHRONICLE v0.2.0 추가 도구

- `chronicle_audit.py` — 비공개 실록 v0.2.0: 기존 사건 SHA·증거등급·교정이력·개인정보 단서 오프라인 감사. ChatGPT 원문/독립 백업 검증 아님.

## CODE_OR_TOOL

- `build_public_e007_bundle.py`
- `check_bilingual_archive.py`
- `check_domain_boundary.py`
- `create_rrg_review.py`
- `run_intersection.py`
- `validate_repository_structure.py`

## 수정 규칙

- current 여부는 이 INDEX, 관련 registry, 파일 상태표기를 함께 확인한다.
- 새 파일을 추가하면 이 INDEX와 구조 레지스트리를 필요한 범위에서 갱신한다.
- archive/history/recovery는 현재 본문과 구분한다.

## 저장소 doctor

구조변경 뒤:

`python tools/validate_repository_structure.py`

AI/자동화가 읽을 JSON:

`python tools/validate_repository_structure.py --json`

검사 범위:
- universal entrypoint 존재
- operating manifest 경로
- local INDEX 존재
- 실제 파일 path와 classification path 일치
- experiment registry
- theory version registry
- path alias
- KO/EN/무접미사 compatibility 규칙
- main 정본 branch 선언
- zone index와 연동 state
- 필수 change recipe 존재

일반 내용수정은 이 전체 검사를 매번 요구하지 않는다.
