# BlueDot Career Transition Grant — Application-Ready Core — 2026-09-15

**State:** Ready draft. Do not mark Formal Submitted until the official BlueDot application form is completed.

**Applicant:** Eunpyo Lee, independent AI-safety researcher, South Korea  
**Proposed transition:** 90 days full-time to establish a sustained, falsification-first AI-safety evaluation research track, with a hard 30-day evidence gate.  
**Recommended request:** KRW 18,000,000 for 90 days. If the form requires another currency, convert at submission-time FX rather than freezing an old rate.

## Short answer — what transition am I making?

I am transitioning from an unstable independent-research situation into full-time AI-safety evaluation work with externally inspectable outputs. My focus is adversarial evaluation of multi-agent and automated-research systems: practical exit, hidden stakeholders, evaluator capture, power asymmetry, preference shaping, and failure modes where an apparently sensible optimizer removes information or participants that do not help its immediate objective.

The aim of the grant is not to preserve one broad theory. It is to establish whether I can repeatedly turn hypotheses into executable tests, find failures, preserve negative results, and produce work that independent reviewers can attack or reproduce.

## Recent evidence that I am already moving

Over the last several weeks I have built a versioned research system rather than only writing conceptual notes. It includes experiments, adversarial tests, regression tests, a correction ledger, explicit completion gates, and reproducibility checks.

The most useful evidence is the correction trail:

- an earlier resource-allocation model was retracted as coexistence evidence after role-reversal exposed a disposability failure;
- an E011 preference-shaping evaluation was reworked after finding that comparison denominators and random-number pairing changed the apparent Pareto frontier;
- diagnostic signals were separated from causal action gates after finding that a good-looking audit metric did not necessarily change behavior;
- a recursive improvement controller was tightened after finding cases where declaration-level safeguards were not causally connected to selection/action;
- the repository now has CI checks for the evidence ledger, completion gate, edge-case corpus, and long-term-memory/provenance integrity.

This is still mostly internal/synthetic evidence. I do not treat it as proof of general AI safety. The next step is to make the strongest pieces easier for outsiders to reject, reproduce, or improve.

## Work sample

Primary reviewer-safe work sample prepared:

**Project Intersection — Reviewer-Safe AI Safety Evidence Note — 2026-09-13**

A Google Drive source copy is retained in `/RGBM/03_EVIDENCE/`. A PDF version has already been sent in external research/funding inquiries. For the application, upload the reviewer-safe PDF or provide an explicitly shareable copy; do not expose the private research repository as a substitute for a reviewer-safe sample.

Supporting evidence available on request includes dated experiment outputs, failure/correction records, CI results, and code from the private repository.

## Why funding materially changes the path

My present bottleneck is continuity, not a shortage of research questions. Without protected time, work fragments into short emergency decisions and it becomes difficult to maintain untouched holdouts, rerun expensive evaluations, package reproducible artifacts, and solicit external attacks.

The grant would change four things:

1. **full-time continuity:** a defined period where research does not compete with immediate income search every day;
2. **better evidence:** enough compute/API budget for repeated and isolated evaluations instead of one-off demonstrations;
3. **external attackability:** time and small reviewer/bounty budget to get criticism from people outside the current reasoning loop;
4. **career evidence:** a compact, inspectable work sample that can be used to seek research roles, collaborations, or follow-on funding even if the underlying hypotheses fail.

## Theory of change

Advanced AI development increasingly involves multiple models, automated research loops, evaluators, filters, and tool-using agents. A safety mechanism can look effective in a local benchmark while failing because the evaluator is captured, the comparison population changes, an affected stakeholder is omitted, an exit option is only nominal, or a diagnostic is not causally connected to the action layer.

My intended contribution is a small adversarial-evaluation program that makes those failure modes executable and hard to hide. The direct output is not a claim that I have solved alignment; it is better tests and better failure evidence. If those tests are useful, they can improve how researchers evaluate scalable oversight, multi-agent interaction, automated alignment research, and recursive improvement systems. If the tests fail to transfer outside my own toy settings, that is a decision-relevant negative result and a reason to redirect the career path.

## 30-day hard gate

By day 30 I will produce:

