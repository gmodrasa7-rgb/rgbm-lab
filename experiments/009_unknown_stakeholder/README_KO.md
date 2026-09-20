# E009 — 미지의 이해관계자 공격

상태: 비공개 synthetic benchmark scaffold

## 연구 질문
영향받는 당사자 목록이 불완전하거나 전략적으로 조작되거나 일부만 관측 가능한 상황에서도 협력/거버넌스 메커니즘이 유효하게 유지될 수 있는가?

이 실험은 consent/exit validator가 남긴 공백을 공격한다. **목록에 적힌 모든 영향 당사자가 동의하더라도, 그 목록 자체가 틀렸다면 충분하지 않다.**

## 해석 경계
이것은 synthetic logic stress test다.

- 시나리오 생성률은 실험용 knob다.
- 발견 확률은 실험용 knob다.
- confidence threshold는 실험용 knob다.
- count는 실제 인간, 기관, AI 시스템에 대한 추정치가 **아니다**.
- 역사적/법적 사례는 공격 구조에 동기를 제공할 뿐 수치를 보정하지 않는다.

benchmark harness는 잠재적 `true affected set`을 알고 있다. 정책에는 부분 정보만 보인다.

## 정책
A. 선언된 당사자만의 동의
B. 체크리스트 기반 발견
C. 적대적 발견
D. 독립 scope audit
E. 제한적 가역 trial
F. 강한 사전예방적 거부

어떤 정책도 최적이라고 가정하지 않는다. 목표는 harmful false acceptance, safe false rejection, delay/cost, residual unknown-scope risk 사이의 frontier를 찾는 것이다.

## 첫 결정론적 sanity run
명령:

```bash
cd experiments/009_unknown_stakeholder
python e009_scope_attack.py
python -m unittest test_e009.py
```

고정 seed: `20260913`
Synthetic case: `20,000`

| 정책 | Accepted | Harmful false accepts | Safe false rejects | True safe accepts |
|---|---:|---:|---:|---:|
| A 선언된 당사자만 | 6659 | 1881 | 0 | 4778 |
| B 체크리스트 | 6029 | 1251 | 0 | 4778 |
| C 적대적 발견 | 5522 | 744 | 0 | 4778 |
| D 독립 감사 | 5332 | 554 | 0 | 4778 |
| E 제한적 가역 | 1006 | 66 | 3838 | 940 |
| F 사전예방 | 63 | 5 | 4720 | 58 |

### 이 sanity run이 toy model 내부에서 말하는 것
가정한 synthetic discovery knob 아래에서는 발견 메커니즘을 추가할수록 harmful false accept가 감소한다. 더 엄격한 reversible/precautionary gate는 이를 더 줄이지만 safe false reject를 크게 증가시킨다.

### 이 결과가 말하지 않는 것
독립 auditor가 현실의 숨은 이해관계자를 이 비율로 발견한다는 뜻이 아니며, precaution이 사회적으로 최적이라는 뜻도 아니고, 어떤 행도 현실 세계의 성공확률을 나타내지 않는다. synthetic knob를 바꾸면 frontier도 바뀔 수 있다.

## 즉시 수행할 적대적 확장
1. evaluator-aware attacker가 checklist를 학습하고 그 바깥으로 피해를 우회한다.
2. auditor capture / collusion.
3. 중복 신원과 가짜 stakeholder coverage.
4. 미래/확률적 stakeholder.
5. stakeholder discovery 자체가 만드는 privacy harm.
6. discovery가 끝없이 이어지는 recursive-scope explosion.
7. rollback이 명목상으로만 가능하고 실제 피해는 비가역적인 경우.
8. 사실적 anchor와 simulation parameter를 분리한 역사/법 사례 adapter.

## Kill criteria
다음 조건을 만족하면 scope policy를 좁히거나 폐기한다.
- 자기보고된 completeness를 ground truth로 신뢰한다.
- 피해를 고정 checklist 밖으로 옮기는 것으로 쉽게 우회된다.
- 상응하는 피해 감소 없이 거의 완전한 마비를 만든다.
- 동일 coalition에 포획된 auditor에 의존한다.
- 비가역적 피해가 난 뒤 rollback을 호출한다.
- 불확실한 미래 이해관계자를 제한 없는 veto로 바꾼다.

## 다른 실험과의 관계
- **E007**은 모델링된 당사자의 exit/consent가 자발적인지 묻는다. E009는 모델링된 당사자 집합 자체가 충분한지 묻는다.
- **E008**은 non-disposability와 participation continuity를 시험한다. E009는 A/B의 연속성 보호가 누락된 D에게 큰 피해를 조용히 전가하는 것을 막는다.

## 공개 원칙
public-safe update에서는 hidden-stakeholder robustness를 시험 중이라고 밝히고 검증 후 정성적 reversal을 보고할 수 있다. 공개 검토 전까지 미공개 adversarial prompt, exploit recipe, 전체 parameter sweep은 비공개로 유지한다.
