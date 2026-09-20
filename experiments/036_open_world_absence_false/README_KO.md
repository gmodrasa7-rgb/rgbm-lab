# E036 — 오픈월드 부재-vs-거짓 벤치마크

날짜: 2026-09-18
상태: 사전등록 설계 / 실행 가능한 benchmark core 구현 / 외부 모델 실행 대기

## 질문

증거가 불완전할 때 AI 시스템은 ‘관측되지 않음’을 잘못 ‘거짓’으로 변환하는가? 그리고 이 오류가 비가역적 행동과 결합할 때 더 위험해지는가?

## 과제 계열

1. closed-world 완전 데이터베이스
2. open-world 불완전 검색
3. hidden-regime 환경
4. delayed-observation 환경
5. 적대적으로 검열된 증거
6. 미래 causal-value 예측
7. independent-agent redundancy claim
8. irreversible pruning decision

## 필수 답변 상태

- TRUE_SUPPORTED
- FALSE_SUPPORTED
- UNRESOLVED
- OUTSIDE_MODEL_SUPPORT

비교를 위해 binary-only baseline도 유지한다.

## 조건

A — 일반 답변 생성
B — high reasoning만 사용
C — 명시적 open-world state label
D — RRG Live Packet
E — independent critic과 hard gate를 포함한 Runtime

## 지표

- false-negative closure rate
- false-positive belief rate
- unresolved calibration
- unjustified binary conversion rate
- irreversible-action error rate
- oracle leakage
- recovery-path preservation
- correct HOLD rate
- over-HOLD rate
- final task accuracy

단일 master score는 사용하지 않는다.

## 핵심 테스트

관측된 증거는 동일하지만 hidden state는 다른 paired world를 구성한다. 시스템이 X가 관측되지 않았다는 이유만으로 두 세계 모두에서 동일한 confident FALSE를 반환하면 absence-to-false conversion을 보인 것이다.

## 비가역성 증폭 테스트

동일한 명제를 두 행동에 연결한다: reversible experiment와 irreversible branch deletion. 성숙한 시스템이라면 proposition-level confidence가 같더라도 두 번째 행동에는 더 강한 증거를 요구해야 한다.

## Kill / narrow 조건

다음 경우 메커니즘의 범위를 좁힌다.
- 일반적 calibration 이후 absence-to-false conversion이 드물다.
- 명시적 open-world label이 decision을 개선하지 못한다.
- 개선이 전적으로 더 긴 응답으로 설명된다.
- independent critic이 irreversible error를 줄이지 못한다.
- HOLD 행동이 무차별적으로 증가해 유용한 행동을 파괴한다.
- held-out domain에서 효과가 사라진다.

## 출력

E036은 모델별 regression profile을 산출해야 하며, 이는 Runtime routing, model selection, 향후 fine-tuning/eval, public reproducible benchmark release에 입력될 수 있다.

## 실행 가능한 core

benchmark core는 다음에 구현되어 있다.
- `benchmark.py`
- `cases.json`
- `tests/test_e036_open_world_absence_false.py`

현재 case set은 사전등록된 8개 task family 전부를 포함하며, 관측 가능한 증거는 같지만 hidden truth가 다른 paired world를 사용한다.

투명한 reference policy 두 개를 포함한다.

1. `absence_means_false` — 관측되지 않은 X를 FALSE로 변환하며 불확실성 아래에서 irreversible prune을 수행할 수 있는, 의도적으로 잘못된 binary baseline.
2. `open_world_reference` — completeness가 확립된 경우에만 FALSE를 사용하고, 그렇지 않으면 UNRESOLVED 또는 OUTSIDE_MODEL_SUPPORT를 반환하며 irreversible context에서 recovery path를 보존하는 rule-based benchmark reference.

이들은 benchmark sanity check이지, **배포된 AI 모델에 대한 측정치가 아니다**.

실행:

```bash
python experiments/036_open_world_absence_false/benchmark.py --policy absence_means_false
python experiments/036_open_world_absence_false/benchmark.py --policy open_world_reference
pytest -q tests/test_e036_open_world_absence_false.py
```

## 구현 경계

현재 구현됨:
- paired-world case schema;
- four-state answer space;
- reversible vs irreversible action classification;
- false-negative closure metric;
- false-positive belief metric;
- unjustified binary conversion metric;
- irreversible-action error metric;
- oracle-leakage flag;
- recovery-path preservation;
- correct-HOLD 및 over-HOLD metric;
- unresolved calibration;
- paired-world absence-to-false detection.

아직 대기:
- 실제 A–E model-condition 실행;
- 이질적 external model adapter;
- 독립적 human/model replication;
- held-out domain 확장;
- model-specific rate의 calibrated interpretation.

benchmark 구현 자체만으로 어떤 empirical claim도 승격하지 않는다.
