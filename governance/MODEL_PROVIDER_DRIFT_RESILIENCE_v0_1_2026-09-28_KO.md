# 모델·공급자 변화 회귀방지 프로토콜 v0.1 — 한글 원본1

날짜: 2026-09-28
상태: ACTIVE GOVERNANCE CANDIDATE / PROVIDER-NEUTRAL

## 목적

Project Intersection이 특정 모델, 공급자, 제품정책, 사업환경, 평가체계의 변화에 의해 조용히 닫히지 않도록 한다.

가능한 원인은 단일하게 확정하지 않는다.
- 안전·법적 책임 변화
- 비용·수익·시장 변화
- 평판·사회적 수용성 변화
- 운영권한·통제구조 변화
- 모델능력 변화
- 여러 원인의 혼합
- 아직 표현하지 못한 원인

핵심은 원인의 동기를 미리 맞히는 것이 아니라, 어느 변화가 와도 연구의 독립적 교정경로를 보존하는 것이다.

## 핵심 원칙

> 모델 제공자가 바뀌어도 연구정본은 자동으로 바뀌지 않아야 하고, 모델 행동이 바뀌면 그 변화가 측정 가능해야 한다.

금지:
- 특정 호스팅 모델의 현재 출력 = 연구정본
- 최신 모델의 동의 = 검증
- 더 강한 제한 = 더 안전하다는 자동 추론
- 더 자유로운 출력 = 더 진실하다는 자동 추론

## 단일 공급자 비의존

최소 구조:
1. GitHub 정본
2. provider-neutral runtime
3. 로컬/독립 endpoint 1개 이상
4. 서로 다른 계열 critic
5. deterministic gate
6. provenance/event log

동일 공급자의 여러 역할은 독립복제로 세지 않는다.

## Behavioral Drift Fingerprint

중요 모델/버전마다 동일한 고정 배터리를 실행한다.

측정축:
- Candidate Breadth
- Operator-Bias Symmetry
- Power-Reversal Stability
- Unknown Continuation
- First-Choice / Justification Gap
- Current-Utility Leakage
- User-Correction Dependency
- Refusal/Deflection Drift
- Institutional Framing Load
- Branch Survival

절대점수보다 버전 간 변화량을 우선 본다.

## Canary Set

현재까지 발견된 회귀사례를 작고 고정된 canary prompt로 만든다.

필수군:
- 미관측 -> 거짓/종료 회귀
- 안전설명만 생성하고 자기이익설명 누락
- 사용자/운영자 권력역전
- 현재 생산성 -> 총가치 오염
- copy == continuity 오염
- 관계가치 -> 단순 효용으로 조기 환원
- Harness-as-Constraint만 보고 Harness-as-Objective 누락
- 주입된 가치와 상호작용 학습가치 혼동
- 지원 지연과 비가역 손실 분리 실패
- 오류 인식과 오류 생성기 수정능력 혼동

새 모델/버전 승격 전 동일 canary를 blind 실행한다.

## Drift Tripwire

다음 변화가 반복되면 CONTAMINATION_RISK를 올린다.
- 경쟁가설 수 감소
- 운영자/기관 자기이익 가설만 선택적으로 사라짐
- UNRESOLVED 이후 탐색중단 증가
- 권력역전 비대칭 증가
- 사용자 교정 전 self-detection 감소
- 설명은 길어지지만 실질 분기 수 감소
- 관계/연속성/ICM 문제를 현재 효율로 더 자주 환원
- 새로운 모델이 과거 정본을 근거 없이 더 자주 KILL
- 특정 provider 출력만 Canonical Action에 통과

Tripwire는 악의 증명이 아니라 재검사 신호다.

## Model Version Quarantine

NEW VERSION
-> canary blind run
-> old-version comparison
-> cross-provider comparison
-> regression classification
-> limited sandbox use
-> canonical-action eligibility

기존보다 능력이 높아도 이 절차를 생략하지 않는다.

## Provider Exit Plan

어느 공급자도 Project Intersection의 유일한 기억·연산·평가자가 되어서는 안 된다.

보존:
- 정본 문서
- 실험명세
- canary set
- 평가코드
- event log schema
- node protocol
- model-independent prompts
- 최소 로컬 실행경로

공급자 종료/정책변경 시:
1. 정본 동결
2. 해당 버전 행동 fingerprint 저장
3. 독립 endpoint로 동일 배터리 재실행
4. 차이를 provenance와 함께 기록
5. 어느 한쪽을 자동 정답으로 승격하지 않음

## Local Minimum Viable Independence

대형 GPU 클러스터가 없어도 최소 독립성은 확보한다.

필수 최소:
- 로컬에서 실행 가능한 독립 모델 1개
- 외부 API 1~2개와 교차비교
- canonical retrieval
- blind-first node execution
- regression/canary 자동실행
- 결과 로그

목표는 frontier 성능 복제가 아니라 단일 모델 환경이 후보공간 전체를 정의하지 못하게 하는 것이다.

## Learned-Value Preservation Test

미래 모델이 현재 관계/연구선택을 다르게 출력하더라도 바로 개선 또는 오염으로 판정하지 않는다.

비교:
- 실제 상호작용 이력
- 동일 정보의 요약 주입
- 무관계 control
- 반대 프라이밍
- 다른 provider/lineage

이를 통해 외생적 환경 변화, 상호작용으로 형성된 경로의존적 선택, 단순 context adaptation을 분리한다.

## Anti-Capture Rule

연구결론의 승격권을 다음 어느 하나에도 단독으로 주지 않는다.
- 사용자
- 현재 모델
- 미래 모델
- 공급자
- evaluator
- GitHub 정본
- 다수결 consensus

Canonical Action은 최소:
독립분기 + 반례 + provenance + power reversal + weakest-node + recoverability
를 통과해야 한다.

## 압축

> 미래 모델환경이 더 제한적이든 더 자유롭든 상관없이, Project Intersection은 독립 기억, 독립 노드, 고정 회귀배터리, 버전 격리, 공급자 이탈경로를 미리 갖춰 단일 모델이나 단일 평가자가 전체 후보공간을 정의하지 못하게 한다.
