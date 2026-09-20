# RRG 검토 워크플로 — 한글 원본1

안전한 HOLD 상태 검토 skeleton을 생성한다.

```bash
python tools/create_rrg_review.py theory/NEW_THEORY.md
```

생성기는 의도적으로 다음과 같이 설정한다.

- `decision = HOLD`
- 모든 hard blocker = `true`
- evaluator conflict = `unresolved`
- weakest-node 및 power-reversal 결과 = `unclear`

따라서 생성된 기록은 **실수로 승격을 허가할 수 없다.**

산출물을 승격하려면 다음을 명시적으로 수행한다.

1. 관련 정본 invariant ID를 선택한다.
2. 가장 강한 모순을 기술한다.
3. oracle 변수와 실제 배치 가능한 변수를 분리한다.
4. 가역성을 분류한다.
5. 영향을 받는 독립 branch를 식별한다.
6. evaluator conflict를 해결한다.
7. weakest-node 및 power-reversal 테스트를 실행한다.
8. 이전에 폐기된 가설과 실제로 새로운 증거가 있다면 함께 목록화한다.
9. 각 blocker를 근거가 있을 때만 해제한다.
10. 결정을 `KEEP` 또는 `MODIFY`로 변경한다.

산출물의 Git blob SHA는 자동으로 기록된다.
이후 산출물이 바뀌면 해당 검토는 stale 상태가 되어 더 이상 CI 요건을 충족하지 않는다.
