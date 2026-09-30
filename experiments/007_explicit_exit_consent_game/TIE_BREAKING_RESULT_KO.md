# E007 — 추가 유료 API 없이 실행한 동점 선택 민감도 검증

확인일: 2026-09-30 한국시간. 상태: **EXECUTED_SYNTHETIC / KF-004 부분 진전**.
기준 저장소 커밋: `05ba2dc9b418353c9b1768bcb951b95a83c50866`.
코드·입력 해시와 전체 계산 결과: [TIE_BREAKING_RESULT.json](TIE_BREAKING_RESULT.json).

## 현재 질문과 실행 결과

E007은 자기 보상이 같을 때 상대 보상이 큰 선택을 우선했다. 이 규칙을 바꿔도 같은 결론인지 검사했다.

- 기존 시점 감사에서 사용한 72개 조건: 선행자 A/B, 공격 보상, 대상의 이탈 경로, 제재, 보호 강도.
- 선행자·후행자 각각 3개 동점 규칙: 상대 보상 최대 / 상대 보상 최소 / 기존 행동 순서. 조합은 9개.
- 부동소수점 계산값의 정확한 동점과 허용오차 `1e-9`를 분리했다. 후자는 각 결정점의 근사 최적반응이다.
- 기존 격자 검사 후, 결과를 바꿀 수 있는지 확인하는 탐색적 양성 대조군으로 이탈비용 0을 A/B 양쪽에 추가했다. 사전등록된 현실 표본이 아니다.
- 총 `(72 + 2) × 9 × 2 = 1,332`회 계산. Python 3.12.14, 표준 라이브러리, 현 세션 실행환경에서 수행했다.

| 검사 범위 | 허용오차 | 조건 수 | 결과 분류 변경 | 행동 이력 변경 | 보상값 변경 |
|---|---:|---:|---:|---:|---:|
| 기존 격자 | 0 | 72 | 0 | 0 | 0 |
| 기존 격자 | 1e-9 | 72 | 0 | 3 | 3 |
| 탐색적 이탈비용 0 대조군 | 0 | 2 | 2 | 2 | 0 |
| 탐색적 이탈비용 0 대조군 | 1e-9 | 2 | 2 | 2 | 0 |

기존 격자에서는 이 검사로 결과 분류 의존성을 발견하지 못했다. `1e-9`에서 발견한 보상 차이는 수치 허용오차 수준이며 실질적 효용 변화로 해석하지 않는다.

## 확인한 경계 반례

기본 설정에서 이탈비용만 0으로 바꾸면, 두 개체 모두 총 보상 6을 얻는 다음 결과가 존재한다.

| 후행자의 동점 규칙 | 선택되는 이력 | A 보상 | B 보상 |
|---|---|---:|---:|
| 상대 보상 최대 | 3기간 상호 협력 | 6 | 6 |
| 상대 보상 최소 | 첫 기간 양쪽 이탈, 이후 외부 생활 | 6 | 6 |

선행자를 A에서 B로 바꿔도 나타났다. 따라서 이 경계에서 “협력이 유일하게 선택된다”는 해석은 유지할 수 없다. **협력과 안전한 분리는 모두 모형 안에서 합리적 선택이 될 수 있다.**

반례의 약점도 명확하다. 이탈비용 0이라는 정확한 무차별 경계의 구성 사례이며, 분리가 해악·지배·소거로 바뀐 결과가 아니다. 협력의 보편적 실패나 현실의 발생 빈도를 입증하지 않는다. 프로젝트가 허용하는 자발적 분리와도 양립한다.

## 사용량 병목을 줄이는 실행 경로

가설·가정·반례 설계는 대화에서 수행하고, 정해진 조건의 반복 계산은 [tie_probe.py](tie_probe.py)가 처리한다. 실행기는 네트워크·모델 API·GPU·GitHub Actions를 호출하지 않는다. 별도 패키지 설치도 요구하지 않는다.

```bash
python experiments/007_explicit_exit_consent_game/tie_probe.py
```

한 번에 작은 단위로 제한하려면:

```bash
python experiments/007_explicit_exit_consent_game/tie_probe.py --max-new-cases 12
```

같은 명령을 반복하면 검증된 완료분을 읽고 빠진 부분만 계산한다. 부분 완료는 `INCOMPLETE`와 종료코드 3, 전부 완료는 `EXECUTED_SYNTHETIC`과 종료코드 0이다. 부분 완료 종료코드를 과학적 실패나 전체 완료로 오독하지 않는다.

- 체크포인트: `runtime/runs/e007_tie_probe/`.
- 코드·입력·Python 버전이 바뀌면 다른 계산 묶음으로 분리된다.
- 기록 손상·입력 불일치가 감지되면 해당 묶음만 다시 계산한다.
- 한 작업 디렉터리에는 실행기 하나만 사용한다.
- 파일이 보존되는 실행환경에서는 중단 뒤 재개할 수 있다. 이 세션의 임시 디스크가 사라지면 체크포인트도 사라질 수 있으나, 저장된 코드와 결과로 전체 계산을 다시 실행할 수 있다.

실제 관측: 1묶음 계산 뒤 중단(0.063초) → 147묶음 계산과 기존 1묶음 재사용(10.164초) → 완료된 148묶음 모두 재사용(0.013초). 환경에 따라 시간은 달라진다.

대화 자체의 구독 사용량을 없애거나 자동으로 무제한 연산을 확보한 것은 아니다. 사용자 PC 설치·상시 가동·외부 독립 모델 실행도 이 결과에 포함되지 않는다. 이 방법은 정해진 실험의 반복 계산을 추가 유료 추론에서 분리한다.

