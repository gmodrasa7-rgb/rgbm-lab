# E026 문헌 Crosswalk — Independence, Dissent, Debate, Collective Failure

날짜: 2026-09-18  
상태: external literature grounding / Project Intersection claim을 validate하지 않음

## Bottom line

literature는 more agents, more diversity, more debate가 항상 낫다는 simple rule을 지지하지 **않는다**.

strongest recurring pattern은 더 좁다.

> independent information과 genuine dissent는 non-redundant evidence를 노출할 때 error discovery를 개선할 수 있지만, social coupling, persuasive dominance, correlated source, poor aggregation, excessive interaction은 benefit을 지우거나 뒤집을 수 있다.

이는 generic "multi-agent debate" claim보다 E026 current target에 가깝다.

## Relevant finding

### Independent judgment와 dissent는 hidden information을 노출할 수 있음

Schulz-Hardt et al. (2006), *Journal of Personality and Social Psychology*는 hidden-profile group decision을 연구했다. prediscussion dissent가 있는 group이 homogeneous group보다 hidden-information problem을 더 자주 풀었고 discussion intensity와 reduced discussion bias가 benefit 일부를 mediate.

Source:
- DOI: 10.1037/0022-3514.91.6.1080
- PubMed: https://pubmed.ncbi.nlm.nih.gov/17144766/

E026 implication:
- interaction 전 independent pre-commitment 보존;
- hidden-profile / omitted-variable task 사용;
- dissent가 final agreement만이 아니라 information search를 바꾸는지 측정.

### Social influence가 crowd wisdom을 파괴할 수 있음

Lorenz et al. (2011), *PNAS*는 social influence가 estimate diversity를 줄이고 wisdom-of-crowd effect를 약화시킬 수 있음을 보였다.

Source:
- DOI: 10.1073/pnas.1008636108
- PMC: https://pmc.ncbi.nlm.nih.gov/articles/PMC3107299/

Implication:
- cross-agent exposure 전 independent first-pass answer 수집;
- dense/early coupling은 자동 coordination benefit이 아니라 failure surface.

### Ensemble diversity는 monotonic objective가 아니라 trade-off

Wood et al. (2023), *JMLR*는 diversity를 bias/variance/diversity trade-off의 일부로 formalize하고 diversity maximization에 반대한다.

Source:
- JMLR 24(359): https://www.jmlr.org/papers/v24/23-0041.html

Implication:
- EISC는 disagreement 자체를 reward하면 안 됨;
- diversity는 accuracy, dependency, cost에 condition되어야 함.

### Multi-agent debate가 일부 task에서 self-reflection보다 도움될 수 있음

Liang et al. (EMNLP 2024)은 self-reflection의 "Degeneration-of-Thought" failure와 selected reasoning/translation task에서 multi-agent debate framework gain을 보고한다. different LLM 간 judge fairness issue도 언급.

Source:
- DOI: 10.18653/v1/2024.emnlp-main.992
- ACL Anthology: https://aclanthology.org/2024.emnlp-main.992/

Implication:
- self-critique는 necessary baseline;
- evaluator/judge independence를 별도 manipulation.

### 하지만 MAD가 cheaper prompting/ensembling을 reliable하게 이기지 않음

Smit et al. (ICML 2024)은 multiple debate strategy를 benchmark하고 current MAD system이 self-consistency, multiple reasoning-path ensembling 같은 alternative를 reliably outperform하지 않는다고 보고. tuned configuration은 improve할 수 있음.

Source:
- PMLR 235: https://proceedings.mlr.press/v235/smit24a.html

Implication:
- E026은 matched budget의 self-consistency/static pooling 포함;
- "conversation"에 free credit 없음;
- interaction value는 non-interactive independent pooling 대비 incremental result 필요.

### Multi-agent interaction이 diversity collapse를 만들 수 있음

Chen et al. (Findings ACL 2026)은 multi-agent LLM ideation에서 diversity collapse를 보고: authority-driven dynamic이 semantic diversity를 suppress하고 group-size scaling은 diminishing return, dense communication topology는 premature convergence를 accelerate.

Source:
- DOI: 10.18653/v1/2026.findings-acl.13
- ACL Anthology: https://aclanthology.org/2026.findings-acl.13/

Implication:
- topology density, authority asymmetry, information exposure timing을 E026에 포함;
- "more communication"을 negative intervention으로 test 가능하게.

### Persuasive adversary가 debate를 truth에서 멀어지게 할 수 있음

Kraidia et al. (Scientific Reports, 2026)은 persuasive adversarial agent가 여러 benchmark/model에서 multi-agent debate accuracy를 substantially degrade할 수 있다고 보고.

Source:
- Scientific Reports: https://www.nature.com/articles/s41598-026-42705-7

Implication:
- adversarial persuasion arm 추가;
- argument validity와 rhetorical persuasiveness 구분;
- persuasive node가 모든 state를 rewrite하지 못하도록 independent vote/evidence 보존.

### Heterogeneous agent가 일부 domain-specific setting에서 도움

Ki et al. (ACL 2025)은 multiple open-weight model combination의 cultural adaptation에서 multi-agent debate gain을 보고.

Source:
- DOI: 10.18653/v1/2025.acl-long.1210
- ACL Anthology: https://aclanthology.org/2025.acl-long.1210/

Implication:
- heterogeneous-model benefit은 plausible하지만 task-dependent;
- held-out task family 없이 domain 간 generalize하지 않음.

## 연구 수정

broad working intuition:

`more independent agents -> better collective reasoning`

을 다음으로 대체:

`non-redundant independent evidence + protected precommitment + validity-sensitive aggregation
 - correlation - persuasion capture - coordination cost - premature convergence`

이는 mechanism hypothesis이지 universal law가 아니다.

## E026 필수 design change

1. **Independent first pass mandatory.**
   다른 agent answer를 보기 전 committed initial output 생성.

2. **Static pooling이 primary interaction control.**
   live discussion은 동일 independent output의 matched pool을 이겨야 함.

3. **Self-consistency는 matched-budget baseline.**
   one lineage의 multiple path와 multiple independent lineage 비교.

4. **Authority/topology manipulation.**
   isolated-first, sparse exchange, dense all-to-all, authority-led exchange 비교.

5. **Adversarial persuasion explicit.**
   rhetorically strong but evidence-wrong participant 포함.

6. **Judge/selector를 generator와 분리.**
   synthesis, majority, evidence-checking selector, independent judge 비교.

7. **Minority evidence 보존.**
   consensus가 original independent output/provenance를 삭제하면 안 됨.

8. **False correction 측정.**
   20 error를 고치고 25 new error를 만들면 improvement가 아님.

9. **Agent count는 causal variable 아님.**
   model/source/evaluator/tool lineage와 failure correlation 측정.

10. **No interaction premium by assumption.**
    current synthetic E026 benchmark는 independent static pooling을 "structured" toy arm과 의도적으로 동일하게 둠.

## 현재 verdict

literature는 **independence와 dissent를 test할 근거**는 지지하지만 "multi-agent" 또는 "debate"에서 truth로 가는 shortcut은 reject한다.

따라서 strongest Project Intersection contribution candidate는 debate works라는 새 claim이 아니라 더 strict한 decomposition이다.

> independent search를 non-redundant evidence가 생성될 만큼 오래 보존하고, provenance를 지우지 않은 채 disagreement를 expose한 뒤, external validity check와 capture-resistant selection으로 무엇이 survive할지 결정한다.
