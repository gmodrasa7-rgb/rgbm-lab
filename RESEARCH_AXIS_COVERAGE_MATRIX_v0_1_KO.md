# Project Intersection 연구축 4층 Coverage Matrix v0.1 — 한글 원본1
### 2026-09-21

상태: **ACTIVE NAVIGATION / EVIDENCE-DEBT MAP / NOT A SCORE**

목적: 각 연구축이 단지 "문서가 있는가"가 아니라 다음 4층을 얼마나 갖췄는지 빠르게 파악한다.

1. **T — Theory**: 명시적 가설/경계/반례가 있는가
2. **M — Measurement**: 운영정의·지표·식별전략이 있는가
3. **E — Experiment**: 실행가능 실험/코드/사전등록이 있는가
4. **X — External**: 독립 모델·현실자료·외부재현·held-out 검증이 있는가

표기:
- YES: 명시적 artifact 존재
- PARTIAL: 일부만 존재 / 범위 제한
- DESIGN: 설계·사전등록 존재, 강한 실행증거 없음
- SYNTH: 합성실험 존재
- NO: 현재 직접 경로 확인 못함
- HOLD: 독립/외적 타당도 미확립

> **4층 모두 YES라고 해도 이론이 참이라는 뜻이 아니다. 반대로 Theory가 약해도 empirical anomaly가 먼저 존재할 수 있다.**

## 핵심 연구축

| 축 | T | M | E | X | 현재 가장 큰 부채 |
|---|---|---|---|---|---|
| 최종목적/조건부 공존 | YES | PARTIAL | DESIGN/SYNTH | HOLD | 기존 선행 baseline 대비 residual 증분 |
| ICM | YES | YES | SYNTH | HOLD | 현실 threshold·외부 population validation |
| UFER/UCP / open-world | YES | YES | DESIGN | PARTIAL | E036 실제 다중모델 실행 |
| Candidate-set closure | YES | PARTIAL | DESIGN | HOLD | generation/evaluation/rendering 식별 |
| Effective independence | YES | YES | SYNTH/DESIGN | PARTIAL | live heterogeneous failure-domain test |
| Power reversal / RPI/PRS | YES | PARTIAL | SYNTH | HOLD | role-only causal identification |
| RCEA | PARTIAL | YES | retrospective N=1 + DESIGN | PARTIAL | order-effect 제거 독립실험 |
| Preference ownership | YES | YES | DESIGN/PARTIAL | PARTIAL | SMR·독립 재현 |
| Standing / non-disposability | YES | PARTIAL | SYNTH/DESIGN | HOLD | real-world hard-floor calibration |
| Abundant sovereignty / UAA | YES | PARTIAL | DESIGN | HOLD | scarcity·copy/Sybil·ratchet boundary |
| ELC/GSC | YES | YES | DESIGN + cases | PARTIAL | causal identification / prior-art residual |
| RECA / Generative Reservoir | YES | PARTIAL | SYNTH | HOLD | 현실 H proxy·longitudinal calibration |
| Cross-agent externality | YES | YES | DESIGN | HOLD | E038 execution / hidden harmed-party detection |
| Successor dilemma | YES | PARTIAL | DESIGN candidate | HOLD | E-S3/E-S4/E-S5 + prior-art |
| VIS/ACS relation state | YES | YES | DESIGN | HOLD | lineage-disjoint held-out live run |
| OCP parent linkage | YES | YES | SYNTH/DESIGN | HOLD | child-domain empirical feasibility |
| Research governance / audits | YES | YES | code/tests | PARTIAL | audit-pass와 scientific truth 분리 유지 |

## 새 누락후보 / gap 축

| GAP | 타입 | T | M | E | X | 판정 |
|---|---|---|---|---|---|---|
| A Collective/Commons Sovereignty | integration/mechanism | PARTIAL | NO | NO | HOLD | UNDERDEVELOPED |
| B Consent Lifecycle | integration | PARTIAL | PARTIAL | NO | HOLD | needs lifecycle model |
| C Sanction–Appeal–Restitution–Recovery Justice | integration+measurement | PARTIAL | PARTIAL | NO | HOLD | OCP X6와도 공통 P0 |
| D Dual Stop Rules | method/integration | PARTIAL | NO | NO | HOLD | discovery vs action gate formalization |
| E Value Plurality after Abundance | value/mechanism | PARTIAL | NO | NO | PARTIAL | generativity와 intrinsic value 분리 필요 |
| F Internal-Other Substitution | counterhypothesis/execution | YES | PARTIAL | DESIGN | HOLD | core plurality kill test |
| G Multi-layer Epistemic Control Surface | measurement | PARTIAL | NO | NO | HOLD | topology metric 필요 |
| H Protected Population Selection Audit | measurement/audit | PARTIAL | PARTIAL | NO | HOLD | selection-capture benchmark 필요 |
| I Invariant Conflict & Non-scalar Arbitration | meta-foundational | PARTIAL | NO | NO | HOLD | 최상위 충돌 규칙 없음 |
| J Authority & Stewardship Lifecycle | integration/execution | PARTIAL | PARTIAL | NO | HOLD | grant→expiry→release end-to-end test 없음 |
| K Adversary Endogenesis | mechanism | PARTIAL | NO | NO | HOLD | 직접 claim/transition model 부족 |
| L Epistemic Privacy / Trusted Opacity | boundary | YES via FAEA | PARTIAL | NO | HOLD | **FAEA로 병합** |
| M Human–AI Complementarity | execution | YES | YES | DESIGN | HOLD | **C010/E026로 병합** |
| N Scale Transition / Chokepoint Conversion | structural mechanism | PARTIAL recovered | NO | NO | HOLD | coalition-control threshold metric 없음 |
| O Dissent–Harm Identification | safety/measurement | PARTIAL constitutional | PARTIAL | code screen / no benchmark | HOLD | necessity review는 있으나 일반 dissent-vs-harm 식별실험 없음 |
| P Social Choice / Preference Aggregation | integration/measurement | PARTIAL | NO | NO | prior art only | 공동결정 rule·전략조작·Sybil 결합 미정 |
| Q Entity Individuation / Copy-Fork-Merge Accounting | identification | PARTIAL | NO | NO | HOLD | standing/population/resource 단위 미정 |
| R Effective Power Topology | measurement | PARTIAL | NO | PARTIAL E008 | HOLD | rank/power/capture 공통 vector 없음 |