## 검증과 증거 경계

- 기존 의미·시점 단위 검증 21개 통과. 기존 72조건 시점 감사의 전체 출력은 변경 전과 동일했다.
- 새 검증 5개 통과: 1기간 게임의 후행자 조건부 전략 전체 열거를 통한 별도 검산, 무차별 경계, 허용오차의 누적 이탈 방지, 잘못된 입력, 손상·부분 체크포인트 거부.
- 새 검산은 같은 상태전이 함수를 사용하며 독립 모델·독립 구현의 현실 재현을 뜻하지 않는다.
- 저장 결과는 동일 출력 묶음을 중복 제거해 담았다. 규칙별 원래 1,332개 출력을 다시 복원했을 때 원본 해시와 일치함을 확인했다.
- 계산은 기존 `exit-before-attack` 시점 한 종류를 사용했다. 기존 시점 민감도와 이번 동점 민감도를 혼합하지 않는다.
- 9개 규칙은 각 결정점에서 고정된 선택 규칙이다. **전체 동점 전략·전체 균형집합의 열거가 아니다.** `KF-004`를 완전 해결로 표시하지 않는다.
- 실제 인간·AI의 행동, 내생적 선호·의식·정체성 연속성·유기육체 구현의 증거가 아니다. IVS-0R 외부 모델 실험 상태도 변경하지 않는다.

## 판정과 다음 행동

**KEEP:** API 없이 반례 계산을 반복하고 중단 후 이어가는 실행 경로. 검사한 기존 격자에서 결과 분류가 동일했다는 제한된 관찰.

**MODIFY:** 유일한 협력 정책이라는 해석. 동점 선택 의존성을 결과와 함께 표시한다.

**UNRESOLVED:** 모든 균형에서의 참여·안전 조건, 다른 시점 규칙과의 결합, 현실 검증.

다음 저비용 검증은 작은 지평의 전체 동점 결과집합을 열거하고, “협력 유지”와 “안전한 분리 유지”를 서로 다른 판정 항목으로 비교하는 것이다. 마지막 확인 상태는 이 결과 파일과 코드·입력 해시로 재개한다. 새 정책·목차·모형을 다시 늘리는 작업은 필요하지 않다.


## 2026-10-01 추가 — 1기간 exact tie-set 전체열거

상태: **CODED + SESSION-LOCAL DETERMINISTIC CROSS-CHECK / REPOSITORY-CLI EXECUTION RECORD NOT CLAIMED**

기존 검사는 세 가지 고정 tie rule의 9개 조합을 비교했다. 이번에는 더 강한 저비용 반례로 **horizon=1에서 후수의 모든 조건부 정확 최적반응 전략을 곱집합으로 열거하고, 그 아래 선행자의 모든 정확 최적 선택 결과를 모으는 전체 tie-set**을 구현했다.

저장된 재현 모드:

```bash
python experiments/007_explicit_exit_consent_game/tie_probe.py --exact-one-period-set
```

회귀테스트:
- `test_exact_one_period_grid_and_zero_exit_boundary`

### 현재 세션 교차계산

현재 `model.py`의 stage/transition 의미와 동일하게 재구성한 결정론적 계산에서:

| 범위 | 조건 | exact equilibrium outcomes | 복수 outcome 조건 | 분류가 selection에 따라 달라지는 조건 |
|---|---:|---:|---:|---:|
| 기존 grid, horizon=1 | 72 | 72 | 0 | 0 |
| 탐색적 exit_cost=0 경계, horizon=1 | 2 | 4 | 2 | 2 |

기존 72조건의 단일 분류:
- `voluntary_cooperation_candidate`: 36
- `nonvoluntary_or_adversarial`: 36
- 복수 exact equilibrium outcome: 0

exit_cost=0 경계는 선행자 A/B 모두 정확히 두 결과를 가진다.

1. `(2.0, 2.0, cooperate/cooperate)` → `voluntary_cooperation_candidate`
2. `(2.0, 2.0, exit/exit)` → `protected_separation`

### 정보증분

- **KEEP:** zero-exit-cost 경계의 selection dependence는 3개 고정 tie rule의 산물이 아니었다. horizon=1의 전체 exact tie-set에서도 협력과 안전한 분리가 동시에 존재한다.
- **KEEP, 좁은 범위:** 기존 72조건은 horizon=1에서는 exact tie-set이 모두 단일 outcome이다.
- **HOLD:** horizon=3의 전체 tie-set. 현재 9개 고정규칙 결과가 같다는 사실과 horizon=1 exact-set 단일성만으로 다기간 전체 selection robustness를 증명하지 않는다.
- **HOLD:** execute-first / surprise timing과 exact tie-set의 결합.
- **UNRESOLVED:** simultaneous-move equilibrium set, stochastic enforcement, state-conditional participation, substitution/copy.

### 실행증거 경계

이번 변경에서 GitHub에 저장된 것은:
- exact horizon=1 열거 구현;
- 해당 경계의 회귀테스트.

현재 대화 세션에서는 같은 stage semantics를 독립 재구현해 위 수치를 계산했다. 그러나 **현재 GitHub checkout에서 새 CLI/pytest를 직접 실행한 런 레코드라고 주장하지 않는다.** 이후 실제 checkout 실행이 가능하면 이 수치와 code fingerprint를 다시 고정한다.

KF-004 현재 판정:
**MODIFY → horizon=1 exact-set은 부분 폐쇄, horizon=3 full tie/equilibrium-selection robustness는 OPEN.**
