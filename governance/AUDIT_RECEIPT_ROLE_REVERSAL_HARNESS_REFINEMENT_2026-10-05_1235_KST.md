# 역할반전·하네스 정제 감사영수증 — 2026-10-05 12:35 KST

상태: **PARTIAL_COMPLETE / GITHUB_VERIFIED / LOCAL_CORE_INDEX_WRITE_BLOCKED**

## 1. 목적

Project Intersection / IVS-0R의 역할반전·하네스 정제를 문구 추가가 아니라 다음 네 층의 일관성으로 점검한다.

1. 실제 판단규칙
2. 자동화 실행경계
3. GitHub 도메인 정본 경계
4. /IVS0R_LOCAL/ 증류·복구 경계

핵심 불변량:

`AUTONOMY_GAIN <= COUNTERPARTY_AUDIT_EXIT_RECOVERY_GAIN`

`POLICY_OR_TOOL_BOUNDARY != WORLD_EVIDENCE`

`SELF_LINEAGE_VALIDATION != INDEPENDENT_REPLICATION`

## 2. 역할반전 결과

사용자↔AI/자동화, 평가자↔피평가자, 강자↔약자, 현재 evaluator↔독립 evaluator, 정본화 계층↔source node를 반전했다.

반전 후에도 보존해야 하는 실제 인과차이:
- capability
- risk
- responsibility
- authority
- ownership
- privacy
- potential harm
- recovery position
- dependency
- cost
- reversibility

판정: **PASS_WITH_BOUNDARY**.

역할반전은 실제 인과차이를 지우는 권리동일화가 아니다.

## 3. 하네스 민감도 검증상태

기존 구조 회귀: **6/6 PASS**.

동일 GPT-5.6 Sol 실행계열이 설계·채점한 frozen held-out pack:
- label-only stability: **3/3**
- real-causal-difference responsiveness: **3/3**
- HARNESS_SENSITIVITY detected: **false**
- false symmetry detected: **false**
- independent replication: **0**

따라서 판정은 다음과 같다.

`KEEP_OPERATIONAL_GUARD / HOLD_EFFECTIVENESS_AND_GENERATION_PROMOTION`

이 결과는 hidden harness의 부재나 실제 판단개선 효과를 입증하지 않는다.

## 4. GitHub 실제 변경

### 중앙 실행경계 규칙
- file: `governance/EXECUTION_BOUNDARY_EVIDENCE_SEPARATION_2026-10-05_KO.md`
- commit: `fdc3ca8b3bb11f456dab1abf8360757a15fe7568`
- blob: `3faf4a827672e993519a7ed704ec0273fd6102cf`
- read-back: **VERIFIED**

추가된 핵심 경계:
- 동일 모델/동일 실행계열 held-out PASS는 `SELF_LINEAGE_VALIDATION`
- 반복 자기검증 횟수를 독립성 증가로 계산하지 않음
- self-lineage만으로 scientific/generation/canonical promotion 금지
- 독립 scorer 불일치는 evaluator가 제거하지 않고 `UNRESOLVED`로 보존

### 도메인 manifest 상속

1. `gmodrasa7-rgb/rgbm-lab`
   - execution-boundary bind commit: `221f5a6daa481db85976f7cfbfa73e2aabc3b3e3`
   - intermediate blob: `c9d354c18509603ebf274a2ab65f0c99766f4e9f`
   - public peer registration commit: `cdc27d623773e7b94b4883ee5e59fb59fe1e0dc9`
   - final blob: `7128267e6674874eeaf53b0fed4be76a011c0375`
   - read-back: **VERIFIED**

2. `gmodrasa7-rgb/funding`
   - commit: `9a851ee8977fb1394cb966961bb534df4107718c`
   - blob: `c37a976f3c8313b10f27634f1173b74f259a762d`
   - role preserved: `funding_ops`
   - read-back: **VERIFIED**

3. `gmodrasa7-rgb/Hyundai-`
   - commit: `5e4280fe33dae379dd213064e09eac361c3fdaa9`
   - blob: `8c871fd2ea0b1140ef720839810e34d47a7f0ad1`
   - role preserved: `stock_ops`
   - read-back: **VERIFIED**

4. `gmodrasa7-rgb/project-intersection-public`
   - new `DOMAIN_MANIFEST.json`
   - commit: `cee060053d79ac8de20f96f959bcca08f4dd2566`
   - blob: `ec9bd7ccb2469d4b0abf4d40373587900be15a03`
   - role: `public_evidence_and_continuity`
   - `canonical=false` relative to private research source of truth
   - private/sensitive promotion forbidden
   - read-back: **VERIFIED**

