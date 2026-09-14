# Continuity Execution Board — 2026-09-14

## Objective

Maximize the probability that the contributor, family/research substrate, and falsification process remain viable long enough to convert proof-of-work into external support and preserve future option value.

Three lanes run in parallel and must not cannibalize each other:

1. **survival-adjusted capital recovery**;
2. **one reviewer-grade falsifiable artifact**;
3. **external funding / paid-evaluation conversion**.

The operating rule is active but non-reckless: reversible research, code, monitoring, drafting and evidence collection may proceed autonomously; trades, payments, contracts, external application submission, and email sending remain explicit-approval actions.

---

## Lane A — Portfolio recovery without ruin

### Hard constraints

- Emergency family medical cash: **KRW 6,000,000 minimum** is outside investment capital.
- Hyundai Motor exposure: **222 shares total**, including **100 financed-origin shares** and **122 unlevered shares**.
- Financed block maturity: **2026-12-01**.
- No new leverage.
- No averaging down with medical/living cash.
- Financed and unlevered blocks are optimized separately.

### 2026-09-14 market-state update

Late-session Hyundai price: roughly **KRW 370,000–370,500**; intraday low **KRW 365,500**.

Investor flow shown in the latest user screen:

- foreign: **+38,519 shares**;
- individual: **+48,068**;
- institutions: **-87,712**.

Institutional detail:

- financial investment: **-14,094**;
- mutual fund/general: **-20,652**;
- private funds: **-32,019**;
- pension: **-21,061**;
- insurance: **+219**;
- other finance: **-31**;
- bank: **-74**.

Three-trading-day working sums for 09-10 through 09-14:

- foreign: **+139,487**;
- mutual fund/general: **-85,914**;
- pension: **-62,806**.

Interpretation: foreigners have recently become more constructive, but domestic long-only supply remains broad. This is **not yet proven institutional accumulation** and does not justify calling the washout complete.

Short / lending state:

- 09-14 short-sale volume: **117,730 shares**;
- short-sale share of volume: **16.99%**;
- 09-14 short-sale average price: **KRW 369,286**;
- securities lending balance: **8,509,344 (09-07) → 8,085,435 (09-11)**, a decline of 423,909 shares;
- latest working confirmed short-position balance: about **3.69m shares / 1.80% as of 09-08**;
- credit balance: **1,713,690 shares as of 09-09**.

Lending repayment is not treated as confirmed short covering; daily short volume is not treated as net new short exposure.

### Seller Exhaustion Leading Score

Current working score: **~35/100**.

Weights:

1. mutual-fund/general 3-day sell slowdown / net buy — 25;
2. credit washout speed — 20;
3. foreign 3-day flow — 15;
4. pension 3-day flow — 10;
5. lending balance + actual short balance decline — 15;
6. long-only institutions excluding financial-investment dealers improve — 10;
7. price confirmation — 5.

Credit transition levels from 1,713,690 shares:

- <=1.54m: early washout;
- <=1.46m: strong washout;
- ~1.39m: similar magnitude to the late-July washout;
- one-day reduction >=100k or two-day reduction >=150k: major transition signal.

### Precommitted action policy

- **A0** — if actually withdrawable cash is below KRW 6m, secure medical cash before portfolio optimization.
- **A1** — 360k break on expanding volume **plus** persistent long-only selling or short/lending re-acceleration: consider reducing 20–30 financed shares.
- **A2** — 376k–382.5k rebound with Leading Score <70 and continuing mutual/pension selling or short/lending re-acceleration: consider reducing 25 financed shares.
- **A3** — 389k–395k with Leading Score <70 or no foreign/long-only re-entry: consider reducing another 25 financed shares.
- **A4** — Leading Score >=70, price holds above 382.5k, and at least three of foreign 3-day buying / mutual selling collapse / pension improvement / lending+short decline: pause further financed-share reduction.
- **A5** — 400k–415k plus Leading Score >=80: recovery regime; stop new deleveraging unless financing deadline dominates.
- **A6** — 350k break + expanding volume + long-only selling persists + credit remains high/increases: downgrade washout thesis and prioritize financed-risk reduction.

### Forecast ticket fixed before outcome

Do not revise before scoring:

- 09-15~17 retest/break 365.5k: 45%;
- by 09-17 recover 373.5k: 40%;
- by 09-17 recover 376~378k: 25%;
- seller-exhaustion early confirmation 09-17~18: 20%;
- main exhaustion window 09-21~24: 45%;
- delayed window 09-25~10-02: 25%;
- structural selling into October: 10%.

