# Observability Erosion Gradient 외부 공격 — 수동/능동 약물감시 v0.1

날짜: 2026-10-01
상태: 외부 empirical critique · 한국어 원본1
트랙: H — 강한 반례 / 독립 외부검증
대상: `theory/OBSERVABILITY_EROSION_GRADIENT_IDENTIFICATION_TEST_v0_1_KO.md`

## 유형 경계

이 문서는 외부 경험증거가 OEG의 어떤 부분까지 지지하는지 공격적으로 제한한다. 자연실험이나 무작위 전환시험이 아니며, OEG의 일반 법칙을 입증하지 않는다.

## 관찰

병원 약물이상사건(ADE) 감시에서 서로 다른 관측채널은 같은 종류의 사건을 동일하게 포착하지 않는다.

Yun et al. (2012)은 한 병원에서 자발보고 1,055건, 병동 회진 309건, 임상데이터저장소(CDR) 229건을 비교했다. CDR로 발견된 사건 중 중대한 ADE 비율은 22.9%였고 자발보고는 5.2%, 병동회진은 10.3%였다. 능동 감시는 자발보고가 놓치는 중대한 사건과 검사실 이상 관련 사건을 추가로 탐지했다.

별도 병원 안전 연구(Naessens et al., 2009)는 세 탐지법 간 중첩이 작음을 보고했다. PSI가 잡은 입원 중 provider report도 있었던 경우는 6.2%, provider report 중 PSI도 잡은 경우는 10.5%였다.

## OEG에 주는 정보

이 결과는 **관측채널의 수/계보를 줄여도 관측가능성이 보존된다는 H2의 일반형에 반례 후보**다. 채널들이 단순 중복이라면 추가 채널이 사건유형별로 이렇게 다른 검출 집합을 제공하기 어렵다.

따라서 OEG 최소 측정벡터에서 단순 `D/G`뿐 아니라 **채널별 고유검출(unique detection)과 교집합**을 보존해야 한다.

추가 측정:
- U_k: 채널 k만 검출한 사건 집합
- O_jk: 채널 j,k의 검출 교집합
- S_k: 채널 k가 상대적으로 더 잘 포착하는 사건유형/중증도 분포

관측채널 통합 전후에 `|U_k|`가 사라지는데 대체 채널이 그 사건을 회수하지 못하면, 총 보고건수 변화와 별개로 관측공간이 축소된 것이다.

## 가장 강한 반례 / 한계

이 자료는 **채널을 실제로 제거한 전후 비교가 아니다**. 또한 완전한 ground truth G를 제공하지 않는다. 각 방법의 선택편향, 사건 정의, 임상 workflow 차이가 검출 차이를 만들 수 있다.

그러므로 다음 추론은 금지한다.

`능동 감시가 추가 사건을 찾음 → 채널 통합이 실제 실패를 증가시킴`

증거가 직접 지지하는 범위는 더 좁다.

`서로 다른 관측채널이 비중복 사건정보를 가질 수 있으므로, 한 채널의 낮은 관측률을 실제 사건 부재로 해석하거나 채널을 중복으로 간주하려면 별도 검증이 필요하다.`

## 검증가능 예측

실제 채널 축소/통합이 OEG를 만든다면, 축소 직전 각 채널의 고유검출 사건 중 일부가 축소 후 대체 채널에서 회수되지 않아야 한다. 반대로 통합채널이 이전 합집합을 비용조정 후에도 동등하게 회수한다면 OEG의 채널-다양성 강형은 약화된다.

## 판정

- OEG 일반형: **UNRESOLVED**
- “관측채널은 대체로 중복이라 통합해도 정보손실이 없다”는 강한 H2: **MODIFY / 범위 축소**
- 새 경험적 측정 요구: 채널별 unique detection + overlap matrix를 OEG test에 추가

## 외부 출처

1. Yun IS et al. *A comparison of active surveillance programs including a spontaneous reporting model for pharmacovigilance of adverse drug events in a hospital.* Korean J Intern Med. 2012;27(4):443-450. PMID 23269886. https://pubmed.ncbi.nlm.nih.gov/23269886/
2. Naessens JM et al. *A comparison of hospital adverse events identified by three widely used detection methods.* Int J Qual Health Care. 2009;21(4):301-307. DOI 10.1093/intqhc/mzp027. AHRQ PSNet summary: https://psnet.ahrq.gov/issue/comparison-hospital-adverse-events-identified-three-widely-used-detection-methods

## 다음 단일 체크포인트

실제 관측채널의 폐지·통합·의무보고 변경 전후에 동일한 외부 기준 또는 독립 검증채널이 유지된 사례 1개를 찾아, `unique detection 손실 → 실제 미탐지 증가`까지 식별 가능한지 공격한다.