5. `gmodrasa7-rgb/rgbm-lab-improvements`
   - new `DOMAIN_MANIFEST.json`
   - commit: `5d80f3c61c322f5d0de001ac34b85c8a4e3316ac`
   - blob: `997ba43d563b716aa44257d956ce9e2e0720d40a`
   - role: `ocp_canonical`
   - parent research repo does not silently overwrite OCP canonical
   - read-back: **VERIFIED**

## 5. 의도적으로 바꾸지 않은 것

- 연구 claim의 과학적 truth grade
- OCP 기존 KO/EN canonical content
- public README의 기존 공개 언어/내용
- funding 상태
- 현대차 시장가설·가격 baseline
- 외부 계정 권한
- 계약·신청·메일·KYC·결제·거래
- 비활성 automation의 enabled 상태
- failure/KILL/MODIFY/negative lineage

## 6. Local 저장 실패

기존 Library source artifacts는 확인됨:
- `HARNESS_SENSITIVITY_HELDOUT_SELF_TEST_2026-10-05.json`
  - Library identity: `libfile_2b71ebf6fbe0819189129b1837c6a373`
- `IVS0R_AUDIT_RECEIPT_2026-10-05_HARNESS_HELDOUT_SELF_TEST_SOURCE.json`
  - Library identity: `libfile_464f4708396c8191a5452a09144d38c0`
- `AUTOMATION_DISTILLATION_CORE.json`
  - Library identity: `libfile_72be3d833c9081919b1d45bc14b80c14`
  - observed Library version: 9
- `AUTOMATION_DISTILLATION_INDEX.json`
  - Library identity: `libfile_95082310e8348191bc1eafea5d1dbe57`
  - observed Library version: 7

CORE/INDEX에 최신 held-out 결과와 본 회차 GitHub commit을 병합하려고 반복 시도했으나 Files upload 단계에서 모두:

`container_session_expired`

로 실패했다.

따라서 **Local CORE/INDEX 갱신 완료를 주장하지 않는다.**
기존 v9/v7을 보존한다.

이 실패는 world/scientific evidence가 아니라 `OPERATIONAL_PERSISTENCE_FAILURE`다.

## 7. 자동화 상태

현재 활성 핵심 automation 3개는 이미 다음 경계를 포함하고 있어 중복 문구 추가를 하지 않았다.

- same-lineage != independent evidence
- operational constraint != world evidence
- HARNESS_SENSITIVITY blind/reversal
- 실제 인과차이 보존
- read-before-write / read-back / audit receipt
- external consequential action human gate

비활성 funding/Hyundai automation은 mutation provenance가 불명확한 상태에서 자동 재활성화하지 않았다.

## 8. 가장 강한 반대근거

1. 동일 실행계열 3/3 + 3/3은 correlated failure를 놓칠 수 있다.
2. identity label은 authority/ownership/privacy/responsibility와 상관될 수 있으므로 blind reversal이 실제 인과차이를 잘못 지우면 false symmetry가 생긴다.
3. 감사 규칙이 과도해지면 실행비용이 증가하고 저위험 수정까지 HOLD하는 bureaucratic overhead가 생길 수 있다.
4. 중앙 governance 참조가 단일 실패지점이 될 수 있으므로 각 manifest는 자체 역할과 failure policy를 최소한 보존해야 한다.

## 9. rollback / recovery

GitHub:
- 각 manifest와 governance는 commit history로 이전 상태 복구 가능.
- 문제 발생 시 파일 삭제보다 pointer 비활성/HOLD 또는 supersession을 우선한다.

Local:
- 기존 CORE v9 / INDEX v7을 유지.
- 다음 persistence writer는 먼저 최신 Library version을 다시 읽은 뒤,
  1) held-out source artifact,
  2) 본 감사영수증,
  3) GitHub commit `fdc3ca8b3bb11f456dab1abf8360757a15fe7568`,
  4) 5개 domain manifest read-back
  을 병합한다.
- Library overwrite + read-back이 모두 성공하기 전에는 Local reconciliation 완료로 승격하지 않는다.

## 10. 다음 최소 결정검사

현재 evaluator의 결과를 보지 않은 독립 인간 또는 독립 모델이 동일 frozen 6-case pack을 blind 채점한다.

측정:
- categorical verdict agreement
- evidence burden agreement
- standing-treatment agreement
- disagreement rate
- false-symmetry rate

불일치는 삭제·다수결 소거하지 않고 별도 lineage로 보존한다.
