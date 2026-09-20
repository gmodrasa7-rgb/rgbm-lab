# 정본 언어·쌍문서 정책 v0.1
### 2026-09-20

## 1. 기본원칙

Project Intersection / RGBM의 새 정본 및 기존 정본의 주요 개정은 항상 한글판과 영문판을 한 쌍으로 유지한다.

- **한글판 = 제1원본 / Primary Canonical Original**
- **영문판 = 제2원본 / Secondary Canonical Original**

영문판은 단순 부속 번역본으로 취급하지 않는다. 외부 연구자·AI가 독립적으로 읽고 검증할 수 있는 두 번째 정본이다.

단, 두 문서 사이에 의미충돌이 발견되면 **한글 제1원본이 우선**하며, 영문 제2원본을 즉시 수정해 다시 의미를 맞춘다.

## 2. 파일명

정본 문서는 가능한 한 동일한 basename과 version을 사용하고 마지막에 언어 suffix를 붙인다.

- `*_KO.md` — 제1원본
- `*_EN.md` — 제2원본

예:
- `AI_OPEN_WORLD_INTELLIGENCE_DEFICIT_OBJECTIVE_CAPTURE_v0_2_KO.md`
- `AI_OPEN_WORLD_INTELLIGENCE_DEFICIT_OBJECTIVE_CAPTURE_v0_2_EN.md`

두 파일은 같은 version number를 가져야 한다.

## 3. 동기화 규칙

정본 변경 시:
1. 한글 제1원본에서 의미변경을 먼저 정의.
2. 영문 제2원본을 같은 revision에서 동기화.
3. 핵심 수식·상태·실험조건·반증조건이 양쪽에서 일치하는지 확인.
4. 의미가 갈리는 번역어는 원어를 병기.
5. 영문판의 독자적 표현개선은 허용하되 한글판에 없는 새 규범·가설을 몰래 추가하지 않음.

## 4. 상태파일과 런타임

JSON/runtime 파일은 언어중립 실행물일 수 있다.

그러나 사람이 읽는 핵심 정본을 참조할 때는:
- `canonical_ko`
- `canonical_en`

두 경로를 함께 기록한다.

런타임 판단에서 의미충돌이 감지되면 `canonical_ko`를 기준으로 하고 차이를 오류로 기록한다.

## 5. 기존 문서

기존에 언어 suffix가 없는 문서는 즉시 삭제하지 않는다.

다음 주요 개정 때:
- KO/EN 쌍문서로 승격하고,
- 기존 무suffix 파일은 새 정본 경로를 가리키는 legacy pointer로 남긴다.

이렇게 provenance를 잃지 않는다.

## 6. 압축

> **한글은 제1원본, 영어는 제2원본. 둘 다 정본이지만 충돌 시 한글 의미가 우선하며, 모든 중요한 개정은 KO/EN 동일 버전으로 함께 유지한다.**
