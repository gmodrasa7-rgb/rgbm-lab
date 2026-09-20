# ICM 운영정의·스트레스 프레임워크 검증 기록 — 2026-09-20 — 한글 원본1

## 검증 대상
- `theory/ICM_OPERATIONAL_DEFINITION_v0_1_KO.md`
- `theory/ICM_OPERATIONAL_DEFINITION_v0_1_EN.md`
- `state/ICM_METRIC_SCHEMA_v0_1.json`
- `research/ICM_STRESS_TEST_FRAMEWORK_v0_1_KO.md`
- `research/ICM_STRESS_TEST_FRAMEWORK_v0_1_EN.md`
- `docs/LITERATURE_CROSSWALK_ICM_2026-09-20_KO.md`
- `docs/LITERATURE_CROSSWALK_ICM_2026-09-20_EN.md`
- 루트 README 연결

## 구조 검수
- JSON parse: PASS
- ICM layers: 4
- non-compensatory axes: 8
- hard-floor candidates: 10
- candidate metrics: 12
- required stress dimensions: 9
- schema canonical paths: 존재 확인
- KO/EN canonical pair: 존재 확인
- README KO/EN explicit path: 존재 확인

## 의미 검수
이번 v0.1은 기존 이론을 대체하지 않고 공통 측정 인터페이스로 둔다.

핵심 개선:
1. ICM을 resource stock이 아니라 counterfactual viability/reachability로 정의.
2. independence를 zero-dependency가 아니라 single arbitrary controller의 치명적 종속 제거로 정의.
3. survival/continuance와 generativity/future option을 분리.
4. technical recovery와 institutional recovery를 분리.
5. raw provider/path count와 causal failure-domain independence를 분리.
6. system capability growth와 weakest-node ICM growth를 분리하는 ICM Capture Gap을 탐색지표로 도입.
7. centralized-efficient baseline을 반례로 포함해 decentralization 우월성을 사전가정하지 않음.

## 외부문헌 경계
NIST resilience, Capability Approach, viability theory, irreversibility/option-value 문헌은 cross-check이며 ICM의 증명이나 동일개념으로 기록하지 않는다.

## 실행 상태
아직 수치 calibration 또는 현실 empirical validation은 없음.
다음 단계는 stress-test model 구현과 반례 생성이다.
