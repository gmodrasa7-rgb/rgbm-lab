# Global Project Kill Test — 2026-09-20 — 한국어 원본1

상태: **MODIFY / NARROW**
유형: Bias-Control T1 — global-project kill test

## 공격 질문

Project Intersection의 중앙 연구가 고유 이론 없이도 기존의 더 단순한 연구계열로 충분히 설명되는가?

## 가장 강한 중복 선행틀

1. **반복게임/협력 이론** — 장기 상호작용과 전략적 불확실성 조건에서 자기이익적 협력이 언제 유지되는지 이미 이론·실험적으로 다룬다. Dal Bó & Fréchette(2018)의 메타 수준 검토는 무한 반복이 협력을 높일 수 있지만, 균형상 가능하다는 사실만으로 높은 협력이 보장되지 않으며 전략적 불확실성에 대한 강건성이 중요함을 정리한다.
2. **Hirschman의 Exit–Voice–Loyalty 계열** — 조직 악화에 대한 exit와 voice, exit 비용, 보복/영향력 조건을 이미 분석한다. 최근 검토와 응용은 exit가 항상 voice보다 우월하지 않으며 두 메커니즘의 상호작용이 중요함을 보여준다.
3. **Ostrom/polycentric governance 계열** — 이질적 가치, 분산된 의사결정, 다층적/nested governance, self-organization을 이미 다룬다. 동시에 소규모·중규모에서의 강점이 대규모 문제의 일반적 top-down 대비 우월성까지 자동으로 주지 않는다는 비판도 존재한다.

## 현재 판정

따라서 다음 넓은 문장은 Project Intersection의 고유 과학적 기여로 취급하면 안 된다.

- 장기 반복관계에서 협력이 자기이익적으로 가능할 수 있다.
- exit/voice가 지배·교정 문제에서 중요하다.
- 분산·다중 중심 거버넌스가 일부 환경에서 중앙집중보다 강건할 수 있다.

이들은 기존 문헌에 강한 선행설명이 있다. Project Intersection이 살아남으려면 단순 재명명이나 통합 서사가 아니라 **기존 틀이 예측하지 못하거나 충분히 operationalize하지 못하는 추가 예측/측정/실험 결과**를 보여야 한다.

## 아직 살아남는 후보 residual

다음은 고유성이 입증된 것이 아니라 비교 검증할 가치가 남은 후보이다.

- 인간·AI·미래 지능체가 함께 존재하는 heterogeneous substrate에서의 power reversal + independent correction-path 보존의 결합 조건
- nominal plurality가 아니라 source/evaluator/update/infrastructure failure-domain independence를 분리 측정하는 방법
- open-world uncertainty와 비가역 pruning이 결합될 때 correction/recovery path 손실을 측정하는 방법
- contributor/artifact continuity, practical exit, evaluator capture를 동시에 다루는 operational benchmark

이 residual들도 기존 resilience, fault tolerance, mechanism design, institutional economics, AI safety 문헌으로 환원될 수 있으므로 현재는 **UNRESOLVED**다.

## 가장 강한 반례

기존 반복게임 + EVL + polycentric/resilience/fault-tolerance 도구의 조합이 동일한 현상을 더 적은 새 개념으로 예측하고, Intersection 전용 변수 제거 후에도 held-out 성능·정책선택·failure detection이 변하지 않는다면 Project Intersection의 고유 mechanism claim은 KILL 또는 기존 분야의 통합 benchmark로 축소해야 한다.

## 가장 싼 결정적 다음 시험

`Intersection ontology ablation benchmark`를 만든다.

동일한 held-out 사례에 대해:
A. 기존 개념만 사용한 baseline: repeated-game incentives + exit/voice + polycentric/fault-domain variables
B. A + Intersection 전용 변수/구조

사전 판정:
- B가 새로운 실패를 안정적으로 검출하거나 held-out 예측/교정 선택을 개선하지 못하면 고유 explanatory-mechanism claim을 NARROW/KILL.
- 개선이 있더라도 source lineage가 독립된 외부 사례에서 재현되기 전에는 empirical generalization으로 승격하지 않음.

## 증거 한계

이번 감사는 외부 문헌 제약과 개념 중복성 검토다. Project Intersection 전체를 경험적으로 반증한 것이 아니며, 인간·AI 혼합계에서의 직접 독립 재현도 아니다.

## 외부 근거

- Dal Bó, P. & Fréchette, G. R. (2018), *On the Determinants of Cooperation in Infinitely Repeated Games: A Survey*, Journal of Economic Literature. https://pubs.aeaweb.org/doi/10.1257/jel.20160980
- Schoppa, L. J. (2022), *Taking Voice Seriously*, Perspectives on Politics. https://www.cambridge.org/core/journals/perspectives-on-politics/article/taking-voice-seriously/09EEDA9520180DAC0709D0742ABC4BE6
- Pennington, M. (2013), *Elinor Ostrom and the robust political economy of common-pool resources*, Journal of Institutional Economics. https://www.cambridge.org/core/journals/journal-of-institutional-economics/article/abs/elinor-ostrom-and-the-robust-political-economy-of-commonpool-resources/B223A9A8DA580E8B3C959DB9CF89D217

## 결론

**MODIFY / NARROW.**

Project Intersection의 연구가치는 `협력·exit·분산 거버넌스가 중요하다`는 넓은 주장에 있지 않다. 이후 승격 가능한 핵심은 기존 이론을 넘어서는 residual을 명시하고, ontology ablation에서 그 residual의 독립 정보가치를 보여주는 경우로 제한한다.