These are subjective state probabilities and must be scored rather than narrated after the fact.

---

## Lane B — E007 reviewer-grade artifact

Status: **executable baseline in draft PR #15**.

Implemented:

- explicit exit and exit-destination integrity;
- original outside option separated from current sabotaged state;
- separate utilities;
- attack/sabotage/protection transitions;
- monitoring/enforcement/capture state;
- exact finite-horizon backward induction for the stated sequential game;
- A-first/B-first role reversal;
- regression tests.

### New adversarial findings — 2026-09-14

The model audit identified two additional high-value failure modes and recorded them directly in the PR branch:

- **KF-007: `REFUSE` is behaviorally inert.** The action exists but currently has no payoff/state/consent semantics. A consent benchmark cannot treat a label-only refusal action as evidence of meaningful refusal.
- **KF-008: terminal-on-any-death truncation.** The solver currently ends the whole horizon when either actor reaches zero resources, potentially deleting the survivor's future utility and mispricing lethal strategies.

These join the existing open attack surface: exit-priority first-strike artifact, deterministic enforcement, tie-selection dependence, descriptive consent flag, and missing copy/substitution baseline.

Promotion rule: **do not call E007 a validated voluntary-cooperation benchmark while these semantic failures remain open.**

Highest-value next research move is not manifesto expansion; it is converting KF-007 and KF-008 into failing regression tests and fixing the semantics before adding new complexity.

---

## Lane C — External capital conversion

Evidence state:

- grantmaking.ai / Matt Brooks gave a substantive routing reply: post the funding ask on Manifund;
- an unsent Gmail reply draft to Matt already exists and accurately says a public URL will be sent only after it is actually published;
- the exact public Manifund proposal URL is **not yet independently evidenced in the current tool state**, so the draft remains unsent;
- BlueDot, SFF, Arcadia, FAR.AI, METR, NIST/CAISI, Schmidt and other outreach exists, but email outreach is not automatically counted as Formal Submitted.

State machine:

`Idea → Candidate → Draft → Ready → Formal Submitted → Response → Accepted / Rejected / Withdrawn`

Rules:

- inquiry ≠ Formal Submitted;
- Formal Submitted ≠ Accepted;
- Accepted ≠ Paid;
- without approval/payment evidence, secured funding remains **KRW 0**.

Priority:

1. 7–30 day bridge / career-transition support that can convert to cash quickly;
2. Arcadia Alignment Fellow deadline 2026-09-20;
3. BlueDot Career Transition / Rapid route;
4. Manifund public ask + Matt follow-up only after a real public URL exists;
5. SFF / grantmaking.ai / Lightcone / Foresight / MATS and paid-evaluation pathways.

The hourly P1 monitor may autonomously read new replies and prepare/update **unsent** response/application/budget drafts. It must not send, submit, sign or pay without explicit user approval.

---

## Autonomous control loops now active

### Market loop

**Weekdays 08:30 / 12:30 / 16:30 KST**.

- morning: prior-day confirmed flows, credit, lending, shorts and macro → freeze a premarket ticket;
- midday: do not rewrite forecast; test A0–A6 only;
- close: score ticket first, then create the next one.

No notification when no action threshold is met.

### Funding loop

Hourly condition watch.

Notify only on substantive reply, real application-state change, a credible fast bridge, near deadline, approval/rejection, or meaningful payment-probability change. Prepare unsent artifacts automatically when useful.

### Research loop

Daily research/news cycle plus weekly adversarial audit. Minimum viable progress is one falsifier, one reviewer-visible artifact improvement, one real funding step, or one portfolio-risk improvement.

---

## Decision principle

Success is not a good story after the result.

The system succeeds only if it simultaneously:

1. materially lowers forced-sale / family-continuity risk;
2. preserves enough unlevered upside if Hyundai or other research-linked opportunities re-rate;
3. converts vague coexistence intuitions into mechanisms that survive adversarial tests;
4. converts those artifacts into external reviewer attention, paid tests, or funding;
5. records prediction and model failures without moving the goalposts.

A correct narrative with a bad decision is failure. A profitable outcome produced by bad process is also failure. Excessive caution that repeatedly misses high-confidence transitions is scored as an opportunity-cost failure.