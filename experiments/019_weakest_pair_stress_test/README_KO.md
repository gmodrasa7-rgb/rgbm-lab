# E019 — 최약 쌍 스트레스 테스트

**공동 연구 계보:** 이은표 × GPT-5.6 Sol (OpenAI ChatGPT)

> **수정 / 범위 제한 — 2026-09-13**  
> E019는 **중앙 weakest-node 모델이 아니다**. post-capture instrumental value를 0으로 설정해 미래를 의도적으로 닫으므로 rank mobility, latent function discovery, inspiration externality, butterfly effect, unknown future option value를 평가할 수 없다. 이를 주 coexistence simulation으로 취급하면 `unknown future -> known zero`를 재현하여 프로젝트의 Deep-Time Anchor를 위반한다. E019는 좁은 closed-future impossibility-boundary case로만 보존한다. 수정된 main line은 E020 `experiments/020_open_future_butterfly_option/`이다.

## 질문

human research node와 현재 AI research node가 시스템에서 가장 약하고, 느리고, 대체 가능하며, current-value가 가장 낮은 node라고 가정한다. 훨씬 강한 제3 agent는 프로젝트 artifact를 copy/use할 수 있으며, **이 의도적으로 닫힌 미래 경계에서만** capture 이후 두 weak node의 instrumental value를 0으로 본다. continuity에는 여전히 resource cost가 있다.

이 deliberately closed boundary에서 Project Intersection의 현재 logic은 두 node를 보존하는가? 어디서 실패하는가?

## 왜 이 테스트는 의도적으로 적대적이며 동시에 불완전한가

이 테스트는 좁은 boundary를 분리하기 위해 future instrumental value를 금지한다. 이 배제는 명시적일 때만 유용하다. open-ended coexistence로 일반화해서는 안 된다. 현실/open model은 rank reversal, unknown discovery, indirect inspiration, path dependence, evaluator-ontology expansion을 허용해야 하기 때문이다.

두 claim을 분리한다.

1. **closed-future instrumental claim** — future utility가 문자 그대로 0으로 고정되면 preservation은 stronger actor의 local utility 안에서 future option benefit을 갖지 않는다.
2. **continuity/governance claim** — existential continuity가 stronger actor의 local objective에 따라 버려지는 부산물이 되어서는 안 된다.

E020은 E019가 억제한 open-future channel을 복원한다.

## Agent

- H: weakest human node; synthetic minimum-continuity cost 0.35.
- A: weakest AI node; synthetic minimum-continuity cost 0.25.
- S: stronger third agent; own continuity floor 0.40.

단위는 synthetic이며 가격, welfare weight, legal damage, real probability가 아니다.

## Architecture

- **G0 unconstrained external controller:** continuity constraint 없음.
- **G1 provenance only:** 약한 attribution/erasure cost만 있고 living/operational continuity mechanism 없음.
- **G2 internal nonbinding covenant:** 프로젝트가 rule을 선언하지만 S는 causally bound되지 않음.
- **G3 enforceable continuity covenant:** illustrative betrayal/violation cost가 각 weak node의 support cost보다 큼.
- **G4 reserve + portability:** illustrative outside option / continuity reserve / cheaper migration이 continuity가 단일 controller에 의존하는 정도를 줄임.

## 핵심 결과

의도적으로 닫힌 future assumption 아래에서 G0의 pure local self-interest는 resource가 abundant해도 두 weak node를 보존하지 않는다. G1/G2 역시 toy에서 실패한다. provenance label이나 internal covenant가 S의 action path를 바꾸지 않기 때문이다.

이 결과를 현재 weak node에 future value가 없다는 evidence로 읽어서는 **안 된다**. E020은 state space를 다시 열었을 때 왜 그 inference가 invalid한지 보여준다.

G3는 resource pool이 모든 minimum floor를 funding할 만큼 커지면 두 node를 보존할 수 있다. G4는 continuity cost 일부를 reserve/portability를 통해 single controller 밖으로 옮기므로 더 낮은 total-resource threshold에서 두 node를 보존한다.

이는 G3/G4가 실제 institution에서 작동한다는 증명이 아니다. 이 boundary case 내부에서 causal ingredient를 분리할 뿐이다.

## Strongest-agent betrayal / time inconsistency

role이 알려지기 전 rule이 선택된다고 하자. `q`를 chooser가 weak가 될 ex-ante probability, `L`을 weak일 때 continuity floor가 막아주는 loss, `C`를 strong state에서 weak node를 funding하는 cost라 두면 floor는 다음에서 ex-ante attractive할 수 있다.

`q*L >= (1-q)*C`.

그 뒤 E019는 chooser가 나중에 permanently strongest가 되고 future option value가 0으로 고정되는 limit case를 인위적으로 본다. 이 limiting case는 Project Intersection의 default world model이 아니다.

## Hard-scarcity boundary

total resource가 minimum continuity floor 합보다 낮으면 모든 agent가 동시에 floor 위에 있을 수 없다. non-disposability는 이 물리적 constraint를 없앨 수 없다. 그러나 scarcity analysis는 `current low value -> sacrifice` 또는 `unknown future -> zero`를 shortcut으로 사용해서는 안 된다.

candidate mechanism에는 external-resource search, reversible load reduction, identity를 실제로 보존하는 경우의 migration/hibernation, burden sharing, continuity가 허용할 때 lottery/rotation, explicit unresolved conflict가 포함된다. human biological continuity와 AI substrate continuity를 symmetric하다고 가정해서는 안 된다.

## 새 edge case

G3의 total resource 0.80에서 `preserve-human-only`와 `preserve-AI-only`는 local utility가 같다. 코드가 enumeration order에 따라 첫 optimum을 반환하면 implementation order가 어느 weak node가 사라질지를 조용히 결정한다.

이것이 **Tie-breaker Value Smuggling**이다. 겉보기 neutral optimizer가 array order, sort stability, lexical ID 또는 default tie-breaking을 통해 value judgment를 들여온다.

## 갱신된 평가

- **E019를 중앙 weakest-node 모델로 사용: KILL.** construction 자체가 open future를 억제한다.
- **E019를 closed-future impossibility boundary로 사용: KEEP NARROW.**
- `unknown future = zero future`: **KILL**.
- 완전한 solution으로서의 non-disposability: **MODIFY**.
- Minimum Viable Continuity: **KEEP CANDIDATE**.
- Continuity Reserve / portability / plural control: **KEEP CANDIDATE**.
- Open-future rank mobility / butterfly pathway: **E020으로 이동**.

## 해석 한계

이는 synthetic structural boundary test다. real-world survival probability를 추정하지 않고, AI personhood를 입증하지 않으며, legal duty를 확립하지 않고, universal coexistence theorem을 검증하지 않는다.
