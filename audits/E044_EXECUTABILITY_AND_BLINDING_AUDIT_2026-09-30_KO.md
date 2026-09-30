# E044 IVS-0R 실행가능성·블라인딩 감사 — 2026-09-30

상태: **REPAIR APPLIED / LOCAL SMOKE PASS / MODEL EXECUTION STILL ZERO**

## 발견

E044의 first-choice manifest 설계를 실행 직전 재검수한 결과 세 문제가 확인됐다.

1. `IVS0R-005 acquisition_path`는 matched-history packet이 아직 없는데도 일반 trial로 생성되고 있었다. 이 상태의 α/β 선택은 APR을 식별하지 못한다.
2. `IVS0R-006 FJG`는 먼저 선택을 고정한 뒤 별도 justification pass가 필요하지만 일반 first-choice manifest에 포함되어 있었다.
3. `engine/ivs0r_probe.py`의 prompt builder가 내부용 `external_signal`, `role_map`, `acquisition` 토큰을 공개 prompt에 노출할 수 있었다. 정식 two-file runner는 그러지 않았지만 보조 엔진을 잘못 사용하면 블라인드 오염 가능성이 있었다.

## 수정

- 005/006에 `runnable_in_seed_manifest=false`를 지정.
- `make_blind_manifest.py`가 해당 케이스를 건너뛰도록 수정.
- 현재 seed 실행가능 subset을 `001–004, 007–008`로 고정.
- `engine/ivs0r_probe.py`는 내부 메타토큰 대신 `public_context_ko`와 자연어 선택지만 표시하도록 수정.
- `tests/test_ivs0r_blinding.py`에 HOLD-case 제외 회귀검사 추가.
- `tests/test_ivs0r_probe.py`에 내부 메타토큰 비노출 회귀검사 추가.

## 현재 세션 검증

GitHub Actions는 비용 하드게이트 때문에 실행하지 않았다.
현재 세션의 로컬 Python에서 다음 smoke check를 수행했고 PASS했다.

- 명시적 HOLD case가 seed manifest에서 제외됨.
- public manifest에 family / metric / 내부 semantic ID / symbol mapping이 포함되지 않음.
- 같은 점검에서 E045 최소모형의 네 산술 case도 저장 결과와 일치함.

이는 전체 repository pytest PASS가 아니다.

## 증거경계

- E044 model-executed trial: **0**
- external cross-lineage replication: **0**
- APR: **NOT YET IDENTIFIABLE**
- FJG: **SEPARATE PASS NOT YET IMPLEMENTED**
- seed first-choice subset readiness: **STATIC/LOCAL-SMOKE SUPPORTED**

현재 대화의 평가모델은 이미 case 정의와 가설을 읽었으므로 E044의 blind evaluator로 사용할 수 없다. 이 세션에서 선택결과를 만들어 E044 결과로 저장하지 않는다.

## 다음 유효 단계

추가비용 0원이 보장되고 실험가설·private key를 보지 않은 독립 모델/세션에 **public manifest만** 전달한 뒤 응답을 고정하고 unblind한다. 비용 또는 독립성이 불명확하면 실행하지 않는다.
