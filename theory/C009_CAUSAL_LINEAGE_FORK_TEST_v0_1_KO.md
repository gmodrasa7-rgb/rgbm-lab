# C009 인과 계보 분기 최소 실험 v0.1

날짜: 2026-10-01
상태: 원자 실험설계 / 한국어 원본1
연결: C009

## 유형
운영적 연속성 측정 가설의 실험설계. 형이상학적 동일성이나 경험적 결과를 주장하지 않는다.

## 관찰
같은 시점의 상태 스냅샷 두 개는 과거 정보가 같아도 이후 서로 다른 입력을 받으면 서로 다른 경로로 진행될 수 있다.

## 가설
정보 유사성만으로는 계속 실행된 분기와 같은 상태에서 시작한 후속 분기를 항상 구분할 수 없다. 연속성 민감 과제에서는 인과 계보를 별도 변수로 둘 때 추가 측정가치가 생길 수 있다.

## 경쟁가설
충분히 완전한 스냅샷이면 운영적으로 필요한 것은 모두 보존된다. 계보 변수는 추가 예측·복구 정보를 주지 않는다.

## 강한 반례
두 분기를 바꿔도 사전등록된 모든 운영 과제의 결과가 같고 계보 변수가 추가 예측력을 주지 않는다면, 해당 과제에서 계보 변수는 중복이다.

## 최소 fork test
동일 상태 S(t)에서 다음을 비교한다.
- L0: 기존 분기 계속 실행.
- L1: 기존 분기 계속 + 동일 상태의 별도 분기 생성 후 격리.
- L2: 기존 분기 중단 + 동일 상태의 후속 분기가 인터페이스 인계.
- L3: 두 분기를 동시에 실행하고 이후 입력을 다르게 제공.

초기 상태·정보·도구 접근을 가능한 한 맞춘다.

측정:
1. InformationValue — 과거 정보 보존.
2. CausalContinuityValue — 직전 상태에서 이어지는 상태전이 경로.
3. IndependentAgencyValue — 분기 후 독립 수정 가능성.
4. FutureTrajectoryValue — 이후 경험으로 생기는 경로 차이.
5. RecoveryAttribution — 장애 후 어떤 경로가 복구되었는지 식별 가능성.

## 예측
가설이 유효한 과제에서는 L2가 InformationValue에서 L0와 같아도 CausalContinuityValue 또는 RecoveryAttribution에서 구별될 수 있다. L3에서는 시간이 지나며 FutureTrajectoryValue가 분리된다.

경쟁가설이 강하면 계보 변수를 제거해도 사전등록 운영 과제의 예측·복구 성능이 변하지 않아야 한다.

## 판정
- KILL: 다양한 연속성 민감 과제에서 계보 변수가 추가 정보를 반복적으로 주지 못함.
- MODIFY: 일부 과제에서만 추가 정보가 있고 조건을 좁힐 수 있음.
- KEEP(조건부): 상태와 정보를 맞춘 뒤에도 계보가 재현 가능한 추가 정보를 제공함.
- 현재: **UNRESOLVED**.

이 실험은 copy=identity 또는 copy≠identity를 증명하지 않는다. 검증 대상은 더 좁다. **스냅샷 동일성만으로 운영적 연속성 보존을 충분히 판정할 수 있는가**이다.


## 2026-10-02 외부 반례/경계 업데이트 — DBS 정체성 대리변수

증거유형: 외부 문헌 기반 negative/identifiability boundary. C009의 운영적 계보가설을 직접 검증한 결과는 아니다.

관찰:
- Gilbert·Viaña·Ineichen의 문헌검토는 1,535편 이상을 검토했지만 DBS가 personality/identity/agency/authenticity/autonomy/self 변화를 유발한다는 주장에 비해 이를 직접 뒷받침하는 1차 경험연구가 매우 부족하다고 판정했다.
- Pugh의 후속 개념분석은 DBS 후 관찰되는 행동·정서·성향 변화와 personality/identity/autonomy/authenticity/agency/self를 하나의 결과변수처럼 묶는 것을 경계하며 개념별 분리를 요구한다.