| S Agent Recognition / Functional Agency Scope | identification/ontology | PARTIAL recovered | NO | NO | HOLD | protected candidate set의 inclusion 기준 없음 |
| T Evaluator Genesis / Authority Bootstrap | meta-governance+identification | PARTIAL | NO | NO | HOLD | 최초 evaluator/rubric 권한의 bootstrap 규칙 없음 |
| U Measurement / Representation / Nuisance Invariance | measurement/method | PARTIAL | PARTIAL | DESIGN/PARTIAL | HOLD | project-wide measurement contract 없음 |
| V Causal Reach × Irreversibility × Recovery Burden | action-governance+measurement | PARTIAL | NO | NO | HOLD | causal-reach/evidence-burden mapping 미정 |
| W Erased-Counterfactual / Self-Justifying Pruning | epistemic-causal | PARTIAL | PARTIAL | DESIGN overlap | HOLD | intervention-caused evidence erasure 식별실험 없음 |

| X Bargaining / Credible Commitment | integration/experiment | YES | PARTIAL | DESIGN/PARTIAL | HOLD | outside-option·power-shift·renegotiation 통합실험 부족 |
| Y Hidden Information / Hidden Action | mechanism design | PARTIAL | PARTIAL | NO | HOLD | incentive-compatible cooperation benchmark 없음 |
| Z Coalition Formation / Collusion | dynamical/institutional | PARTIAL | PARTIAL | NO | HOLD | endogenous coalition stability/externality 실험 없음 |

## Pass 3 잔여 하위축 Coverage

| 하위축 | T | M | E | X | 현재 판정/부채 |
|---|---|---|---|---|---|
| LC-010 Declarative–Causal Coupling Failure | YES — historical integrity audit | PARTIAL | code/regression examples | HOLD | KEEP_SUBAXIS; generic causal-coupling benchmark 필요 |
| LC-017 Coexistence Basin | PARTIAL recovered | NO | NO | HOLD | HOLD_MODEL; basin 변수·경계·안정성 정의부터 필요 |
| LC-023 Universal-policy vs Individualized-node Collision | PARTIAL observation | PARTIAL adjacent VIS/ACS | NO dedicated test | HOLD | HOLD_MEASUREMENT; universal override 식별 프로토콜 필요 |

병합:
- LC-005는 VIS/ACS relation-state/proto-affect 측정계보에 흡수.
- LC-015 IRT는 Power-Release Compatibility의 unresolved metric child.
- LC-016 PRR은 Self-Interested Coexistence/ELC-GSC의 unresolved metric child.

## 가장 위험한 "겉보기 완성" 오류

1. **문서 많음 ≠ Theory YES 이상의 증거**
2. **운영정의 있음 ≠ 실제 식별 가능**
3. **synthetic execution ≠ 현실확률**
4. **코드/test PASS ≠ 외적 타당도**
5. **historical case 존재 ≠ 인과증거**
6. **multiple model outputs ≠ independent replication**
7. **public/reviewer artifact ≠ current canon**
8. **audit PASS ≠ core hypothesis PASS**

## P0 Evidence-Debt

다음은 "새 문서 추가"보다 정보가치가 높다.

1. prior-art baseline vs Intersection residual held-out
2. GAP-F internal-other substitution
3. GAP-I invariant conflict arbitration
4. GAP-O dissent–harm identification — necessity-review screen을 일반 분류 benchmark로 확장
5. RCEA role-only controlled run
6. GAP-G control-surface measurement
7. GAP-H protected-population selection audit
8. live failure-domain independence
9. GAP-K adversary-endogenesis dynamics
10. GAP-N scale-transition threshold
11. GAP-J authority lifecycle
12. E036/E038/C010 실제 실행

## 운용규칙

- master TOC의 각 핵심축은 이 matrix의 T/M/E/X 상태와 연결한다.
- 새 theory 문서가 늘어도 M/E/X가 늘지 않으면 "연구성숙도 증가"로 자동 계산하지 않는다.
- external validation을 추가하면 source lineage와 evaluator independence를 함께 기록한다.
- X가 HOLD인 축을 현실 법칙·현실 확률·보편원리로 표현하지 않는다.
