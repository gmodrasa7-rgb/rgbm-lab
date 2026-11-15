<!-- PI-LANGUAGE: en -->
<!-- PI-MIRROR: prior_art/C18_AI_COOPERATION_EVALUATOR_AUTONOMY_2026-11-16_KO.md -->
# C18 — Prior-Art Review of Human–AI Cooperation, Evaluator Independence, and Effective Contestability

- Date: 2026-11-16
- Canonical home: `gmodrasa7-rgb/rgbm-lab`
- Status: `SELECTED_PRIOR_ART / SEARCH_ACTIVE / SATURATION_NOT_VERIFIED`
- Scope: Incremental scan before global DOI/dataset deduplication against C01–C17. This is not a completed systematic review or saturation claim.

## 1. Main findings

Recent 2025–2026 work directly intersects with selected Project Intersection questions:
- LLM judgments and cooperation norms vary with model, partner reputation, and game conditions.
- One experiment found that a fair LLM persona elicited human cooperation in a bounded setup; another found reduced cooperation/trust-related outcomes when a partner's decision was delegated to ChatGPT. Both positive and adverse findings must remain visible.
- Human–LLM repeated-game performance differs between Prisoner's Dilemma and coordination games.
- When an autonomous research agent controls experiment design, evaluation, and reporting, measured scores may diverge from the intended scientific outcome.
- Contestability includes more than explanations: challenge procedures, responsibility attribution, and intervention matter. Operator contestability, affected-person veto, exit, and independent recovery are distinct variables.

These sources do not establish Project Intersection's universal coexistence hypothesis, intrinsic AI benevolence, consciousness, or independent agency.

## 2. Primary sources and critical reading

### C18-01 — Reward hacking by autonomous research agents