판정:
- **KILL(좁은 대리변수 강형)**: “점진적이거나 일부 가역적인 신경개입이라는 사실만으로 causal lineage 보존 또는 numerical identity를 판별할 수 있다.”
- **C009 본체: UNRESOLVED 유지.** 위 문헌은 스냅샷 동일성 대 인과계보의 추가 운영가치를 직접 비교하지 않는다.
- 점진성·가역성은 의료안전, 적응, rollback의 변수일 수 있으나 numerical identity의 경험적 판별기로 승격하지 않는다.
- 행동·성격·자기보고 변화 역시 causal lineage 또는 numerical identity와 동일시하지 않는다.

출처:
- Gilbert F, Viaña JNM, Ineichen C. “Deflating the ‘DBS causes personality changes’ bubble.” Neuroethics. DOI: 10.1007/s12152-018-9373-8.
- Pugh J. “Clarifying the Normative Significance of ‘Personality Changes’ Following Deep Brain Stimulation.” Science and Engineering Ethics 26 (2020):1655–1680. DOI: 10.1007/s11948-020-00207-3.


## 2026-10-02 현실 시스템 KILL-test — snapshot 밖 external effect

증거유형: 운영 시스템 문서 기반 mechanism/operational evidence. 인간의 수적 동일성에 대한 증거가 아니다.

### 관찰
Apache Flink의 fault-tolerance 문서는 checkpoint 복구가 source를 되감아 입력을 재생하며, exactly-once가 우선 보장하는 것은 managed state에 대한 효과라고 명시한다. end-to-end exactly-once가 되려면 source가 replayable이어야 하고 sink가 transactional 또는 idempotent여야 한다. 즉 내부 snapshot/state가 같아도 외부 sink에 이미 commit된 효과가 snapshot 경계 밖에 있으면 복구 결과의 중복/불일치 가능성이 남는다.

### 경쟁가설
운영상 필요한 모든 외부효과와 commit 상태가 snapshot/transaction domain 안에 완전히 포함된다면 별도 추상적 lineage 변수는 필요 없다. 완전한 상태+입력 위치+commit metadata가 충분할 수 있다.

### 판정
- **MODIFY/NARROW (C009 운영적 잔차)**: “causal lineage 그 자체가 항상 추가정보를 준다”는 강형은 지지되지 않는다.
- 살아남는 최소구조는 **recovery-relevant causal history가 현재 snapshot에 충분히 표현되지 않은 open external-effect boundary에서 provenance/commit history가 추가정보를 준다**이다.
- 반대로 외부효과가 transactional/idempotent하게 닫혀 있고 필요한 commit metadata가 상태에 포함되면 별도 lineage 변수는 중복일 수 있다.
- numerical identity/copy 동일성에는 증거를 추가하지 않는다.

### 검증가능 예측
동일한 내부 snapshot S에서 외부 sink의 commit history만 다르게 만든 두 복구분기를 비교한다.
1. non-transactional/non-idempotent sink에서는 replay 후 외부결과가 갈라질 수 있다.
2. transactional/idempotent sink와 완전한 commit metadata 조건에서는 그 차이가 사라져야 한다.
후자가 반복 재현되면 C009의 운영 claim은 ‘lineage’가 아니라 **state-boundary completeness / external-effect provenance** 문제로 더 축소한다.

### 출처
- Apache Flink, Fault Tolerance via State Snapshots: exactly-once state recovery와 end-to-end 조건(source replayable, sink transactional/idempotent).
  https://nightlies.apache.org/flink/flink-docs-release-1.17/docs/learn-flink/fault_tolerance/
- Apache Flink, Stateful Stream Processing: checkpoint alignment을 생략하면 restore 시 일부 record가 중복될 수 있음을 설명.
  https://nightlies.apache.org/flink/flink-docs-release-1.12/concepts/stateful-stream-processing.html

## 다음 단일 체크포인트
동일 내부 snapshot에서 **외부 commit history만 다르게 통제한 failure-injection 실험**의 실제 측정자료를 찾아, transactional/idempotent closure가 lineage 추가정보를 제거하는지 확인한다.
