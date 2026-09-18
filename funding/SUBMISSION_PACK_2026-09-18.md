# Submission Pack — 2026-09-18

Use this file only for authenticated external forms. Keep the research repository `main` free of operational funding state.

## Identity block

Name: Eunpyo Lee  
Role: Independent AI-safety researcher  
Country: South Korea  
Project: Project Intersection  
Research focus: falsification-first multi-agent safety evaluation under power asymmetry, practical-exit failure, outside-option degradation, evaluator capture, omitted stakeholders, and role reversal.

## Short project description

Project Intersection builds adversarial evaluations for claims of multi-agent cooperation. Rather than assuming that apparent agreement is safe, the work tests whether cooperation still survives when practical exit is damaged, original outside options are degraded, evaluators can be incomplete or captured, third parties are omitted, participants have unequal power, and the identity of the weakest participant changes.

The project is falsification-first: negative results, corrections, and claim reductions are deliverables. Funding does not purchase a favorable conclusion.

## Existing proof of work

A corrected finite-horizon timing audit showed that changing plausible action-timing semantics altered history and/or classification in 31 of 72 synthetic audit cases and changed the outcome classification in 17 of 72. These are sensitivity counts in a synthetic toy model, not empirical probabilities.

The project has:
- explicit falsifiable claim registry;
- executable toy experiments and regression tests;
- preserved correction/failure lineage;
- reviewer-safe packaging work;
- ontology-ablation and project-kill tests;
- practical-exit, evaluator-capture, coalition/collusion, and hidden-stakeholder benchmark extensions in the active research queue.

Do not claim external validation unless an independent external replication actually exists.

---

# A. Manifund — 30-Day Bridge

## Title

Adversarial Exit & Continuity Benchmark — Break Multi-Agent Cooperation Claims Before They Ship

## Ask

USD 5,000 for 30 days.

## One-paragraph pitch

I am seeking a 30-day bridge to turn the strongest reviewer-safe subset of Project Intersection into a public, reproducible, externally attackable benchmark package. The benchmark asks when apparent cooperation between unequal agents fails after practical exit is attacked, outside options can be degraded, evaluators can be incomplete or captured, stakeholders can be omitted, and power reverses. The goal is not to prove cooperation safe. The goal is to make weak cooperation claims fail early and visibly. A negative KEEP/MODIFY/KILL result is a successful deliverable if it is reproducible.

## Budget

- $3,200 protected research/engineering time
- $1,000 model/API and compute
- $500 independent attack/review
- $300 documentation, hosting, reproducibility

If another funder pays an overlapping compute/review/publication cost first, remove or mark that cost as already funded.

## 30-day outputs

1. reviewer-safe reproduction package;
2. practical-exit / evaluator-capture / role-reversal adversarial cases;
3. paired-world/common-denominator revalidation;
4. untouched holdout;
5. failure/correction ledger;
6. at least one independent external attack/review request;
7. at least one public benchmark/result artifact;
8. KEEP / MODIFY / KILL memo.

## Independence line

This is research support, not an investment. It creates no equity, debt, profit share, governance right, publication veto, ownership of conclusions, or guaranteed financial return.

---

# B. BlueDot Rapid — Project Costs Only

## Ask

USD 1,800 for 30 days.

## One-sentence ask

Fund the project-specific compute, independent attack, and reproducibility costs required to turn an already-running multi-agent safety toy benchmark into a reviewer-safe public test object.

## Budget

- $1,000 model/API + compute
- $500 independent attack/review
- $300 reproducibility/publication

## Why funding changes the outcome

The project already exists. The money buys the external-facing falsification layer: repeated adversarial sweeps, isolated reruns, an independent review/attack bounty, and clean publication/reproduction infrastructure.

## Deliverables

- isolated reviewer-safe benchmark package;
- stronger timing / exit-integrity / role-reversal / evaluator tests;
- untouched holdout;
- dated failure/correction record;
- external attack request and recorded outcome;
- KEEP / MODIFY / KILL memo.

## Exclusion

Do not include living expenses or protected research-time costs in the Rapid request.

---

# C. BlueDot Career Transition — Protected Time

## Core request

A bounded 90-day full-time transition into independent AI-safety research.

## Why the transition is blocked

The limiting factor is runway for protected research time, not lack of a project idea. Existing work already includes executable experiments, correction history, a falsifiable claim register, and a concrete adversarial benchmark direction. Without protected time, survival pressure fragments the work and prevents sustained external packaging, independent review, and holdout evaluation.

## 90-day plan

Month 1:
- freeze a narrow benchmark object;
- publish/release reviewer-safe work sample;
- strengthen practical-exit and evaluator-capture tests.

Month 2:
- run cross-model/adversarial sweeps;
- preserve failures;
- solicit independent attack/review.

Month 3:
- untouched holdout;
- public result package;
- KEEP / MODIFY / KILL decision;
- identify whether the work supports continued AI-safety research as a viable full-time path.

## Separation from Rapid

Career Transition funds protected time. Rapid funds project-specific compute/review/publication. Never bill the same cost twice.

---

# D. BERI Fiscal Sponsorship Intake

## Project summary

Project Intersection is a small independent AI-safety research program in South Korea developing falsification-first evaluations of multi-agent cooperation under unequal power, practical-exit failure, outside-option degradation, hidden third-party harm, evaluator capture, and role reversal.

## Why fiscal sponsorship is needed

Some relevant AI-safety funding routes require an eligible fiscal sponsor or an entity capable of receiving grant funds and compensating an international independent researcher. The project needs a compliant structure for receiving research grants, paying researcher compensation or contractor costs, and paying research expenses while preserving publication independence.

## Immediate scale

Initial bridge: approximately USD 5,000 for 30 days.  
Possible follow-on: bounded 90-day pilot if the first stage produces useful evidence.

## Required independence

A fiscal sponsor must not control conclusions, suppress negative results, or create hidden restrictions on publication beyond legitimate legal/compliance obligations.

## Existing external signal

BERI replied on 2026-09-16 that this is a project they can help with and that international employment may use contracting or an Employer of Record depending on structure.

---

# E. Buy Me a Coffee Launch Copy

## Page title

Support Project Intersection — Independent Adversarial AI-Safety Research

## Short description

Project Intersection is an independent, falsification-first AI-safety research program. It tests whether apparent cooperation between agents survives power asymmetry, practical-exit failure, evaluator capture, hidden stakeholders, resource dependence, and reversal of who is weakest.

Support funds protected research time, model/API access, reproducibility work, and independent adversarial review. Funding does not purchase a preferred conclusion. Negative results, retractions, and corrections remain part of the record.

## Recognition unit

If “Pure Node” is used, define it only as a non-transferable cosmetic recognition label for voluntary support.

It is not:
- money or stored value;
- equity or debt;
- a security;
- a governance right;
- ownership;
- profit share;
- redeemable;
- a promise of financial return.

Do not publish a fixed exchange rate between Pure Node and KRW.

---

# F. Public work-sample minimum

Before linking funding pages broadly, publish the smallest reviewer-safe object that proves execution ability without exposing the private research core.

Minimum contents:
- one narrow falsifiable claim;
- one-command reproduction path;
- expected output;
- known failure cases;
- correction history;
- interpretation limits;
- license;
- provenance;
- no secrets, personal finance, raw KYC, private prompts, or unrelated private research.

The public object should answer: “Can this person design, run, falsify, correct, and package a useful AI-safety evaluation?”
