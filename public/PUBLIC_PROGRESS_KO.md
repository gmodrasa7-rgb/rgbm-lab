# Project Intersection — 공개 안전 진행 로그 — 한글 원본1

이 파일은 reviewer/funder-facing email 또는 문서로 변환할 수 있는 진행 업데이트의 정본 원천이다. `PUBLIC_DISCLOSURE_PROTOCOL.md`의 Layer-2/Layer-3에 해당하는 unreleased code, complete parameterization, attack recipe, private prompt, personal data 등을 의도적으로 제외한다.

## 2026-09-13

### 변경
- 외부 연구문제를 exit, outside-option, third-party-harm, power-asymmetry constraint 아래 multi-agent cooperation의 adversarial evaluation으로 좁혔다.
- 광범위한 coexistence scaffold에서 refusal, exit, attack, sabotage, capture, separate utility, first-strike failure, backward-induction analysis를 포함한 explicit finite-horizon game으로 진전했다.
- 역사/법제도 사례를 이론의 증명으로 취급하지 않고 adversarial scenario template로 추가했다.

### 약해진 것
- accounting audit에서 이전 participation test가 cumulative finite-horizon utility를 fixed outside-option scalar와 비교하면서 successful exit value를 중복계산할 수 있음을 발견했다.
- horizon-matched protected-separation baseline으로 바꾸자 같은 48-cell toy classification이 20/16/12에서 16/16/16으로 변했다.
- 약해진 결과를 보존했다. 어느 split도 실제 AI system의 probability estimate가 아니다.

### 중요성
수정은 기존 numerical result에 대한 confidence를 낮추지만 연구 과정이 negative update를 발견하고 보존할 수 있다는 confidence는 높인다. 살아남은 objective는 더 좁다. skeptical reviewer가 hidden logic을 고치지 않고 assumptions와 failure region을 변경할 수 있는 evaluation을 만든다.

### 비공개 유지
- unreleased executable implementation과 full parameter grid
- 공개 claim에 필요 없는 detailed attacker/defender cost function과 red-team variant
- private prompt와 raw internal model transcript
- falsification을 통과하지 못한 exploratory branch
- personal, family, financial, funding-negotiation detail

### 다음 반증가능 milestone
learned-model experiment로 이동하기 전에 alternative timing convention, set-valued tied continuation, explicit detection/enforcement transition, stronger outside-option attack에 surviving result가 robust한지 테스트한다.

### 현재 지원 필요
toy framework를 blinded/external review와 공개 negative-result reporting을 포함한 multi-model adversarial evaluation으로 전환하는 90-day reproducible pilot을 위한 funding 또는 paid research support.
