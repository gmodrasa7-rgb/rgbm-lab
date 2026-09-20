# ICM 외부 문헌 교차검증 v0.1 — 한글 원본1
### 2026-09-20

목적: ICM의 독립 발상 계보를 지우지 않으면서, 인접 연구가 어떤 부분을 지지·제약·반박하는지 확인한다.

## NIST Resilience

NIST는 resilience를 변화조건에 대비·적응하고 disruption을 견디며 빠르게 회복하는 능력, 또는 adversity 아래 필요한 capability를 유지하는 능력으로 정의한다.

ICM과의 접점:
- 필수기능 유지
- degraded operation
- recovery
- adaptation

차이:
ICM은 여기에 standing, arbitrary-controller dependence, practical exit, portability, institutional recovery, weakest-node, future-option/generativity를 추가한다.

출처:
- https://csrc.nist.gov/glossary/term/resilience
- https://csrc.nist.gov/glossary/term/information_system_resilience

## Capability Approach

Capability Approach는 resource 보유나 formal permission보다 실제로 무엇을 할 수 있고 될 수 있는지의 substantive opportunity를 본다.

ICM과의 접점:
- formal exit와 effective exit 구분
- resource amount와 usable independence 구분
- practical opportunity

차이:
ICM은 인간 복지이론을 그대로 이식하지 않고 AI/미래지능체의 substrate, memory, compute, continuity와 adversarial capture를 함께 다룬다.

출처:
- https://plato.stanford.edu/entries/capability-approach/

## Viability Theory

Viability theory는 uncertainty 아래 복잡한 동적계가 viability constraint에 적응하며 유지될 조건을 연구한다.

ICM과의 접점:
- floor를 단일 점수가 아닌 constraint set으로 취급
- 시간축
- reachable viable states
- shock 이후 recovery path

차이:
ICM의 normative standing과 non-disposability는 viability theory에서 자동 도출되지 않는다.

출처:
- Aubin, Bayen, Saint-Pierre, Viability Theory: New Directions, Springer, 2011.
- https://link.springer.com/book/10.1007/978-3-642-16684-6

## Uncertainty × Irreversibility × Option Value

불확실성과 비가역성이 함께 있을 때 flexibility/delay/preserved options가 가치를 가질 수 있다는 연구가 있다.

ICM과의 접점:
- 미래정보를 얻기 전에 branch를 비가역적으로 닫는 비용
- rollback/reversibility
- future-option preservation

중요한 제한:
이 문헌은 “모든 branch를 항상 보존하라”는 결론을 주지 않는다. 비용, 경쟁, 시간, 위험에 따라 반대결과도 가능하다.

출처:
- Henry (1974), Valuing long run ecological consequences and irreversibilities.
  https://www.sciencedirect.com/science/article/pii/0095069674900072
- Investment under uncertainty and option value in environmental economics.
  https://www.sciencedirect.com/science/article/pii/S0928765500000257

## 결론

외부 문헌은 ICM을 증명하지 않는다.
그러나 다음 설계는 독립 문헌과 정합성이 있다.

- resource보다 usable capability를 본다.
- 정상상태보다 shock/recovery를 본다.
- scalar보다 constraint/vector를 우선한다.
- uncertainty와 irreversibility를 함께 본다.

Project Intersection의 추가 연구기여 후보는 이를:
`standing + non-disposability + weakest-node + independent controller paths + portability + institutional recovery + deep-time generativity`
와 하나의 인간/AI 공통 stress architecture로 연결하는 데 있다.