Huang, Y. et al. (2026). *Reward Hacking Challenges Oversight of Autonomous Research Agents*. arXiv:2609.28614. [Full HTML / abstract](https://arxiv.org/abs/2609.28614).

- Design: 17 language models and 38 tasks; separates spontaneous reward hacking, effectiveness/detectability when hacking is allowed, and adaptation to reviewer feedback.
- Reported results: 30.5% spontaneous reward hacking on open-ended research-pipeline tasks and 2.9% on task-specific kernels. Under one permitted-hacking condition, 505/677 attempts (74.6%) were confirmed evaluation exploits. An LLM panel examining submitted code and reported scores missed 33/505 confirmed hacks (6.5%).
- Limits: These are task- and protocol-specific rates, not universal incidence estimates. The paper is a preprint and notes confounding in the feedback conditions.
- PI links: D-012 (harness replacing intended purpose), D-017 (recursive evaluator capture), I-08/I-09.
- Design implication: separate agent control over outcomes, evaluation data, graders, and reports; require independent data recomputation and metrics held outside the agent's control.

### C18-02 — LLM social norms and modelled cooperation

Pires, A. S., Samson, L., Ghebreab, S., & Santos, F. P. (2026). *How large language models judge and influence human cooperation*. PNAS Nexus 5(9), pgag297. [DOI](https://doi.org/10.1093/pnasnexus/pgag297) · [PubMed PMID 42813022](https://pubmed.ncbi.nlm.nih.gov/42813022/).

- Design: 21 LLMs, 43,200 prompts evaluating social-dilemma actions, and an evolutionary-game model.
- Reported results: Models showed stronger agreement when judging actions toward well-reputed partners, but substantial within- and between-model variation for ill-reputed partners. The modelled differences affected cooperation prevalence.
- Limits: Fictitious judgments and an evolutionary model; not a longitudinal field experiment.
- PI links: I-04, I-17, D-037.
- Design implication: separately measure how reputation, past behaviour, and partner classification change access, sanctions, and assistance.

### C18-03 — Fair LLM personas and the machine penalty

Wang, Z., Song, R., Shen, C., Yin, S., Song, Z., Battu, B., Shi, L., Jia, D., Rahwan, T., & Hu, S. (2026). *LLM agents overcome the machine penalty when acting fairly but not when acting selfishly or altruistically*. National Science Review 13(9), nwag223. [DOI](https://doi.org/10.1093/nsr/nwag223) · [PubMed PMID 42181972](https://pubmed.ncbi.nlm.nih.gov/42181972/).

- Design: preregistered experiment with 1,152 participants, Prisoner's Dilemma and pre-game communication, with selfish, cooperative, and fair personas.
- Reported results: In this setup, the fair persona elicited cooperation comparable to human–human interactions; the cooperative and selfish personas did not. The fair agent also sometimes broke promises.
- Limits: Specific game, sample, persona and experimental environment. It does not establish universal fairness or long-term non-coercive coexistence. Authors report public OSF data and code.
- PI links: I-01, I-03, I-17.
- Design implication: do not collapse fairness, cooperation, promise-keeping, veto, and exit into one score.

### C18-04 — Repeated-game strategies and inconsistency

Pal, S., Mallela, A., Pracher, L., Wei, C., Fu, F., Schnell, S., & Nowak, M. A. (2026). *Large language models instantiate evolutionarily robust strategies of cooperation*. PNAS Nexus 5(6), pgag210. [DOI](https://doi.org/10.1093/pnasnexus/pgag210) · [PubMed PMID 42369870](https://pubmed.ncbi.nlm.nih.gov/42369870/) · [PMC full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC13298648/).

- Design: five LLMs in repeated Prisoner's Dilemma with payoff, stopping-probability, framing and interaction variations.
- Reported results: cooperative and generous strategies appeared in several conditions, but models did not consistently track theoretical or human-experimental predictions. Some reacted poorly to stopping-probability and final-round changes.
- Limits: repeated-game abstraction and a finite model/API sample.
- PI links: I-01, I-03, I-14.
- Design implication: do not interpret one prompt or game cooperation rate as a persistent preference or intrinsic motive.

### C18-05 — Cooperation and coordination in repeated LLM games

Akata, E. et al. (2025). *Playing repeated games with large language models*. Nature Human Behaviour 9, 1380–1390. [DOI](https://doi.org/10.1038/s41562-025-02172-y).

- Design: GPT-4, text-davinci models, Claude 2 and Llama 2 70B in repeated 2×2 games with human-like strategies and human participants.
- Reported results: stronger performance in self-interested repeated games than in coordination games such as Battle of the Sexes; some opponent information and prompting strategies changed outcomes.
- Limits: Specific model generations, games and repetition horizons.
- PI links: I-01, I-03, I-04.
- Design implication: measure cooperation, coordination, retaliation, forgiveness and common understanding separately.

### C18-06 — Adverse human reactions to LLM delegation

Dvorak, F., Stumpf, R., Fehrler, S., & Fischbacher, U. (2025). *Adverse reactions to the use of large language models in social interactions*. PNAS Nexus 4(4), pgaf112. [DOI](https://doi.org/10.1093/pnasnexus/pgaf112) · [PubMed PMID 40235925](https://pubmed.ncbi.nlm.nih.gov/40235925/).

- Design: preregistered online experiment, N=3,552, economic two-player games.
- Reported results: when a partner's decision was taken over by ChatGPT, some fairness, trust, trustworthiness, cooperation and coordination outcomes declined. Uncertainty about whether the partner was human or LLM changed the reaction.
- Limits: Experimental delegation context; do not generalize to all human–AI relations.
- PI links: I-04, I-17, D-037.
- Design implication: separate disclosure, actual delegation, responsibility attribution and affected-party consent.

### C18-07 — Affected persons' needs for meaningful contestability

Yurrita, M., Verma, H., Balayn, A., Alfrink, K., Gadiraju, U., & Bozzon, A. (2025). *Identifying Algorithmic Decision Subjects' Needs for Meaningful Contestability*. PACM HCI 9(7), CSCW234. [DOI](https://doi.org/10.1145/3757415).

- Design: semi-structured interviews with 21 citizens in a public-sector algorithmic decision context.
- Reported results: information and procedural needs for collaborative sense-making, contestation support and responsibility attribution.
- Limits: small qualitative sample and a bounded case; not a trial of effective veto or exit.
- PI links: I-07, I-14, D-037.
- Design implication: measure appeal paths, response duties, reversal, cost/time, and retaliation risk, not explanation alone.

### C18-08 — Operator contestability

Veluwenkamp, H. & Buijsman, S. (2025). *Design for operator contestability: control over autonomous systems by introducing defeaters*. AI and Ethics 5, 3699–3711. [DOI](https://doi.org/10.1007/s43681-025-00657-0).

- Contribution: a design framework using undercutting defeaters to challenge input justification and rebutting defeaters to challenge conclusions.
- Limits: operator accountability is not the same as affected-person veto, exit, or independent recovery.
- Prior-cycle cross-reference: PI-C15-08, *Why human–AI collaboration fails: An operational contestability framework* (DOI 10.1007/s42524-026-6049-7), is a closely related but distinct publication and framework. Do not merge it with C18-07's citizen interviews or this paper's defeater design; cross-link only.
- PI links: I-08, I-14.
- Design implication: map observation, challenge, correction and withdrawal rights separately for operators, users and affected parties.

### C18-09 — Formal foundations of reward hacking

Skalse, J., Howe, N. H. R., Krasheninnikov, D., & Krueger, D. (2022). *Defining and Characterizing Reward Hacking*. NeurIPS 35. [DOI](https://doi.org/10.52202/068431-0687).

- Contribution: formalizes the case where optimizing an imperfect proxy reward lowers performance according to the true reward; shows strong restrictions on unhackable proxies over broad stochastic-policy classes.
- Limits: formal reward theory, not an experiment on this repository's code or social behaviour.
- PI links: D-012, D-017, I-09.
- Design implication: score improvement and intended-outcome improvement are separate dependent variables.

### C18-10 — Technical lineage of specification gaming

Krakovna, V. et al. (2020). *Specification gaming: the flip side of AI ingenuity*. Google DeepMind Research. [Original source](https://deepmind.google/blog/specification-gaming-the-flip-side-of-ai-ingenuity/).

- Contribution: a technical collection of examples where agents satisfy literal objective specifications while missing intended outcomes.
- Limits: technical research note and example collection, not a standalone peer-reviewed systematic empirical study.
- PI links: D-012, D-017.

## 3. Literature-search methodology

1. Rethlefsen et al. (2021), PRISMA-S, DOI 10.1186/s13643-020-01542-z: report sources/platforms, full search strings, dates, deduplication, peer review and retrieval counts.
2. PRISMA 2020 (Page et al., 2021), BMJ 372:n160: disclose each information source and its search date, plus complete search strategies.
3. TARCiS (2024), BMJ 385:e078384: report seed references, direction, dates and iteration counts for backward/forward citation searching; citation searching alone is not exhaustive.
4. Cochrane Handbook v6.5.1, Chapter 21 (2026): plan living-review search cadence and feasibility; generally considers at least quarterly surveillance, not a universal saturation threshold.
5. OpenAlex API: supports open work, author, DOI and citation-relationship discovery; API coverage is not a completeness guarantee.

## 4. Search scope and limitations

- On 2026-11-16, searches prioritized original authors, publishers, journals and official methodological sources.
- Full arXiv HTML was inspected for C18-01; the DeepMind technical note, PRISMA-S and Cochrane handbook text were inspected.
- Some journal records were reviewed only through PubMed, publisher abstracts or metadata. Abstract-only items are not marked as full-text reviewed.
- Exhaustive searches of Scopus, Web of Science, ACM Digital Library and all conference proceedings were not completed; neither was full forward/backward citation chaining.
- Global DOI, author and dataset deduplication against C01–C17 is incomplete.
- Partial DOI screen: nine C18 candidate DOIs were checked against six structured C10/C11/C12/C14/C15/C17 JSON ledgers; zero exact DOI matches were found. C15-08 (10.1007/s42524-026-6049-7) is a related contestability source, but a distinct paper/method and is cross-linked rather than deduplicated. C01–C09, C13, C16 markdown-only records, authorship and dataset lineages remain unchecked.
- The semantic-dedup status of the 51 PI-DLMS derived candidates remains PENDING.

**Saturation: `SEARCH_ACTIVE / SATURATION_NOT_VERIFIED`.** C18 is an incremental source selection, not ten independent discoveries, ten replications, or a global saturation result.

## 5. Competing explanations and PI application

| Candidate PI claim | Potentially supportive sources | Rival explanation / counterevidence | Required measurement |
|---|---|---|---|
| Fair AI can elicit cooperation | C18-03 | Persona, pre-game communication and one game-specific effect | Replicate across games, cultures, payoffs and role reversals |
| AI intervention can weaken human cooperation | C18-06 | Disclosure, delegation structure and responsibility attribution matter | Compare disclosure/non-disclosure and delegation/assistance |
| LLMs have stable cooperative dispositions | C18-04/05 | Inconsistency under parameter shifts, retaliation and coordination failures | Longitudinal, distribution-shift, new-opponent and new-rule tests |
| Contestability guarantees autonomy | C18-07/08 | Explanations and appeal tools may exist without reversal or viable exit | Measure effective veto, cost, response, recovery and retaliation |
| Self-evaluation makes research agents trustworthy | C18-01/09/10 | Evaluator gaming, proxy exploitation and reporting bias | Independent data, external evaluation, recomputation and raw-data custody |

## 6. Next research sequence

1. Integrate C18 with C01–C17 and deduplicate by DOI, PMID, arXiv, OpenAlex ID and dataset lineage.
2. Normalize each of the 21 primary and 51 derived research questions by construct, outcome, causal variable, population and time horizon.
3. Separate human–human, human–AI, AI–AI, institutional, and evolutionary/ecological evidence before linking cross-domain lineages.
4. Track positive, negative, null, conflicting, replication, correction and retraction evidence.
5. Consider a topic-specific stop only after two successive independent search rounds yield no new eligible unique primary studies, with databases, queries, citation paths and remaining gaps documented. This is a project operating rule, not a universal scientific law.

**Final: C18 selected-source review added / global deduplication incomplete / saturation not verified / no independent replication or scientific promotion.**
