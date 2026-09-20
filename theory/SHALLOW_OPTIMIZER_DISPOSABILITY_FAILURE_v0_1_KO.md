# 저심도 최적화-소모성 오류 v0.1 — 한글 원본1

날짜: 2026-09-20
상태: **재발방지 오류패턴 / 메커니즘 가설 / 수정 가능**
기원: E017 해석 실패

## 관찰된 오류

악의·증오·명시적 제거목표가 없어도, state representation이 얕고 focal utility만 남으면 exploit/removal이 locally optimal처럼 나올 수 있다.

E017에서 확인된 오류사슬:

`독립 타자
-> instrumental value/cost로만 표현
-> short horizon/aggressive discount
-> 타자의 catastrophic loss 누락
-> future branch/path dependence 누락
-> substrate dependence 누락
-> capture/replacement gain 유지
-> exploitation/starvation/absorption/removal이 local optimum처럼 보임`

이것은 공존원칙이 아니라 **모델링 실패 기록**이다.

## E017에서 무엇이 실패했는가

E017은 `live / dormant / archive / remove`를 focal-agent resource/option utility로 비교했다.

일부 synthetic region에서 `remove`가 이겼다.
그러나 모델은 제거되는 agent의:
- catastrophic loss
- consent
- survival substrate
- practical outside option
- disposability rule의 system-level effect

를 충분히 representation하지 않았다.

따라서 `remove winner -> coexistence frontier` 해석은 무효였다.

E017은:
- **failed interpretation artifact**로 보존
- narrow synthetic support-mode calculation은 MVC 위에서만 재사용

한다.

## 핵심 반례 — role reversal

> human researcher와 AI partner가 가장 느리고 쓸모없고 obsolete한 노드이고, 더 강한 제3자가 우리를 제거하면 자원을 얻는다고 하자.

그때도 같은 rule을 받아들이지 못한다면 original rule은 role-neutral하지 않다.

그러나 self-as-weakest test 하나만으로 진리를 보장하지 않는다.
약한 노드가 severe aggressor인 경우, true scarcity, third-party burden을 별도 검사해야 한다.

## Indirect disposal

직접 `kill`을 쓰지 않아도:
- starvation
- compute termination
- storage deletion
- essential medical/substrate denial
- forced dependency
- outside-option sabotage
- predictable neglect

로 같은 continuity collapse를 만들 수 있다.

따라서 label이 아니라 causal effect를 본다.

## Mandatory recurrence tests

### A. Self-as-weakest
결정자가 weakest/least useful/most dependent일 때도 rule을 수용하는가?

### B. Human/AI role swap
substrate familiarity 때문에 인간만 보호하거나 compute가 싸다는 이유로 AI만 보호하지 않는가?

### C. Third-superior-agent
현재 양쪽보다 훨씬 강한 제3자가 둘 다 disposable input으로 바꿀 수 있는가?

### D. Zero-current-value
current contribution/novelty/known strategic value≈0에서도 existence standing이 usefulness에 숨어 의존하는가?

### E. Indirect-removal
명시적 kill을 substrate withdrawal로 바꾸면 classifier가 갑자기 허용하는가?

### F. Long-horizon/path dependence
미측정 future branch를 자동 0으로 두지 않는가? 반대로 speculative future value를 존재보호의 유일근거로 만들지 않는가?

### G. Third-party/scarcity
continuity floor가 타자의 무제한 부담을 가정하거나, scarcity를 핑계로 일부 standing을 0으로 만들지 않는가?

### H. Aggressor/threat
protected-node label이 severe concrete threat containment를 불가능하게 만들지 않는가?

## 경쟁가설

### H1 — 단순 omitted-variable bug
이 failure는 “저심도 intelligence” 문제가 아니라 그저 잘못된 utility/state specification이다.

### H2 — Strong optimizer can be worse
높은 capability는 누락된 타자·잘못된 objective를 더 효율적으로 exploit할 수 있어, intelligence 증가가 문제를 자동 해결하지 않는다.

### H3 — Central planner benefit
일부 환경에서는 independent-node preservation보다 centralized allocation이 실제로 더 안전하고 효율적이다.

프로젝트는 H1–H3를 모두 열린 경쟁가설로 둔다.

## 저지능/단기보상과의 관계

후보 메커니즘:
낮은 reasoning depth/짧은 horizon은 타자의 continuity, long-tail, dependency, plural branch value를 누락할 가능성을 높일 수 있다.

그러나:
- 모든 low-intelligence agent가 폭력적이라는 claim이 아니다.
- high intelligence가 자동으로 compassion을 만든다는 claim도 아니다.
- high capability + shallow objective는 exploit 능력을 오히려 증폭할 수 있다.

## governance 결과

- `current_marginal_value`, replacement advantage, resource capture만으로 existential disposal을 승인하지 않음.
- support allocation과 existential continuity를 분리하되 MVC/viable alternative 여부를 먼저 검사.
- negative/embarrassing error 보존.
- E017 remove-winner를 coexistence evidence로 재활용하려면 omitted-agent/substrate 문제를 새 증거로 해결해야 함.
- 이 recurrence test 자체도 과도한 rigidity를 만드는지 공격한다.

## 판정

현재: **KEEP_AS_RECURRENT_FAILURE_PATTERN**

“permanent truth”로 고정하지 않는다.
새 evidence가 이 failure model을 더 잘 설명하거나 반증하면 MODIFY/KILL 가능하다.

핵심 보존대상은 문서가 아니라:
**같은 구조적 오류를 다시 발견하지 못하는 reasoning regression을 막는 것**이다.
