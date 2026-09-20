# Real-World Research Impact Tracking Protocol

Date: 2026-09-18
Status: active measurement protocol

## Purpose

Track whether Project Intersection has beneficial or harmful effects outside its own repository without confusing visibility with impact.

## Causal ladder

Record impact in stages:

1. Exposure — someone or some system encountered the work.
2. Engagement — they read, discussed, reviewed, or tested it.
3. Adoption — they reused a claim, method, benchmark, code path, or governance rule.
4. Behavioral change — reasoning, evaluation, system design, or decision process changed.
5. Outcome change — measurable error, harm, recovery, autonomy, performance, or coordination outcome changed.
6. Propagation — the changed behavior produced downstream effects on additional agents.

Never promote a lower stage into a higher one without evidence.

## Reach is not benefit

Views, stars, forks, downloads, mentions, emails, and citations are reach/engagement signals only.
They are not evidence that the research helped anyone.

## Event record

For every material external event record:

- date;
- source/reference;
- stage on the causal ladder;
- affected agent/group;
- positive / negative / mixed direction;
- claimed mechanism;
- measured outcome if any;
- direct vs downstream effect;
- attribution confidence;
- counterfactual/baseline if available;
- independent verification status.

## Attribution confidence

Use:

- low: temporal/contact association only;
- medium: explicit external attribution or before/after evidence with plausible alternatives;
- high: controlled comparison, independent replication, or strong causal identification.

Do not infer causal influence merely because an external event occurred after publication/contact.

## Benefit/harm channels

Track separately:

- error detection/correction;
- irreversible-action avoidance;
- recovery and optionality;
- autonomy/practical exit;
- cross-agent cooperation;
- capability/learning improvement;
- coordination cost;
- delay/paralysis;
- attack-surface or misuse;
- concentrated harm to weak/minority nodes;
- power concentration/capture.

## Distribution requirement

An external success is not broadly beneficial merely because one organization or dominant actor benefits.
When evidence permits, identify who gained, who paid, who was exposed to risk, and whether weakest/minority agents were affected differently.

## Negative evidence

Preserve:

- failed replications;
- criticism;
- non-adoption after testing;
- harmful side effects;
- cases where centralized/simple baselines outperform;
- cases where Project Intersection adds cost without measurable benefit.

## Current baseline

As of 2026-09-18, Project Intersection has no verified external outcome-level benefit or harm event recorded in this ledger.
Private repository work, internal CI success, and outreach do not count as external beneficial impact.

## Update rule

Update the ledger only when a verifiable event changes the causal stage, direction, affected population, or attribution strength.

Scientific claim status must remain separate from impact status.
