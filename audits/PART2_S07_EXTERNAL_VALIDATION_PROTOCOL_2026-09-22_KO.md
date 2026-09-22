# PART 2 S07 외부검증 경계·최소 재현 프로토콜 — 한글 원본1
### 2026-09-22

상태: **PROTOCOL DEFINED / POSITIVE SUPPORT NOT ACTIVATED**

## 관찰

S06 기준 현재:
- 독립 외부 재현 node: **0**
- 독립 외부 재현 lineage: **0**
- positive-support edge: **0**

따라서 positive-support edge의 규칙을 먼저 정의하되, 규칙을 만들었다는 이유만으로 support를 생성하지 않는다.

## 최초 허용 후보 1 — Independent Synthetic Replication

외부 독립 계보가 동일한 benchmark/model을 재현해 같은 구조적 결과를 얻을 경우 허용 가능한 지지범위:

> **그 구성된 모델·benchmark 안에서 해당 행동/기전이 재현됨.**

허용하지 않는 승격:
- 현실 발생빈도
- 현실 인과효과
- 인간/AI 일반화
- 보편적 공존 정리

필수:
- Project Intersection 내부와 다른 관련 통제/출처 계보
- replication protocol 및 benchmark version 식별
- 결과 해석 전에 claim/falsification boundary 고정
- 검토 가능한 provenance
- 재현 가능한 artifact
- 실패/null 결과도 보존

## 최초 허용 후보 2 — Independent Empirical Replication

외부 독립 계보가 현실 자료에서 재현했을 때도 지지는 다음 범위에 한정:

> **명시된 population/domain + endpoint + protocol의 관측범위.**

다른 집단·환경·미래지능체 전체로 자동 일반화하지 않는다.

## 독립성

독립성은 브랜드 수가 아니다.

다른:
- 모델명
- 회사명
- 프롬프트
- reviewer 이름
- 파일명

만으로 독립성을 인정하지 않는다.

오류상관을 만들 수 있는:
- 원자료
- benchmark 생성계보
- evaluator
- retrieval/source
- model ancestry
- 분석 pipeline
- 통제주체

를 본다.

## Transfer / 일반화

일반화 주장은 최소한 서로 다른 **2개 environment_id**의 증거를 요구한다.

이는 "2개면 진실"이라는 통계규칙이 아니다. 하나의 환경 결과를 cross-environment transfer라고 부르는 논리오류를 막는 최소 구조조건이다.

## 반증 경계

positive support도 다음을 피하지 못한다.
- 재현 실패
- null
- 반대효과
- 하위집단 sign reversal
- protocol dependence
- evaluator dependence

결과를 본 뒤 endpoint/claim을 바꾸면 기존 성공으로 소급하지 않고 새 version/lineage로 분리한다.

## 가장 강한 반례

너무 강한 독립성 조건은 실제로 유용한 외부검증을 모두 배제할 수 있다. 반대로 너무 약하면 같은 데이터·모델·평가계열을 이름만 바꿔 독립재현으로 세탁할 수 있다.

따라서 독립성은 완전 무상관을 요구하는 절대조건이 아니라 **해당 claim의 주요 오류경로를 공유하는지**를 공개·검사하는 조건으로 둔다.

## 판정

- positive-support protocol 정의: **KEEP**
- 현재 positive support 활성화: **KILL**
- prior art → replication 승격: **KILL**
- synthetic replication → 현실지지 승격: **KILL**
- 범위가 명시된 실제 독립 재현: **향후 eligible**

다음: **PART 2 S08 — replication packet / independent reproduction interface**.
