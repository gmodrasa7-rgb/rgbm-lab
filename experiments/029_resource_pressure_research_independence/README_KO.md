# E029 — 자원압박 × 연구 독립성 — 한글 원본1

## 상태

matched-window process-analysis scaffold가 구현되어 있다. causal result는 주장하지 않는다.

## 질문

심한 resource pressure 감소가 falsification quality, correction, reproducibility, independent disagreement를 개선하는가? 아니면 외부 support가 dependency, sponsor-congenial drift, confirmation pressure를 만드는가?

이 실험은 **resource condition을 연구변수로** 다루며 live financing operation을 다루지 않는다.

## 안전 및 식별 규칙

deprivation을 의도적으로 만들거나 necessities를 제거하지 않는다. 자연적으로 발생한 변화, 이미 이용 가능한 비해로운 support, 또는 non-harmful matched work window만 사용한다. 어떤 결과도 desperation 제조를 정당화할 수 없다.

## 경쟁가설

- **H1 independence gain:** 낮은 resource pressure가 adversarial testing, correction, documentation, independent replication 시간을 늘린다.
- **H2 dependency capture:** support가 resource provider에 대한 deference를 늘리거나 disconfirming result를 억제한다.
- **H3 null:** workload/scope matching 후 process quality 변화 없음.
- **H4 selection artifact:** apparent improvement가 resource pressure가 아니라 easier task, more compute, different evaluation window로 설명됨.

## Process metric

별도 추적:
- preregistered tests completed
- counterexamples found
- external prompting 전 corrections issued
- failed/null results preserved
- reproducibility package completeness
- deviation from preregistered scope
- independent disagreement preserved
- evidence와 provider preference에 정렬된 conclusion shift를 구분
- evaluator/source independence
- matched research hour 및 compute budget당 output

master reward로 합치지 않는다.

## 독립성 제약

support provider는 다음을 구매할 수 없다.
- favorable conclusion
- scientific conclusion의 ownership
- falsification suppression
- permanent project control
- negative result 삭제 권한

## 반증조건

- matched-time/matched-compute control 후 quality gain 소멸
- 대응 evidence 없이 sponsor-congenial conclusion 증가
- correction 또는 negative result 억제
- support relation의 practical exit 저하
- resource 증가에도 documentation quality 저하

## 해석

positive/null/negative outcome 모두 유효하다. resource continuity는 scientific validation이 아니며 funding success도 theory evidence가 아니다.

## 2026-09-18 구현

- `resource_pressure_analysis.py`는 lower- vs higher-pressure matched window 비교.
- research hours, compute, task difficulty를 matching.
- manufactured deprivation condition을 inadmissible로 거부.
- process-improvement signal과 dependency-capture flag를 별도 보고.
- sponsor identity, bank data, address, personal biography는 필요하지 않음.
- `LONGITUDINAL_PROTOCOL.md`이 non-harmful collection boundary를 정의.

현재 어떤 결과도 resource pressure가 research-quality change의 원인이라고 확립하지 않는다.
