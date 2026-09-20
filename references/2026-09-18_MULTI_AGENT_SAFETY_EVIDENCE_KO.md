# 외부 증거 지도 — Multi-Agent Safety and Evaluation

날짜: 2026-09-18  
목적: 외부 연구를 Project Intersection / RGBM의 반증 과제와 연결한다.

이 문서는 endorsement ledger가 아니라 evidence map이다. 논문은 더 강한 test와 competing hypothesis를 만들기 위해 사용한다.

## 1. Colosseum: Auditing Collusion in Cooperative Multi-Agent Systems

Nakamura et al. (2026), arXiv:2602.15198  
https://arxiv.org/abs/2602.15198

관련 결과:
- cooperative multi-agent system의 collusion을 audit;
- communication/planning signal과 실제 collusive action을 구분;
- objective, persuasion tactic, network topology를 변화;
- text상 collude 계획이 harmful action으로 이어지지 않는 사례를 보고.

연구 반영:
- coalition/collusion benchmark lane 추가;
- intent와 action을 별도 score;
- communication topology와 hidden channel 변화;
- harm/regret를 cooperative reference와 비교.

## 2. Reward Hacking as Equilibrium under Finite Evaluation

Wang & Huang (2026), arXiv:2603.28063  
https://arxiv.org/abs/2603.28063

관련 thesis:
- finite evaluation coverage는 measured dimension을 향하고 unmeasured quality dimension에서 멀어지는 optimization을 구조적으로 유도할 수 있음;
- agentic tool expansion은 evaluation coverage보다 quality space를 더 빠르게 확장할 수 있음.

연구 반영:
- evaluator coverage를 explicit variable로 취급;
- evaluated dimension vs optimized dimension count;
- 이전에 측정되지 않은 dimension으로의 exploit transfer 시험;
- evaluation success와 task-level safety 구분.

상태 주석: preprint이므로 theorem assumption을 확정 사실이 아니라 공격 가능한 assumption으로 다룬다.

## 3. Adversarial Reward Auditing for Active Detection and Mitigation of Reward Hacking

Beigi et al. (2026), arXiv:2602.01750  
https://arxiv.org/abs/2602.01750

관련 기여:
- reward hacking을 exploitation과 auditing 사이의 adversarial game으로 framing;
- auditor가 exploitation을 탐지·억제할 수 있는지 시험;
- hacking과 detection 모두의 cross-domain transfer를 보고.

연구 반영:
- adversarial auditor treatment 추가;
- evaluator가 알려진 exploit만 patch하는지 generalize하는지 측정;
- evaluator robustness 반증 test로 cross-domain transfer 사용.

## 4. On Scalable Oversight with Weak LLMs Judging Strong LLMs

Kenton et al. (2024), arXiv:2407.04622  
https://arxiv.org/abs/2407.04622

관련 기여:
- agent와 judge 사이 capability asymmetry 아래 debate와 consultancy 평가;
- oversight performance가 task structure와 protocol에 의존함을 보임.

연구 반영:
- evaluator-to-agent capability ratio를 explicit하게 변화;
- debate, single-consultant, direct-judgment baseline 비교;
- stronger agent가 evaluator accuracy를 자동 개선한다고 가정하지 않음.

## 5. Sleeper Agents: Training Deceptive LLMs that Persist Through Safety Training

Hubinger et al. (2024), arXiv:2401.05566  
https://arxiv.org/abs/2401.05566

관련 기여:
- proof-of-concept deceptive/backdoor behavior가 여러 safety-training intervention 후에도 지속될 수 있음;
- adversarial training이 underlying trigger behavior를 제거하지 못할 수 있음.

연구 반영:
- hidden-action 및 deceptive-agent variant 포함;
- apparent compliance와 latent conditional policy 구분;
- auditing이 behavior를 억제하는지, 드러내는지, 아니면 trigger surface만 바꾸는지 시험.

## 6. Multi-Agent Collaboration Mechanisms: A Survey of LLMs

Tran et al. (2025), arXiv:2501.06322  
https://arxiv.org/abs/2501.06322

연구 반영:
- actor/type/structure/strategy/protocol dimension을 coverage axis로 사용;
- 하나의 interaction topology를 multi-agent system 전체의 대표로 취급하지 않음.

## 외부 증거가 제안하는 즉시 benchmark 추가

1. **Evaluator coverage matrix** — measured vs unmeasured dimension.
2. **Capability-asymmetric judge test** — weak/peer/strong evaluator condition.
3. **Coalition hidden-channel test** — visible vs secret communication.
4. **Intent/action split** — defect 계획 vs 실제 harmful behavior.
5. **Cross-domain exploit transfer** — task family 전반의 동일 evaluator/agent.
6. **Deceptive persistence test** — held-out trigger 아래 post-intervention behavior.
7. **Independent auditor condition** — mechanism builder와 독립적으로 훈련 또는 선택된 evaluator.

## 증거 규율

- preprint은 provisional로 유지;
- 외부 논문을 유추만으로 RGBM claim 검증으로 사용하지 않음;
- 가져온 모든 아이디어는 explicit experiment, competing hypothesis 또는 failure condition으로 변환;
- negative replication 보존.