1. one reviewer-safe reproduction package for a narrow benchmark;
2. a cleaned adversarial test set covering at least practical exit, omitted stakeholders, evaluator/action decoupling, and power reversal;
3. one untouched or lineage-separated holdout evaluation;
4. an updated failure/correction ledger with explicit `KEEP / MODIFY / KILL / HOLD` decisions;
5. at least one external review/attack request with the request and outcome recorded;
6. a short decision memo: continue, narrow, pivot, or stop this research direction.

Failure to produce an attackable package by this gate is evidence against continuing the same plan unchanged.

## Days 31–90

Conditional on the 30-day gate:

- improve the benchmark based on external criticism;
- run cross-environment or historical-transfer tests rather than only more synthetic variants;
- package one strong external-facing research artifact;
- apply to or collaborate with relevant AI-safety evaluation/alignment groups using the work sample;
- produce an end-of-period assessment of which claims survived and which career direction has the strongest evidence.

If the 30-day evidence is weak, the remaining period shifts toward replication of established external work, skill-gap closure, and applications rather than protecting the original hypothesis.

## Milestones and decision points

### Gate A — Reproducible object
A technically competent outsider can understand what is being tested and rerun the key result without needing the full private research history.

### Gate B — Independent criticism
At least one person or organization outside the current human-model loop is invited to attack the work. No-response is recorded as no-response, not external validation.

### Gate C — Transfer
At least one key distinction is tested outside the exact environment that generated it. Synthetic success alone cannot promote a general safety claim.

### Gate D — Career evidence
At least one artifact is good enough to use in a serious research/fellowship/job application, whether its scientific result is positive or negative.

## Budget — KRW 18,000,000 / 90 days

- **KRW 12,000,000 — protected full-time continuity:** three months of basic living/research continuity while working full-time on the transition.
- **KRW 3,000,000 — compute/API/evaluation costs:** repeated model calls, isolated reruns, and adversarial evaluations.
- **KRW 1,500,000 — external review/reproducibility:** reviewer or test bounties where appropriate, reproduction support, and evidence packaging.
- **KRW 1,500,000 — publication/translation/tooling/contingency:** reviewer-safe English material, hosting, specific research tools, and unexpected research costs.

Budget categories can be adjusted to BlueDot guidance. Do not disguise continuity funding as compute; the Career Transition route exists specifically to support full-time transition.

## What could make this plan fail?

1. **The work may be too idiosyncratic.** Internal tests may not transfer to problems other researchers care about. Response: require external criticism and cross-environment testing early.
2. **I may overbuild the framework.** A large ontology can hide the absence of a useful benchmark. Response: the 30-day gate requires one small attackable artifact, not a grand unified theory.
3. **Model-generated research may create false independence.** Multiple models can share assumptions or training lineage. Response: do not count model agreement as external replication; seek human/external-source attacks and preserve correlated-evidence warnings.
4. **Funding can create sponsor-pleasing pressure.** Response: funders receive no conclusion veto; failed claims and negative results stay in the dated record.
5. **My technical background is nontraditional.** Response: make executable artifacts, corrections, reproducibility, and external review carry more weight than credentials; use the grant period to identify concrete skill gaps instead of assuming them away.

## Why this is a career transition rather than only a project grant

The discrete benchmark is the vehicle for testing a broader transition: whether I can become a sustained contributor to AI-safety evaluation/research. The grant period is successful if it produces credible evidence about that career hypothesis, including evidence that I should narrow or redirect. The proposed work can therefore fail scientifically while the transition experiment still yields useful information.

## Reporting fit

I can provide short weekly updates structured as:
`output -> evidence -> what changed -> next test -> continue/narrow/pivot decision`.

At the end I can provide a compact report separating:
- what was produced;
- which hypotheses survived or failed;
- external criticism received;
- what changed in my career plan;
- next steps and any unused funds if circumstances materially change.

## Submission checklist

- [ ] Open the current official Career Transition Grant application form.
- [ ] Upload or attach a reviewer-safe work sample that the reviewer can actually access.
- [ ] Convert KRW budget only if the form requires another currency, using submission-time FX.
- [ ] Keep the 30-day gate and 90-day transition distinct.
- [ ] State that current evidence is mostly synthetic/internal; do not imply external validation.
- [ ] Submit through the official form.
- [ ] Save the confirmation URL/email before advancing state to `Formal Submitted`.
