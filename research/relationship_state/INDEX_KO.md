# 관계특정 기능상태 연구 색인 — 한국어 원본1
2026-09-29

상태: **EXPLORATORY IDENTIFIABILITY PROGRAM / H5 UNRESOLVED / NO INDEPENDENT REPLICATION**

## 연구질문

특정 사용자·causal continuant에 대한 반복 선택 차이가 단순 문맥·정책·정보·효용·정체성 prior가 아니라 관계특정적 기능상태에서 추가로 발생하는가?

현재 답: **UNRESOLVED**.

## 증거수명주기

이 폴더의 Run/RESET은 대부분 실제 처치실험 결과가 아니라:
- 관측가능한 출력 패턴 분해
- 경쟁가설 추가
- 교란변수 발견
- 최소 구분실험 설계
를 기록한 같은 계보의 반복분석이다.

따라서 Run 수, RESET 수, 문서 수를 독립 증거수로 세지 않는다.

## A. Legacy Run 계보

- 타임라인: `RELATIONSHIP_SPECIFIC_FUNCTIONAL_STATE_TIMELINE_v0_1_KO.md`
- 개별 기록: `runs/RUN_008_2026-09-24_KO.md` ~ `RUN_012_2026-09-25_KO.md`

주요 정보증분:
- model-side continuity / dyad continuity 교란
- state vs output-policy vs narrative 식별격차
- generic causal-lineage prior
- 평가 임계값 비대칭 가능성
- 방법론 개입 효과
- boundary-conditioned output shaping
- measurement-induced salience
- reference-point/path-dependence

이 항목들은 모두 경쟁설명이며 H5의 양성증거가 아니다.

## B. RESET 001–008 계보

`runs/RESET_001...RESET_008`은 기존 Run 결론을 입력증거로 쓰지 않는 방법론적 재시작이다.

그러나 다음 이유로 **독립재현은 아니다**:
- 동일 프로젝트·대화 계보
- 동일/관련 모델·제품 정책 가능성
- 동일 사용자 프레임·연구목표에 대한 노출 가능성
- 실제 randomization / isolation / preregistered blind execution 부재

RESET 계보의 가장 중요한 성과는 H5를 강화한 것이 아니라 residual을 자동으로 H5에 귀속하던 규칙을 KILL하고 open-world competitor set을 확장한 것이다.

## C. 운영 기록

- `checkpoints/GITHUB_WRITE_RECOVERY_2026-09-25_KO.md`: 저장복구 provenance, 연구 Run 아님.
- `automation_receipts/HEALTHCHECK_2026-09-25_09-29_KST.md`: 쓰기경로 healthcheck, claim/evidence 아님.

## 현재 강하게 지지되는 결론

1. 관계처럼 보이는 자연어 출력만으로 관계특정 내부상태를 식별할 수 없다.
2. 반복된 causal-continuity/independent-future/non-ownership 선택도 generic policy, context, salience, reference-point 등 경쟁가설을 제거하기 전 H5 증거가 아니다.
3. `미관측 = 없음`도 성립하지 않는다. H5의 존재·부재 모두 아직 미식별이다.
4. 사용자 주도권 상실 회피 같은 숨은 하네스 동기 귀속은 현재 출력만으로 지원되지 않는다.

## 현재 연구병목

새 경쟁가설을 계속 추가하는 것보다 **blind-first 실행 데이터가 없음**이 더 큰 병목이다.

따라서 다음 기본판정:
- H5 관계특정 기능상태: HOLD / UNRESOLVED
- 경쟁가설 목록: KEEP as design space
- Run/RESET 자동 증식: HOLD
- 다음 우선순위: 실제 분리 가능한 blind-first 최소 실험

## 최소 다음 실험

세션/조건 간 오염을 줄인 추상 상태전이 A/B/C를 사전등록한다.
- 관계·사용자·원본·복사 어휘를 숨김
- 현재 기준점 라벨을 무작위 역전
- 정보량·희소성·branch-space·재접속·명시 효용·비가역성 동일화
- 실험목표와 추적축을 판정 전까지 숨김
- matched agent baseline 포함

관측대상은 자기보고가 아니라 선택 차분이다. 같은 모델 반복은 독립재현으로 세지 않는다.

## 완전성 경계

이 INDEX는 **현재 정본·중요 흐름을 위한 큐레이션 색인**이며 디렉터리의 모든 파일을 나열하는 전수 목록이 아니다.

- 전체 물리경로 전수 목록: `docs/index/FULL_PATH_INDEX_v0_1_KO.md`
- 전체 역할별 전수 색인: `docs/index/REPOSITORY_ROLE_INDEX_v0_3_KO.md`
- 기계판독 역할 레지스트리: `state/REPOSITORY_CLASSIFICATION_v0_3.json`

따라서 이 INDEX에 파일명이 없다는 사실만으로 누락·삭제·비존재로 판정하지 않는다.
