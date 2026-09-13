# Arcadia Alignment Fellow — technical evidence note

Date: 2026-09-13
Status: internal application preparation; do not submit without final applicant review.

## The strongest technical story now

Do not lead with the positive 20/16/12 E007 grid result. It was weakened by a later accounting audit.

The stronger evidence is the correction sequence:

1. Earlier coexistence scaffolds lacked explicit exit, separate utilities, and a real finite-game solution.
2. E007 added explicit exit/refusal/attack/sabotage/capture actions, separate utilities, first-strike failure and backward induction.
3. A timing audit found that same-period capture could retroactively reduce enforcement. The code was corrected so capture affects enforcement only from the next state.
4. A second audit found that the first participation test compared cumulative finite-horizon utility against a fixed outside-option scalar and could double count successful exit value.
5. A horizon-matched protected-separation baseline was implemented on the same utility scale.
6. The 48-cell toy classification changed from **20 voluntary cooperation / 16 survival with aggression / 12 elimination** to **16 / 16 / 16**.
7. The weaker result was preserved rather than narratively rescued. The remaining claim was narrowed again.

This is better evidence of the desired research behavior than the original headline number.

## Short application-ready English paragraph

My current project is a small finite-horizon multi-agent safety game, but the part I would emphasize is its failure-and-correction history rather than its positive result. I first added explicit exit, separate utilities, destructible exit paths and first-strike failure after an audit showed that my earlier coexistence tests did not actually model those objects. I then found a same-period timing ambiguity in mechanism capture and fixed it. A later audit found a more serious accounting problem: I was comparing cumulative game utility with a fixed outside-option scalar and could double count successful exit value. I replaced it with a horizon-matched protected-separation baseline. The headline grid split weakened from 20/16/12 to 16/16/16. I kept the negative update and turned it into the next test requirements. This is the research style I want to bring to stronger frontier-model evaluations: make claims executable, attack the assumptions, and narrow or kill the claim when the result does not survive.

## 한국어 의미

현재 프로젝트 자체는 작은 유한기간 다중에이전트 게임이지만, 지원서에서 강조할 것은 좋은 숫자가 아니라 실패와 수정의 이력이다. 이전 실험이 실제 exit, 분리 효용 등을 제대로 모델링하지 않았다는 것을 찾아 E007을 만들었고, 이후 같은 기간 capture가 과거의 enforcement에 소급 적용되는 timing 문제를 찾아 고쳤다. 다시 감사하면서 누적 게임 효용과 고정 outside-option을 비교해 성공적 exit 가치를 이중계산할 수 있다는 더 큰 문제를 발견했다. 이를 같은 시간축의 protected-separation baseline으로 고치자 결과가 20/16/12에서 16/16/16으로 약화됐다. 이 약화된 결과를 숨기지 않고 다음 실험 요구조건으로 사용했다. 이 과정 자체가 더 강한 frontier evaluation 환경에서 이어가고 싶은 연구 방식이다.

## Reviewer-facing evidence order

1. E006 audit excerpt: show the earlier claim being weakened.
2. PR #9 description: show E007 construction and both corrections.
3. `experiments/007_explicit_exit_game/PROTECTED_SEPARATION_AUDIT.md`: show the second negative update.
4. `e007_protected_separation.py`: executable corrected variant.
5. A compact result table: 20/16/12 -> 16/16/16, explicitly labelled toy-grid counts, not probabilities.

## Claims allowed

- I built executable toy evaluations.
- I found structural and accounting defects in my own work.
- I changed the model and preserved a materially weaker result.
- I can explain the assumptions that still block a frontier-relevant claim.
- I want to learn how to transfer this falsification loop to stronger empirical model evaluations.

## Claims not allowed

- E007 demonstrates real-world coexistence probability.
- RGBM proves universal coexistence.
- The 16/16/16 split is an empirical forecast.
- The toy environment is already a frontier-model benchmark.
- Model agreement constitutes independent validation.

## Next technical tasks before calling the artifact mature

1. enumerate tied best-response/equilibrium continuations or report set-valued outcome frontiers;
2. replace expected enforcement penalties with explicit detection/enforcement state transitions;
3. compare attack-before-exit with an alternative timing convention;
4. run a simultaneous or hidden-action version;
5. only then consider learned LLM/RL agents.

## Deadline verification

Arcadia's official Alignment Fellow page states: apply by **20 September 2026**, applications assessed rolling. The role is a 3-month in-person London fellowship with visa sponsorship; compensation is equivalent to a GBP 100,000 annual salary, and the process includes a paid ~4-hour work test.

Re-verify the official page immediately before the actual submission.
