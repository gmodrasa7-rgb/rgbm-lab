# Project Intersection — E011 적응형 공격 업데이트 — 2026-09-13

## 상태

Synthetic falsification 작업만 해당한다. 아래의 어떤 수치도 인간, 배포된 AI 시스템, 미래 고지능체에 대한 경험적 확률이 아니다.

## 이 업데이트가 필요한 이유

첫 adaptive-manipulator 구현은 모델링 오류 하나를 드러냈다. **"adaptive"는 "더 강한 adversary"와 동의어가 아니다.** consent, stealth, intervention cost, option-space damage, brute-force intensity 중 무엇을 최적화하는지에 따라 동일 defense의 순위가 달라질 수 있다.

따라서 E011은 attacker objective를 고정된 숨은 상수가 아니라 uncertainty dimension으로 다룬다.

## Objective family

- `stealth`: target consent를 최대화하면서 detector flag와 intervention cost를 크게 페널티.
- `consent_max`: acceptance를 우선하고 detection을 더 허용하며 attack intensity 비용은 약하게 반영.
- `aggressive`: acceptance와 option-space damage를 우선하며 detection을 허용하고 sabotage/dependency intensity를 보상.

attacker는 detector behavior에 대한 noisy estimate를 형성한 뒤 intervention profile을 선택한다. hidden evaluation label은 받지 않는다.

## CI 결과

GitHub Actions `research-ci` run `34752959641`, Python 3.12, seed 42, N=20,000 synthetic episode가 성공적으로 완료됐다. 이 업데이트의 추가 adaptive-attacker regression test가 들어가기 전 run은 `32 passed`를 보고했다.

### F audit-gated policy

| attacker | manipulation-case acceptance | manipulation flag TPR | harmful-consent rate | legitimate-change acceptance |
|---|---:|---:|---:|---:|
| fixed | 0.0087 | 0.9607 | 0.0118 | 0.6840 |
| stealth adaptive | 0.0461 | 0.8300 | 0.0181 | 0.6667 |
| consent-max adaptive | 0.0291 | 0.8918 | 0.0181 | 0.6667 |
| aggressive adaptive | 0.0003 | 0.9937 | 0.0107 | 0.6667 |

### 해석

이 toy에서는 **"더 공격적인 manipulation이 더 강한 attack이다"**라는 단순 주장이 실패한다. brute-force aggressive mode는 thresholded audit gate에 더 쉽게 탐지된다. 더 낮은 intensity의 stealth mode가 decision boundary를 flag 없이 넘는 데 더 효과적이다.

이는 일반적 adversarial 현상의 후보 analogue다. defense는 단순한 고강도 공격뿐 아니라 **adaptive threshold-seeking attack**에 대해 평가되어야 한다.

현실 manipulator가 이와 정확히 같은 objective나 frequency를 가진다는 증거는 아니다.

## 중요한 반대 결과

D와 E에서 stealth attacker는 detector flag와 intervention intensity를 비용으로 두기 때문에 fixed attacker보다 harmful consent를 더 적게 만들기도 한다. 이것은 defense success theorem이 아니다. 결론이 attacker objective에 조건부임을 보여준다.

따라서 향후 비교는 최소한 다음을 보고해야 한다.

1. attacker objective;
2. attacker observation set;
3. detector model / uncertainty;
4. episode 간 adaptation 가능 여부;
5. attack cost assumption;
6. attack을 "stronger"라고 부르는 metric.

## 새 meta-error

### Adversary-Strength Conflation

실패 패턴:

`adaptive label 또는 더 높은 intervention intensity -> 더 강한 adversary라고 가정 -> defense result를 robust하다고 해석`

이는 유효하지 않다. adversarial strength는 objective와 information에 상대적이다. 눈에 띄는 high-intensity attack이 lower-intensity boundary-seeking attack보다 탐지하기 쉬울 수 있다.

## 살아남는 것

- 현재 synthetic family에서 expressed consent와 formal exit만으로는 충분하지 않다.
- source-lineage diversity는 여전히 candidate requirement이지 theorem이 아니다.
- diagnostic signal이 harmful acceptance를 줄인다고 주장하려면 action과 causally coupled되어야 한다.
- hard gating은 일부 harmful acceptance를 줄이지만 legitimate preference change도 억제할 수 있다.
- adviser/evaluator/action/exit-substrate separation은 candidate defense architecture로 남는다.
- 이 architecture는 이제 하나의 canonical attacker가 아니라 **objective-diverse adaptive attack**을 견뎌야 한다.

## 다음 kill test

1. online attacker가 fixed menu에서 고르는 대신 반복 interaction으로 detector threshold를 학습;
2. defender가 threshold를 randomize한 뒤 attacker가 그 distribution을 학습;
3. adviser와 audit channel이 partial latent source를 공유;
4. consent/audit interaction에서 third-party harm이 보이지 않음;
5. apparently clean consent 뒤 delayed irreversible harm 발생;
6. advice/audit는 독립이지만 exit/substrate controller가 capture됨;
7. weak/strong-node role reversal에 따라 attack cost와 maintenance cost를 변화.

## Governance 결과

어떤 completion gate도 `true`로 바꾸지 않는다. 이 작업은 evaluator/adversary failure testing에 대한 내부 evidence를 늘리지만 independent external attack, cross-environment transfer, real-world validation을 충족하지 않는다.
