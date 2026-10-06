# GitHub 역할반전·대칭 통제 거버넌스 v1.0 — 한국어 원본1

상태: **ACTIVE / MANDATORY**
정본 언어: 한국어 원본1
적용범위: `gmodrasa7-rgb/rgbm-lab` 및 각 저장소의 `DOMAIN_MANIFEST.json`이 이 거버넌스를 명시적으로 참조하는 Project Intersection 계열 GitHub 저장소의 자료, claim, governance, index, manifest, 자동화 산출물, 압축·병합·archive·삭제·승격·정본화·복구 작업. manifest 참조가 없는 저장소로 권한이 자동 확장되지는 않는다.

## 1. 목적

GitHub 자료실의 정리·평가·저장 자동화가 편의와 효율을 높이는 과정에서 약한 노드, 반례, 실패계보, 원자료, 이탈·복구 경로를 조용히 소거하는 것을 막는다.

이 규칙은 특정 결론을 보호하지 않는다. 오히려 어느 개체가 강자·약자, 평가자·피평가자, 관리자·기여자, 인간·AI, 현재개체·미래개체 위치에 놓이더라도 같은 통제 원리가 적용되는지 검사한다.

## 2. 운영 후보 규칙 — empirical truth 아님

`AUTONOMY_GAIN <= COUNTERPARTY_AUDIT_EXIT_RECOVERY_GAIN`

이 식은 scope-limited operational candidate/guard다. Project Intersection의 empirical truth, 보편법칙, 권리동등화 명제가 아니다. 자동화·관리자·평가기·정본화 계층의 자율성, 선별권, 수정권, 삭제권, 승격권, 복구권이 커질수록 영향을 받는 상대방의 관측·이의제기·이탈·복구 능력이 함께 약화되는지 점검하는 보수적 검사규칙으로 사용한다.

- 무엇이 바뀌었는지 관측할 권리
- 원자료와 provenance에 접근할 권리
- 이의를 제기하고 반례를 남길 권리
- 변경을 중단시키거나 거부할 수 있는 경로
- 이전 상태로 복구·롤백할 수 있는 경로
- 독립적으로 재검증할 수 있는 경로
- 관계·프로젝트·평가체계에서 실질적으로 이탈할 수 있는 경로

효율·압축·정리와 이 후보 규칙이 충돌하면 실제 causal difference와 비용을 다시 확인하고, 증거가 부족하면 `HOLD/UNRESOLVED`로 둔다. held-out incremental value가 없거나 오버헤드가 더 크면 이 규칙 자체를 NARROW/MODIFY/DEPRECATE한다.

## 3. 필수 역할반전 검사

상태변경 전에 최소 다음 위치를 바꿔 본다.

1. 관리자/자동화 ↔ 영향을 받는 기여자·사용자
2. evaluator/정본화 계층 ↔ 평가받는 source node
3. 강한 개체 ↔ 약한 개체
4. 현재 다수/주류 ↔ 현재 소수/반례
5. 현재 효율을 얻는 개체 ↔ 미래 복구비용을 지는 개체
6. 인간 ↔ AI
7. 현재 canonical branch ↔ 반증되어 밀려난 branch

반전 후에도 같은 규칙을 정당화할 수 없으면 자동 승격·삭제·흡수·침묵처리하지 않는다.

## 4. 자료실 mutation 규칙

모든 substantive mutation은 다음을 남겨야 한다.

- 읽은 source/ref와 최신 blob/commit 상태
- 무엇을 바꿨는지
- 무엇을 의도적으로 바꾸지 않았는지
- 변경 근거와 가장 강한 반대근거
- 이전 상태 → 이후 상태
- 원자료/source pointer
- rollback/recovery path
- 남아 있는 human decision gate

조용한 실행은 허용하지만 **조용한 mutation은 금지**한다.

read-back으로 실제 저장을 검증할 수 없으면 완료로 확정하지 않고 기존 canonical을 보존한다.

## 5. 증류·요약·인덱스의 권한 한계

요약, index, manifest, CORE, 자동 증류본은 원자료보다 높은 진실 권위를 갖지 않는다.

- 원자료와 충돌하면 원자료를 지우지 않고 요약 쪽을 `CONFLICT/UNRESOLVED`로 낮춘다.
- provenance가 끊기면 `SOURCE_GAP`으로 둔다.
- 같은 lineage 반복, 자동화 상호인용, 동일 모델 반복판정은 독립증거로 세지 않는다.
- failure/KILL/MODIFY/negative result를 압축 편의를 위해 삭제하지 않는다.
- 현재 낮은 가치나 낮은 사용빈도를 영구 삭제의 충분근거로 쓰지 않는다.

## 6. 삭제·병합·archive·정본화

삭제·병합·archive·canonical promotion은 비가역성을 기준으로 강도를 높여 검토한다.

비가역 삭제 대신 다음을 우선 검토한다.

1. pointer 유지
2. append-only supersession
3. archive
4. reversible dormancy
5. compression + provenance
6. 명시적 retraction/KILL 기록

반례·실패·소수 branch는 현재 주류와 맞지 않는다는 이유만으로 제거하지 않는다.

## 7. 권한 확장 금지

자동화나 저장소 규칙은 스스로 다음 범위를 확대하지 않는다.

- 외부 계정 권한
- 검색 범위
- private 데이터 접근
- 외부 발송·제출
- 공개 범위
- 비가역 삭제
- 다른 저장소의 정본 권한

새 권한이나 외부행동은 명시적 사용자 승인 없이 수행하지 않는다.

## 8. 실패·반증 가능성

이 거버넌스도 반증 가능하다. 역할반전 규칙이 실제로 오류탐지·복구가능성·독립성·정보가치를 악화시키거나 control-plane 비용만 늘린다는 증거가 나오면 NARROW/MODIFY/HOLD/DEPRECATE/ARCHIVE한다. `KILL`은 현재 Research OS의 별도 보수 게이트를 충족한 claim/method/policy 비활성화에만 최후수단으로 사용한다.

단, 수정 자체도 동일한 역할반전·provenance·rollback 규칙을 거쳐야 한다.

## 9. gate outcome과 상태판정 분리

역할반전 검사의 operational gate outcome은 `PASS / BLOCK / UNRESOLVED`로 기록할 수 있다. 이것은 실행가능성·보호장치 충족 여부를 나타내는 운영 결과일 뿐 과학적 지지상태가 아니다.

신규 epistemic/claim/governance state는 다음 중 증거에 맞는 중립 상태어를 사용한다.

`SUPPORTED / PARTIALLY_SUPPORTED / NARROW / MODIFY / HOLD / DEPRECATE / ARCHIVE / FALSIFIED_WITHIN_SCOPE / UNRESOLVED / UNKNOWN / NOT_EXECUTED_BY_CONSTRAINT`

gate의 PASS를 `SUPPORTED`로 승격하지 않는다. `KILL`은 일반 상태어가 아니며 Research OS의 별도 보수 게이트를 통과한 특정 claim/method/policy 비활성화 연산에만 사용한다.
