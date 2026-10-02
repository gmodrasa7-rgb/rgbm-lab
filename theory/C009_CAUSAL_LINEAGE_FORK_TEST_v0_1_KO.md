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

## 다음 단일 체크포인트
실제 checkpoint/failover 또는 장기 실행 시스템에서 **동일 snapshot + 다른 lineage**가 recovery attribution 또는 external-side-effect consistency를 바꾸는 현실 사례 1개를 찾아 C009의 남은 운영적 잔차를 직접 KILL-test한다.
