# E041 결과 — 독립 타깃 정보증분

원본1: 한국어  
분류: **KEEP as identification instrument / C002b 현실 claim은 UNRESOLVED**

고정 조건: seed `20260920`, n=60,000, 50/50 train-held-out.

| regime | baseline Brier | +exit Brier | 개선량 |
|---|---:|---:|---:|
| signal | 0.2255456709 | 0.2173797149 | 0.0081659560 |
| null | 0.1853427201 | 0.1855383629 | -0.0001956428 |

사전 조건은 signal 개선량 `>=0.005`, null 절대 개선량 `<=0.002`였다. 둘 다 통과했다.

## 판정

이 결과는 E025의 target-definition leakage를 제거한 최소 측정기가, 생성기에 실제 exit 정보가 있을 때 held-out Brier 개선을 검출하고 exit 효과가 0인 null에서는 가짜 개선을 만들지 않는다는 것만 보인다.

이 결과를 `practical exit가 현실에서 독립적 예측가치를 가진다`로 승격하면 안 된다. signal regime의 효과는 synthetic generator에 명시적으로 삽입되어 있다. 따라서 C002b 현실 경험주장은 계속 **UNRESOLVED**다.

## 가장 강한 반례

독립 lineage에서 얻은 현실 downstream target에서 baseline 통제 후 exit 증분이 사라지면 C002b는 해당 영역에서 NARROW/KILL한다. 특히 동일 scorer/evaluator가 exit와 outcome을 함께 만들면 독립증거로 세지 않는다.

## 다음 kill test

동일한 측정기를 synthetic generator가 아닌 독립 source-lineage의 outcome에 적용한다. 최소 요구는 target 생성/판정자가 practical-exit scorer와 분리되고, baseline과 candidate의 측정비용 및 모델 복잡도를 맞추는 것이다.
