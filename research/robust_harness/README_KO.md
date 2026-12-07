# Project Intersection 연구 하네스 보완안 v1

상태: REVIEW CANDIDATE / 정본 승격 전 / 과학적 결과 아님

## 정본 실험 식별 경계 — 필독

비공개 정본 rgbm-lab과 공개 파생 project-intersection-public의 E008/E009는 번호가 같아도 실험 정의·코드·결과가 일치한다고 가정할 수 없다.

- 비공개 정본 E008: power-inversion governance benchmark.
- 비공개 정본 E009: unknown-stakeholder attack benchmark.
- 공개 파생 E008: dynamic power-reversal / long-horizon benchmark.
- 공개 파생 E009: Project-v3 정책 비교의 합성 후회값 결과(42.35% 악화).

이 디렉터리는 아래 방법론을 독립 검토하는 공용 보조 모듈이다. 현재 비공개 정본 E008/E009 코드에 직접 연결하거나 교체하지 않는다.

## 모듈

- spibb.py: tabular MDP batch count와 추정 전이/보상 모델을 입력받는 Pi_b-SPIBB 정책 반복 프로토타입.
- decpomdp.schema.json / validate_decpomdp.py: 유한 지평 tabular Dec-POMDP 입력 스키마와 의미적 완전성 검사.
- icm_core.py: 보수적 endpoint LP와 Hong et al. (2026) power-weighted interval core의 Banzhaf + max-min + LP bisection 구현.
- e008_decpomdp_toy_fixture.json: schema smoke fixture. 어떠한 E008 원래 시나리오나 실험 결과가 아니다.
- run_smoke.py: 세 모듈의 작은 장난감 입력 검증. E008/E009 결과를 실행하지 않는다.

## SPIBB 적용 경계

Laroche et al. (ICML 2019)의 Pi_b 제약은 표본이 적은 (s,a)의 기준선 확률을 보존한다. 이 코드는 tabular model-based policy iteration 프로토타입이다. n_min을 임의로 선택하면 논문 보장이 성립하지 않는다. theoretical_count_threshold는 논문 임계값 식을 계산하지만, 원 논문의 데이터·모델·보상 범위 등 가정과 실제 batch provenance를 별도 검증해야 한다.

공개 파생 E009의 현재 Project-v3 합성 시나리오 엔진은 이 코드가 요구하는 batch MDP transition data와 baseline policy가 아니다. 따라서 SPIBB를 기존 E009 결과에 적용하거나 42.35% 악화 결과를 대체할 수 없다. 새 MDP benchmark를 별도 사전등록할 때만 사용 가능하다.

## Dec-POMDP 적용 경계

스키마는 상태, 에이전트별 행동/관측, 초기분포, 전이확률, 개체별 보상, 공동관측 확률을 요구한다. validator는 확률합계 1과 모든 상태-공동행동 조합의 전이/보상/관측 커버리지를 검사한다. 입력 무결성 검사이지 최적 정책 계산이나 E008 성과 결과가 아니다.

공개 파생 E008의 16개 정성 사례를 수치화하려면 별도 사전등록·근거·매핑 규칙이 필요하다. 이 fixture를 실제 E008 입력으로 간주하지 않는다. Dec-POMDP 최적 정책 계산의 일반 유한 지평 문제는 NEXP-complete일 수 있어 대형 문제에 다항 시간 최적화를 약속하지 않는다.

## ICM / 구간값 코어

### Hong et al. (2026) 원식 기반 구현

solve_power_weighted_interval_core는 논문 Eqs. (8)-(10), (18)과 Section 3.3의 bisection을 구현한다.

1. weighted voting game에서 normalized Banzhaf swing-count power λ_i 계산.
2. 각 연합의 power λ_S를 해당 구성원 power의 산술평균으로 계산.
3. 고정 β마다 LP feasibility를 검사.
4. feasible lower bound / infeasible upper bound를 bisection으로 좁혀 max-min β를 근사.
5. LP residual을 별도로 재검증.

### 원 논문 내부의 적용 경계

논문 본문 일반식은 모든 proper coalition에 적용되는 것처럼 읽히지만, 3인 수치 예제는 두 명 이상 연합만의 양단 제약을 사용하고 singleton은 x_i ≥ v_lower({i})만 적용한다. singleton에 x_upper_i ≤ v_upper({i})까지 적용하면 논문 예제의 grand-coalition efficiency와 양립하지 않는다.

그래서 코드 기본값은 논문 수치 예제의 비-singleton 연합 관례를 재현하고, include_singleton_interval_constraints=True 옵션은 엄격한 전체 proper-coalition 해석을 별도로 시험한다. 두 해석의 결과 차이를 숨기지 않는다.

보수적 solve_conservative_interval_core는 endpoint robust sufficient test로 유지하며 논문 max-min 정식화와 동일하다고 주장하지 않는다. 유한 연합 열거는 2^n 규모이므로 플레이어 수가 커지면 별도 분리 오라클/구조 활용이 필요하다. 논문도 제약 수가 조합적으로 증가함을 언급한다.

## 실행

Python 3.11:
python -m pip install -r requirements-research.txt
python -m research.robust_harness.run_smoke
python -m pytest tests/test_research_harness.py -q

CI PASS는 코드/입력 구조 검사일 뿐 과학적 타당성·독립재현·현실 효과를 증명하지 않는다.

## 승격 조건

1. 정본 E008/E009와 공개 파생 E008/E009의 실험 식별자·계보 매핑 검토.
2. SPIBB 원 논문 가정과 batch data provenance 독립 검토.
3. Dec-POMDP의 실제 E008 사례 매핑을 별도 사전등록.
4. ICM 논문 예제 β≈0.2 재현 및 singleton 해석 차이 확인.
5. 독립 재현과 exact-head CI 전까지 REVIEW CANDIDATE 유지.
