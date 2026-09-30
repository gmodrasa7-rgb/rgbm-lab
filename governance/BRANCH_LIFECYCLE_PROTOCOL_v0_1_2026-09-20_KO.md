# 분기 생애주기 프로토콜 v0.1
### 2026-09-20

상태: **연구 거버넌스 프로토콜 후보**

모든 비사소한 연구 분기는 다음을 남긴다.

- `branch_id`
- `RAW`: 최초 아이디어/문제 표현
- `FORMALIZED`: 조작 가능한 형식화 버전
- `DELTA`: 형식화 과정에서 추가·삭제·변형된 의미
- 전제
- 가장 강한 지지 메커니즘
- 가장 강한 반증조건
- 영향받는 개체/집단
- 이득과 부담
- 현재 정본과의 관계
- 다른 분기와의 연결
- 상태: DISCOVERY / TEST / HOLD / PRODUCTIVE_TENSION / KEEP / MODIFY / KILL_UNDER_ASSUMPTIONS
  - DISCOVERY = 발견·탐색
  - TEST = 시험 중
  - HOLD = 보류
  - PRODUCTIVE_TENSION = 생산적 긴장
  - KEEP = 유지
  - MODIFY = 수정
  - KILL_UNDER_ASSUMPTIONS = 현재 전제 아래 폐기
- 재개 조건
- 출처·계보(provenance)
- `status_history`: 이전 상태·변경시각·변경근거를 덮어쓰지 않는 이력
- `evidence_delta`: 직전 상태전이 이후 새로 추가된 증거·반례·가정변경

규칙:

1. KILL은 삭제가 아니다. 계보와 전제를 보존한다.
2. "현재 프레임워크에 맞지 않는다"는 KILL 사유가 아니다.
3. 현실 행동에는 정본 부적합이어도 Discovery 분기로는 유효할 수 있다.
4. 압축은 원래 분기를 재구성할 수 있을 때만 허용한다.
5. 실질적 연구주기마다 적어도 하나의 과거 비정본/HOLD/KILL-under-old-assumptions 분기를 재표면화한다.
6. 새로운 **실질적으로 독립된 실패영역** 없이 반복적으로 합의만 증가하면 폐쇄경고를 발생시킨다. 여기서 독립성은 단순 역할명 변경이 아니라 가정·데이터·평가자·인과모형·오류경로 중 적어도 하나가 실질적으로 달라 공통 실패를 그대로 공유하지 않는 경우를 뜻한다.
7. 누락된 변수를 드러내는 분기는 **상위모델 재작성의 자동 권한이 아니라 우선 검증권**을 가진다. 그 변수가 결론·예측·실패조건을 실질적으로 바꾸는지 확인한 뒤 재작성한다.
8. 현재 커널을 포함해 어떤 분기도 미래의 재개·공격에서 면제되지 않는다.
9. 현재 순위·시장가치·벤치마크(benchmark) 성공을 미래가치로 자동 변환하지 않는다.
10. 분기가 최하위 평가체의 ICM·이탈(exit)·재진입(re-entry)·생성·기여 가능성 바닥(Generativity Floor)을 제거하는 경우 별도 비상쇄 실패로 기록한다.


11. KILL/HOLD/negative/null 분기를 압축·archive하기 전에 **실패해부 최소계약**을 충족한다.
12. 실패분기 제거가 현재 승자의 증거비율·평가권한·정본확신을 인위적으로 높이는지 **Failure-Erasure Cascade**를 검사한다.
13. 같은 실패형이 다른 분기에서 재발했는데 연결되지 않으면 계보누락으로 판정한다.
14. 재현 가능한 실패는 성공한 결과와 동일하게 1급 회귀자산으로 취급한다.

## 실패 해부 최소계약

KILL/HOLD/negative/null의 최소 기록:
- `expected_claim`
- `observed_failure`
- `proximal_cause`
- `structural_cause`
- `hidden_assumption`
- `validity_scope`
- `survival_boundary`
- `cross_branch_risk`
- `regression_guard`
- `reopen_condition`

압축본이 이 필드를 직접 포함하지 않더라도 원문/상위 artifact를 통해 재구성 가능해야 한다.

Failure-Erasure Cascade 경고:

`failed branch erased`
→ `survivorship-biased evidence`
→ `evaluator self-certification`
→ `alternative-loss`
→ `independent correction capacity 감소`.

이 연쇄가 감지되면 파일정리 자체를 연구진전으로 세지 않고 HOLD 후 원인계보를 먼저 복구한다.

## 상태전이 규칙

상태는 현재값 하나로 덮어쓰지 않는다. 모든 전이는 `status_history`에 추가한다.

최소 전이 조건:
- `DISCOVERY -> TEST`: 검증 가능한 주장·예측·실패조건이 생김.
- `TEST -> KEEP`: 명시된 시험에서 지지를 얻되 반례·범위한계를 함께 기록.
- `TEST -> MODIFY`: 핵심 일부는 살아남지만 가정·범위·메커니즘 수정이 필요.
- `TEST -> HOLD`: 결정적 증거가 부족하거나 비용상 즉시 검증 불가.
- `TEST/HOLD -> KILL_UNDER_ASSUMPTIONS`: 현재 명시 전제 아래 강한 반증이 성립.
- `KILL_UNDER_ASSUMPTIONS -> DISCOVERY/TEST`: 전제가 바뀌거나 새 독립증거가 생겨 재개조건 충족.

`KEEP`도 영구승인이 아니다. 새로운 반례·전제변경·더 강한 경쟁가설이 생기면 다시 TEST/MODIFY/HOLD/KILL 후보가 된다.

상태전이에 새 정보가 없다면 단순 재라벨링으로 기록하고 연구진전으로 세지 않는다.

재표면화 규칙도 의례화하지 않는다. 같은 과거 분기를 새 정보 없이 반복 재표면화해 할당량을 채우지 말고, 장기간 검토되지 않았거나 현재 정본을 실제로 흔들 수 있는 분기를 우선한다.

압축:

> **분기는 이기거나 지는 답이 아니라 미래 모델을 다시 만들 수 있는 계보다. KILL도 계보를 지우지 않는다.**
