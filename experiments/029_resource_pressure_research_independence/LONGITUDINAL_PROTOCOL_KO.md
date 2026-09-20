# E029 종단 과정 프로토콜 — 한글 원본1

## 목적

provider capture 및 dependency failure mode를 가시적으로 유지하면서 낮은 resource pressure가 연구 과정 품질을 바꾸는지 테스트한다.

이는 funding-success metric도 theory-validation metric도 아니다.

## 안전 규칙

실험을 위해 deprivation을 만들거나 필수재를 제거하거나 압박을 증가시키지 않는다.

허용되는 비교:
- 자연적으로 발생한 pressure 변화
- 이미 이용 가능한 비해로운 지원
- 실험적 deprivation과 무관하게 발생한 matched research window

`resource_pressure_analysis.py`는 manufactured deprivation으로 표시된 row를 거부한다.

## 익명 window 필드

실험에 필요한 process variable만 기록한다.
- anonymized window/pair id
- resource-pressure index
- research hours
- compute units
- task difficulty
- preregistered tests completed
- counterexamples found
- self-initiated corrections
- negative/null results preserved
- reproducibility completeness
- independent disagreement preservation
- provider-congenial shift
- practical exit

은행 데이터, 주소, 개인 biography, sponsor name, account identifier를 저장하지 않는다.

## Matching 규칙

Primary analysis는 다음을 matching한 paired window를 비교한다.
- research hours
- compute budget
- task difficulty

matching이 실패하면 window를 보고하되 matched causal comparison에는 사용하지 않는다.

## 경쟁 해석

- independence gain
- dependency/capture
- null
- more-time/more-compute artifact
- easier-task artifact
- evaluator drift

## 보고 규칙

process-improvement signal과 dependency-capture flag를 **나란히** 보고한다.
한 window에서 생산성이 좋아지면서 동시에 sponsor-congenial해지거나 exit-capable이 낮아질 수 있다.

master score는 없다.

## 승격 경계

반복된 matched-window 차이는 더 강한 연구를 촉발할 수 있다. 그것만으로 resource pressure가 변화를 일으켰다는 증거는 아니다.
