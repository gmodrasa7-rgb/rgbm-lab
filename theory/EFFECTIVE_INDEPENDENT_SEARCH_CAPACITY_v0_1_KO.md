# 유효 독립 탐색 역량(EISC) v0.1 — 한글 원본1

상태: **현재 활성 보조 이론·측정 하위축 / KEEP / 외부 검증 안 됨**  
계보: Pure-Node Optionality Audit(2026-09-15)에서 복구되어 S04/S11에서 현재 활성 하위축으로 재분류.  
S11 변경은 **계보·진입점 정리**이며 경험적 증거등급 승격이 아니다.

## 핵심 수정

목표는 “agent 수 증가”나 “diversity 자체”가 아니다. 목표변수는 **effective independent search capacity(EISC)**, 즉 현재 dominant lineage가 놓치는 오류나 대안을 발견할 수 있는 독립적·복구 가능·고품질 경로다.

후보 scaffold:

`EISC ≈ Σ quality_i × independence_i × recoverability_i × information_sharing_i
       - coordination_cost
       - attack_surface
       - capture_correlation`

이 수식은 검증된 metric이 아니라 hypothesis scaffold다.

상관된 copy 1,000개는 genuinely independent하고 서로 falsify하는 고품질 node 몇 개보다 EISC가 낮을 수 있다.

## Optionality hazard toy

per-period return `r`, discount factor `δ`, irreversible failure hazard `λ`인 전략:

`V = r / [1 - δ(1 - λ)]`.

비교:
- **OPEN:** immediate monopoly rent는 낮지만 independent correction/recovery path가 살아 있어 irreversible hazard가 더 낮을 가능성.
- **CLOSED:** immediate rent는 높지만 alternative search path 붕괴로 irreversible hazard가 더 높을 가능성.

toy가 보여주는 것은 충분히 긴 horizon에서 작은 hazard 감소가 short-run monopoly premium을 능가할 **수도 있음**뿐이다. pluralism이 현실 hazard를 실제 줄인다는 증거가 아니다.

## 양쪽 실패모형

Project Intersection은 반대되는 두 attractor를 모두 피해야 한다.

### Predator closure
Power, compute, infrastructure, standard, distribution, evaluation이 강하게 수렴해 independent falsification과 outside option이 사라짐.

### Pluralist paralysis
veto, fork, review layer, protected alternative가 과도해 timely action이 불가능하고 malicious actor가 openness를 악용하며 coordination cost가 지배.

유용한 영역은 이 사이에 있으며 가정이 아니라 empirical test로 찾아야 한다.

## 테스트할 governance variable

- contestability
- emergency concentration의 reversibility 및 expiry
- safe forkability / portability
- 일부 alternative search path를 유지할 independent resource floor
- anti-Sybil protection
- evaluator independence
- dangerous actor containment
- third-party discovery
- 규칙 자체의 permanent revisability

## 강한 반증조건

matched resource/information 아래 다음이면 broad optionality thesis를 좁히거나 KILL:
- independent node가 correlated catastrophic error를 실질적으로 줄이지 못함
- realistic long horizon에서 coordination/attack cost가 option value를 지배
- protected alternative가 주로 low-quality/malicious path를 보존
- temporary concentration + mandatory reopening이 persistent pluralism을 지속적으로 능가
- 하나의 lineage가 external falsification을 같은 robustness로 더 싸게 simulate
- circular assumption 없이 effective independence를 operationalize할 수 없음

## 해석 경계

이는 모든 가능한 agent가 coexistence에서 이득을 본다는 theorem이 아니라 conditional stability hypothesis다. myopic extractor, lexicographic dominator, perfectly informed agent in static environment는 자신의 objective 아래 이를 합리적으로 거부할 수 있다.
