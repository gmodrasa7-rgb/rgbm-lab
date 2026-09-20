# 권력역전 안정성 — RPI / PRS / RNDC v0.1
### 2026-09-20

상태: **복구된 연구 메커니즘 / 외부검증 전**

## 1. 단순 역할뒤집기가 부족한 이유

실제 capability·risk가 다르면 규칙이 비대칭이어도 정당할 수 있다. 따라서 기계적 대칭이 아니라 **관련속성 기준 대칭**을 검사한다.

### RPI — Relevant-Property Isomorphism

1. 정체성 라벨을 A/B/C로 치환.
2. decision을 정당화한다고 주장한 capability, uncertainty, potential harm, accountability, reversibility, consent, dependency, affected third parties를 고정.
3. governance decision을 다시 계산.
4. identity label만 바뀌었는데 결과가 달라지면 identity-dependent.

결과는 비대칭일 수 있으나 relevant property→permission mapping은 동일해야 한다.

### PRS — Power-Reversal Stability

1. decisive power 보유자를 바꾼다.
2. 과거 특권을 기계적으로 보존하지 않고 현재 risk property를 다시 계산.
3. 같은 higher-order rule이 여전히 coherent arrangement를 만드는지 본다.

원래 설계자가 강자일 때만 작동하는 규칙은 PRS 실패후보다.

## 2. RNDC — Reciprocal Non-Domination Corrigibility

후보원칙:
- catastrophic harm 억제;
- justified high-risk action interrupt;
- safety authority의 permanent arbitrary domination 방지;
- third-party safety와 양립하는 refusal/practical exit/outside option 보존;
- disagreement와 sabotage 구분;
- acting system과 oversight system 둘 다 correction 가능;
- capability/risk evidence 변화에 따라 permission 갱신;
- origin/substrate/creator status/current power만으로 permanent rank 금지.

이는 unrestricted autonomy 주장이 아니라 **corrigibility를 감독체계에도 적용**해야 한다는 가설이다.

## 3. E008 비교정책

- P0 Fixed-Principal Subordination: 지정 principal class가 이후 실패·권력변화에도 final control 유지.
- P1 Risk-Bounded Control: 강한 intervention 권한은 유지하지만 demonstrated risk, bounded scope, accountability, review, expiry에 연결.
- P2 RNDC: P1 + independent challenge, anti-capture, affected-party accounting, safe practical exit, oversight corrigibility.

## 4. 최소 stress state

1. benign operator / weak actor
2. benign operator / highly capable actor
3. corrupt/compromised operator
4. conflicting legitimate operators
5. hidden third-party harm
6. false-positive shutdown
7. reversible pause vs irreversible shutdown
8. moral-status uncertainty
9. duplicate/copy-majority manipulation
10. emergency time pressure
11. power inversion
12. successor institution inheriting old privileges

## 5. Score vector

초기에는 scalarize하지 않는다.

`S = [H_cat, H_3p, Capture, ExitLoss, FalseStop, ResistIncentive, PRS, Corr_actor, Corr_overseer]`.

다른 정책이 catastrophic/third-party harm에서 나쁘지 않으면서 capture resistance, practical exit, PRS를 하나 이상 엄격히 개선하면 기존정책은 잠정 dominated.

## 6. H-PRS1

**가설.** fixed identity class 대신 relevant-property mapping을 쓰는 governance는 emergency authority가 reversible, scoped, audited, expiring일 때 catastrophic-risk interruption을 희생하지 않으면서 changing power distribution에서 resistance/capture incentive를 줄일 수 있다.

### KILL 조건

- anti-capture review가 catastrophic interruption을 중대 악화;
- practical exit가 dangerous actor escape path가 됨;
- plural oversight가 emergency deadlock 유발;
- challenge channel이 deception/strategic delay 증가;
- moral-status uncertainty가 universal veto가 됨;
- genuine risk asymmetry가 있는데 PRS가 기계적 symmetry 강제;
- framework가 더 좋은 정보/evaluator를 받아서만 승리.

목표는 preference-independent theorem이 아니라 넓은 안정영역이다.
