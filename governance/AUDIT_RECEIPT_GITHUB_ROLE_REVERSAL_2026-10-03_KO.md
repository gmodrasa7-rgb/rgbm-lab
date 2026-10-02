# Audit Receipt — GitHub 역할반전 거버넌스 적용 — 2026-10-03 — 한국어 원본1

상태: VERIFIED
목적: Project Intersection 계열 GitHub 자료실에 역할반전·대칭 통제 불변량을 적용한 변경의 추적 가능성을 보존한다.

## 읽은 source/ref
- `gmodrasa7-rgb/rgbm-lab/DOMAIN_MANIFEST.json`
- `gmodrasa7-rgb/rgbm-lab/governance/CORE_PRIORITY_LOCK_KO.md`
- `gmodrasa7-rgb/rgbm-lab/governance/GITHUB_DURABLE_PERSISTENCE_PROTOCOL_v1_0_KO.md`
- `gmodrasa7-rgb/funding/DOMAIN_MANIFEST.json`
- `gmodrasa7-rgb/Hyundai-/DOMAIN_MANIFEST.json`
- `gmodrasa7-rgb/rgbm-lab-improvements/DOMAIN_MANIFEST.json` 조회 시 NOT_FOUND
- `gmodrasa7-rgb/project-intersection-public/DOMAIN_MANIFEST.json` 조회 시 NOT_FOUND

## 적용한 변경
1. 중앙 거버넌스 추가
   - `governance/GITHUB_ROLE_REVERSAL_GOVERNANCE_v1_0_KO.md`
   - `governance/GITHUB_ROLE_REVERSAL_GOVERNANCE_v1_0_EN.md`
2. 핵심 불변량
   - `AUTONOMY_GAIN <= COUNTERPARTY_AUDIT_EXIT_RECOVERY_GAIN`
3. `rgbm-lab/DOMAIN_MANIFEST.json`에 mandatory role_reversal_governance 포인터 추가
4. `funding/DOMAIN_MANIFEST.json`과 `Hyundai-/DOMAIN_MANIFEST.json`이 중앙 거버넌스를 명시적으로 상속하도록 추가
5. 중앙 문서의 적용범위를 'manifest가 명시적으로 참조하는 저장소'로 제한하여 권한의 자동 확장을 금지

## 의도적으로 바꾸지 않은 것
- 기존 연구 claim, 실험결과, failure/KILL/MODIFY/negative lineage
- 기존 Core Priority Lock의 내용
- funding과 stock 저장소의 canonical_role/forbidden_roles
- 외부 계정 권한, 공개범위, branch protection, collaborator 권한
- `rgbm-lab-improvements`와 `project-intersection-public`의 구조: DOMAIN_MANIFEST가 확인되지 않아 추정 생성하지 않음
- 파일 삭제·병합·archive·기존 기록 재작성

## 근거
정리·증류·정본화 권한이 증가할 때 영향을 받는 반대편의 관측·이의제기·이탈·복구 능력이 약해지면 Project Intersection의 power-reversal 원리와 저장소 운영이 서로 비대칭이 된다. 따라서 저장소 mutation 자체에도 동일한 대칭 조건을 적용했다.

## 가장 강한 반대근거/비용
- 감사·read-back·rollback 기록으로 저장 비용과 운영 복잡성이 증가할 수 있다.
- 너무 엄격한 HOLD가 단순 정리까지 지연시킬 수 있다.
- 중앙 정책 참조는 중앙 저장소 접근 장애가 발생할 경우 SOURCE_GAP을 만들 수 있다.

따라서 규칙 자체도 반증 가능하며, 비용이 오류탐지·복구 이득을 지속적으로 초과한다는 증거가 생기면 MODIFY/KILL 후보로 둔다.

## 이전 → 이후
- 이전: persistence 검증은 존재했으나 role-reversal/audit-exit-recovery 대칭 규칙이 repository mutation의 mandatory manifest gate는 아니었음.
- 이후: manifest가 명시적으로 참조하는 저장소에서는 substantive mutation, promotion, merge, compression, archive, deletion, index rewrite, automation write, recovery 전에 역할반전 규칙을 의무 적용.

## 저장·검증 commit
- KO 최초 생성: `5773799ac31ad8cb0176354537556b9238e24f6e`
- EN 최초 생성: `23f9e056b55ab547048be19ba510401f2f47b01b`
- rgbm-lab manifest 연결: `a888f129da84e3d1919cd1598e2216d26eabaeb2`
- KO 교차저장소 상속범위 명시: `b5ae7ae8d0ece879713045c8eb1b6c50e612ace4`
- EN 교차저장소 상속범위 명시: `8e5012049388338181fabd4a78b7741f06ada9f5`
- funding manifest 상속: `79a20eba42034bcb03bcd11c954ca9bbe4f768ea`
- Hyundai- manifest 상속: `cd2e0438cf652374443b4dd78bc5b9753b82d9ee`

각 대상은 쓰기 후 `fetch_file`로 재읽기 검증했다.

## rollback/recovery path
문제가 발견되면 새 자료를 삭제해 과거를 지우기보다 우선 manifest의 `role_reversal_governance` 포인터를 HOLD/비활성화하고, 직전 manifest 상태와 commit lineage를 이용해 복구한다. 거버넌스 문서는 provenance를 위해 archive/supersession 방식으로 보존한다.

## 남은 human decision gate
없음. 이번 변경은 사용자가 명시적으로 요청한 GitHub 자료실 역할반전 적용 범위 안의 governance/storage mutation이다.

## 미해결
- `rgbm-lab-improvements`와 `project-intersection-public`은 DOMAIN_MANIFEST가 확인되지 않았으므로 자동 적용하지 않았다. 이는 미적용/미확인이지 '적용 불필요' 판정이 아니다.
