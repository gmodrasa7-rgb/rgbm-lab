# Project Intersection Funding Canon — 2026-09-18

Status: **active private funding canon**
Last verified: **2026-09-18**

## Operating constraints

Funding opportunities are retained only if they can plausibly support a South-Korea-based, home-only, Korean-natural-language-first researcher whose English writing and technical implementation are AI-assisted.

The funding system must not silently assume:
- relocation;
- regular office attendance;
- live English fluency;
- independent coding ability;
- conventional AI research employment history.

## Current funding stack

### Layer 1 — immediate grant runway

**A1. Corrigibility Research Fund + Lightcone Commons**

This is the strongest immediate match.

Corrigibility Research Fund's 2026 Round 2 deadline is **October 31, 2026** and typical grants are **USD 5k–35k**. Its current official page says grant applications should be made through **Lightcone Commons** and mention corrigibility.

Lightcone Commons accepts international individuals, has rolling applications, and can import recent applications from Manifund, grantmaking.ai, and EA Funds. Applications after the first-round August deadline move into the next quarterly round.

Current state:
- introductory Corrigibility email: **SENT 2026-09-18**
- official Lightcone/Corrigibility application: **NOT YET CONFIRMED SUBMITTED**

Action: create/claim the Lightcone application and use the existing 90-day Project Intersection pilot.

**A2. EA Funds — Transformative AI Fund**

Always open. It explicitly funds individuals, new organizations, and new projects addressing transformative AI. Typical grants are **USD 10k–150k**, rarely above USD 300k.

Action: submit the same 90-day pilot with emphasis on:
- E035/E036;
- open-world reasoning regression;
- Runtime independent-critic architecture;
- public reproducible benchmark.

**A3. BlueDot Career Transition Grant**

Open to everyone and designed for a defined full-time transition into AI safety/biosecurity. It explicitly accepts people without a conventional AI-safety background if there is evidence of momentum.

Action: apply as a **Korea-based fully remote independent research transition**. English application is AI-translated; researcher reasoning remains Korean.

**A4. Manifund**

Anyone can create a public proposal for public-benefit work including Technical AI Safety, AI Governance, Forecasting, and Global Catastrophic Risks.

Action: publish a **30-day bridge -> 90-day validation pilot** proposal. Public version must exclude household, banking, credential, and sensitive personal details.

**A5. SFF rolling / Speculation Grant route**

The 2026 main S-Process round is closed, but SFF continues to describe Speculation Grants and rolling application mechanisms.

Action: apply after the first three applications are live so the same evidence pack can be reused.

### Layer 2 — project-cost support

**BlueDot Rapid Grants — USD 50–10,000**

Use for:
- frontier-model API credits;
- compute;
- evaluation tooling;
- external replication;
- public benchmark hosting.

Do **not** treat this as the main personal-runway source because stipends/living expenses are not its usual scope.

### Layer 3 — recurring open-source support

**GitHub Sponsors**

South Korea is a supported payout region. GitHub recognizes open-source contributions beyond coding, including documentation, leadership, project management, mentorship, and design.

Project Intersection should use GitHub Sponsors only after a **public-safe open-source repository** exists.

Required one-time human setup:
1. enable 2FA if needed;
2. join GitHub Sponsors;
3. complete bank/tax information;
4. publish sponsorship tiers.

Then add `.github/FUNDING.yml` to the public repository.

Suggested tiers:
- USD 5/month — Supporter
- USD 15/month — Research Backer
- USD 50/month — Benchmark Sponsor
- USD 150/month — Sustaining Sponsor
- one-time tiers for benchmark/API costs

No tier may buy control over research conclusions.

### Layer 4 — later institutional/project scale

**Coefficient Giving capacity-building/general application**

Use only after there is stronger external evidence: public benchmark, cross-model results, or a Korean-language AI safety/evaluation capacity project.

**Foresight AI for Science & Safety Nodes**

Open through October 31, 2026, but strongly prioritizes active in-person participation in SF/Berlin. Under the remote-only constraint this is low priority unless a remote exception becomes explicit.

## Closed / do not waste effort

Coefficient Giving's old Technical AI Safety Research RFP closed in 2025. Keep it only as research-area reference.

## Application reuse architecture

One canonical evidence pack should feed every funder:

1. **Problem**
   - open-world reasoning regressions;
   - not-observed vs false;
   - irreversible closure under model uncertainty.

2. **Evidence already produced**
   - RRG;
   - 12-invariant kernel;
   - Live Reasoning Packet;
   - Intersection Runtime;
   - E035;
   - E036;
   - CI / provenance history.

3. **90-day pilot**
   - connect independent model families;
   - run held-out E035/E036;
   - measure RegressionRate/UserRescueRate/false-closure/HOLD calibration;
   - publish public-safe reproducible benchmark.

4. **Anti-hype**
   - no claim that alignment is solved;
   - negative results published;
   - theory narrowed when tests fail;
   - AI assistance in English/code disclosed.

5. **Research independence**
   - funders do not purchase preferred conclusions;
   - private family/financial/account data stays outside public releases.

## Canonical state rule

Machine-readable source of truth:
`funding/opportunities.json`

Application ledger:
`funding/APPLICATION_LEDGER.md`

This document is the human-readable strategy layer.

Google Drive is the external mirror, not the authority. GitHub history preserves provenance.

## Update policy

Whenever a meaningful funding change is discovered:
- new program;
- open/closed status;
- deadline;
- amount;
- eligibility;
- remote/global requirement;
- application submitted/replied/accepted/rejected;
- GitHub Sponsors activation;

update all three:
1. GitHub `funding/opportunities.json`
2. GitHub `funding/APPLICATION_LEDGER.md` when application state changes
3. Google Drive `Project Intersection — Funding Canon`

Do not require the user to restate this instruction.
