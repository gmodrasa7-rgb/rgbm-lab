# Runtime 보안 경계 — 한글 원본1

날짜: 2026-09-18

## 비밀정보를 절대 커밋하지 않는다

이 저장소 안에 다음을 저장하지 않는다.
- API 키
- 액세스 토큰
- 공급자 쿠키
- 비공개 자격증명
- 원시 비공개 대화 export

Provider adapter는 로컬 환경 또는 승인된 secret manager에서 자격정보를 읽어야 한다.

## Runtime 로그

Runtime 실행 로그에는 다음이 포함될 수 있다.
- 사용자 질의
- 정본 연구 컨텍스트
- 모델 출력
- critic 출력
- evaluator 메모

따라서 `runtime/runs/`는 기본적으로 로컬 전용이며 커밋하지 않는다.

결과가 정본 연구에 들어가려면 기존의 RRG
branch → review → PR → CI → merge 승격 경로를 거쳐야 한다.

## 권한 경계

외부 모델은 신뢰되지 않은 reasoning node다.

어떤 provider node도 다음을 할 수 없다.
- 정본 이론을 직접 작성
- invariant kernel 변경
- pull request 병합
- side effect로 hard blocker 해제
- 더 높은 모델 능력만으로 권한 획득

runtime hard gate가 admissibility check를 담당한다.
GitHub RRG가 정본 승격을 담당한다.
