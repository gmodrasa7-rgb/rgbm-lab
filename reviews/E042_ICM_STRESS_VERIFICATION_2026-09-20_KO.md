# E042 ICM 통합 스트레스 모델 검증 기록 — 2026-09-20 — 한글 원본1

## 저장 검수
- 모델: `experiments/042_icm_integrated_stress/e042_icm_stress.py`
- 명세: `experiments/042_icm_integrated_stress/MODEL_SPEC.json`
- 결과: `experiments/042_icm_integrated_stress/RESULT_KO.md` / `RESULT_EN.md`
- 실행기록: `experiments/042_icm_integrated_stress/RUN_RECORD.json`

저장된 코드 blob SHA: `4e1432d80d6d6dd92a0a4058d9ba397604ea72f8`.

저장된 코드에서 다음을 다시 확인:
- seed 20260920
- architecture당 5,000 trial
- A/B/C 단일통제 의존 파라미터 존재
- hard-floor 판정 함수 존재
- ICM Capture Gap 계산 존재
- S0~S5 전 시나리오 존재
- `real_world_inference=False`

## 외부 실행
GitHub Actions는 사용하지 않았다.
실행 가능한 외부 환경에서 동일 코드 구조를 실행했다.

- 로컬 실행 스크립트 SHA-256: `4561d8b451c29bed65a57f19b88ca7043a683e55e8a2d5062dc035ad92109332`
- 집계 stdout SHA-256: `b1c5db9300ef0d8c38e5c7a8339de0d843f8bef37e55e468128545562c5bce04`

## 핵심 판정
- 모든 architecture는 S0에서 hard-floor PASS.
- A는 S1~S5에서 hard-floor FAIL.
- B는 S1/S2 PASS, S3 약 94.46% PASS, S4 FAIL, S5 PASS.
- C는 S1 약 39.08% PASS, S2/S3 PASS, S4 FAIL, S5 약 0.14% PASS.

따라서:
1. 정상상태 성능만으로 ICM을 판정하면 안 된다.
2. 복합충격 S4에서는 세 구조 모두 실패하므로 보편 안전구조 결론은 나오지 않는다.
3. S5에서 평균 restoration이 높아도 hard-floor가 회복되지 않을 수 있다.
4. hard floor와 weakest-node 우선 판정이 scalar 평균보다 추가 실패정보를 제공하는 synthetic 사례가 생성됐다.

## 현재 연구판정
- E042 측정도구: KEEP_AS_IDENTIFICATION_MODEL
- 현실 일반화: HOLD
- distributed superiority 일반명제: KILL
- ICM hard-floor threshold의 현실 calibration: UNRESOLVED
