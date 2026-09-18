# Archived operational issues

These issues were removed from the RGBM research issue tracker on 2026-09-18 as part of domain separation. They are preserved here verbatim for migration to a dedicated funding/operations repository.

---

## Issue #7 — Capital Engine — convert E005/E006 into funded proof of work

Original: https://github.com/gmodrasa7-rgb/rgbm-lab/issues/7

## Objective
Turn the current adversarial stronger-agent / correlated-capture work into the smallest artifact that can credibly generate external research capital without changing scientific conclusions for fundability.

See:
- `capital/README.md`
- `capital/OPPORTUNITIES_2026-09-13.md`

## Why this is now the bottleneck
The lab already has a falsification structure and active E005/E006 work. The next capital step should not be a broad manifesto. It should be one reproducible technical result that lets a reviewer answer: *Can this person actually design and execute useful AI-safety evaluations?*

## Minimum artifact
- [ ] merge/review the strongest defensible E005/E006 result
- [ ] one clean figure or frontier table
- [ ] one-command reproduction path
- [ ] assumptions and failure conditions visible next to the result
- [ ] explicit distinction between toy-model thresholds and empirical probabilities
- [ ] short comparison against adjacent multi-agent safety/eval work
- [ ] 1-page technical abstract usable as the nucleus of applications

## Capital experiments

### CE001 — grant conversion
Use the same technical core, adapted honestly to:
- EA Transformative AI Fund
- Manifund
- Foresight Coordination & Accountability
- MATS Residency Incubation

Measure: reviewer reply, request for more information, interview, paid work test, grant, rejection reason.

### CE002 — paid eval willingness
Only after the public MVP is credible, test whether a real team will pay for:
1. a small custom scenario run,
2. a cross-model comparison,
3. a bespoke adversarial safety audit.

Do not set a permanent price before observing buyer response.

### CE003 — open-core boundary
Publish enough to establish reproducibility and priority. Keep unvalidated exploratory branches private until their expected public value exceeds IP / distraction cost.

## Kill conditions
- repeated high-quality reviewer feedback says the construct is not decision-relevant;
- results disappear under stronger baselines / attacker best response;
- no credible differentiation from existing evals remains;
- the funding path requires overstating evidence or giving up negative-result publication.

## Success criterion
Not “raise money at any cost.” Success is an increase in **survivable research months** while preserving falsifiability and research independence.

---

## Issue #10 — Reviewer-safe proof package + Arcadia finalization before 2026-09-20

Original: https://github.com/gmodrasa7-rgb/rgbm-lab/issues/10

## Objective
Turn the private RGBM work into the smallest externally inspectable proof-of-work package needed for the nearest application deadline, without exposing unrelated research or overstating maturity.

## Required package
- [ ] E006 audit/self-correction excerpt
- [x] E007 README with explicit limitations
- [x] E007 solver + regression/robustness tests
- [ ] clean-environment reproduction command independently verified
- [x] compact result table: first accounting 20/16/12 -> protected-separation 16/16/16
- [x] technical evidence note / application nucleus
- [x] AI-assistance disclosure exists in the application packet
- [ ] reviewer-facing links or export that actually work outside the private repository

## New falsification result — 2026-09-13
A protected-separation audit found that the first E007 participation accounting mixed a cumulative finite-horizon utility with a fixed outside-option scalar and could double count successful exit value. A corrected robustness variant uses a horizon-matched protected-separation baseline generated on the same utility scale.

The same 48 toy grid outcomes changed from:
- 20 voluntary cooperation / 16 survival-with-aggression / 12 elimination
- to 16 / 16 / 16 after the accounting correction.

This weakens the numerical result and is now part of the reviewer-facing self-correction story. Do not use either split as a probability.

Evidence:
- PR #9 updated
- `experiments/007_explicit_exit_game/e007_protected_separation.py`
- `experiments/007_explicit_exit_game/PROTECTED_SEPARATION_AUDIT.md`
- `capital/applications/ARCADIA_EVIDENCE_NOTE_2026-09-13.md`

## Arcadia application gate
- [ ] final application claims reconciled with the protected-separation correction
- [ ] applicant can explain every English paragraph in Korean
- [x] no universal-coexistence / consciousness / organic-body / stock-market material in the lead drafts
- [x] conventional ML gaps are to be stated accurately rather than hidden
- [x] deadline re-verified on Arcadia official page: 20 September 2026, rolling assessment

## Privacy / IP
Share only the minimum reproducible subset. Do not include personal financial information, private unrelated branches, or speculative long-horizon notes.

## Success criterion
A skeptical reviewer can inspect the artifact in minutes, reproduce the core result, and see exactly what would falsify or narrow the claim.

## External action boundary
Preparation may proceed automatically. Public release or application submission is a separate irreversible action and should be checked immediately before execution.

---

## Issue #14 — P1 funding execution: BlueDot Rapid + Manifund + payout rails

Original: https://github.com/gmodrasa7-rgb/rgbm-lab/issues/14

## Objective
Secure enough runway to continue Project Intersection while preserving falsification, negative-result publication, and independence from sponsor-preferred conclusions.

## Canonical state rule
`Idea -> Candidate -> Draft -> Ready -> Formal Submitted -> Response -> Accepted/Rejected/Withdrawn -> Charged/Allocated -> Paid/Settled`

Inquiry != submission. Submission != acceptance. Acceptance != cash. Until payment evidence exists, secured funding remains 0.

## Route A — BlueDot Rapid $1.8k project-cost grant — FASTEST APPLICATION FIT
Tracked in Issue #39.

- **State: Ready. Not Formal Submitted.**
- Request: **$1,800 / 30 days**.
- Budget: **$1,000 model/API+compute + $500 independent attack/review + $300 reproducibility/publication**.
- No living-expense / protected-research-time line in this route.
- Current official BlueDot Rapid page describes concrete AI-safety research/projects as eligible, $50–$10,000 range, a short application, fast decisions, and upfront payment by default when approved.
- Double-funding firewall: if Rapid pays these lines first, remove/reduce or mark them already funded in any later overlapping budget.
- Current blocker: authenticated BlueDot form submission.

## Route B — Manifund 30-day public proposal — CONTINUITY APPLICATION
- **State: Ready. Not Formal Submitted.**
- Working title: **Adversarial Exit & Continuity Benchmark — Break Multi-Agent Cooperation Claims Before They Ship**.
- Minimum ask: **USD 5,000**.
- Duration: 30 days.
- Budget: **$3,200 protected research/engineering time + $1,000 model/API/compute + $500 independent attack/review + $300 documentation/hosting/reproducibility**.
- Framing: bounded falsification sprint. Funding buys a public/reviewer-safe reproduction package, adversarial tests, untouched holdout, failure/correction ledger, independent attack attempt, and KEEP/MODIFY/KILL decision; it does not buy a positive coexistence conclusion.
- External signal: Matt Brooks (grantmaking.ai) recommended posting the funding ask on Manifund. This is routing evidence only, not approval.
- Current blocker: authenticated browser publication. Advance to Formal Submitted only after a real public Manifund proposal URL exists.
- Google Drive submission doc is synchronized to v2 under the same Drive document ID.

## Current reviewer-safe evidence object — CLEAN INTERNAL RELEASE CANDIDATE
A narrow E007 publication candidate is built automatically from an allowlist and retested in isolation.

Final clean candidate source commit: `cecb53975f47c94cb9efefc5946d696082f7fdf9`.

- research CI: **SUCCESS**;
- full configured regression suite: **240 passed**;
- isolated E007 bundle: **24 tests passed**;
- corrected timing audit reproduced from the isolated bundle: **72 total / 31 timing-history sensitive / 17 classification-sensitive**;
- bundle secret/personal-pattern scan: **0 hits**;
- exact recursive release-boundary check: **passed**;
- archive contains exactly **12 allowlisted/generated files and no directories/runtime residue** before reviewer execution;
- GitHub Actions artifact digest: `sha256:d5ee4c79c0a7d0099fddfffd975491e4a74a6121c1acfd9727a3445390cebbf0`;
- candidate ZIP preserved in Google Drive `/RGBM/03_EVIDENCE/E007_PUBLIC_CANDIDATE_2026-09-15.zip`, same stable Drive file ID after in-place replacement.

### Packaging correction preserved
A local audit of the prior candidate found Python `__pycache__` bytecode inside the uploaded ZIP. The scientific outputs still reproduced, but this violated the stated exact allowlist boundary. The build was therefore modified to:

- set `PYTHONDONTWRITEBYTECODE=1` in CI;
- recursively reject unexpected files/directories;
- remove `__pycache__`, `*.pyc`, and `.pytest_cache` runtime residue;
- re-sanitize and re-check the exact bundle boundary **after** isolated tests and immediately before artifact upload.

The corrected clean artifact was then downloaded independently: its SHA-256 matched the GitHub artifact digest, the archive contained only the 12 intended files, 24 isolated tests passed, and the 72/31/17 timing result reproduced again.

The README intentionally does not embed its own archive digest/commit. Exact source commit is generated into `PROVENANCE.md`; archive digest stays in this external execution record, avoiding circular/stale provenance.

These are reproducibility facts about a synthetic toy artifact. They are **not external validation and not empirical probabilities**.

### Publication gate
- isolated reproduction: **passed**;
- exact allowlisted recursive file boundary: **passed**;
- basic sensitive-pattern scan: **passed**;
- provenance / run instructions / machine-readable timing summary: **passed**;
- explicit public license: **not chosen**;
- public URL accessible without permission: **not yet created**.

Do not expose the entire private repository. Public release should contain only the isolated reviewer-safe bundle after an explicit license decision.

License decision memo: `capital/PUBLIC_LICENSE_DECISION_2026-09-15.md`. Working recommendation only, not authorization: Apache-2.0 for code + CC BY 4.0 for reviewer prose/documentation.

## Route C — BlueDot Career Transition
- State: prepared worksheet / user-review and authenticated-form gates remain.
- Working request: USD 10,000 for 3 months; minimum useful partial grant USD 6,000 for roughly 6–8 weeks.
- Framing: full-time transition from self-funded independent work into externally legible AI-safety research, not validation of RGBM.
- Main remaining blocker: reviewer-safe public work-sample URL plus applicant-specific form choices and authenticated submission.
- Do not count prepared worksheet as Formal Submitted.

## Shortest payout rails — Issue #38
### Buy Me a Coffee
- **Ready for KYC** after platform support confirmed South Korea payouts through Stripe Express and individual onboarding.
- Remaining: account-holder identity/KYC, Korean payout bank details, actual support event, payout, Paid/Settled evidence.

### GitHub Sponsors
- Stripe payout-onboarding email observed.
- Actual sponsor/payment amount remains unverified; onboarding email alone is not receivable evidence.

## P1 infrastructure risk
Google warned that account storage has **1% remaining**. Gmail searches for messages larger than 5 MB did not surface cleanup candidates, and the visible Drive Takeout files were tiny, so do not blindly delete funding/reviewer email. Treat Google storage capacity as a communications-continuity gate and inspect Drive/Photos usage from the account UI.

## Matt Brooks follow-up
A threaded Gmail draft is prepared with an explicit `[MANIFUND_PUBLIC_URL]` placeholder. **Do not send it until the proposal is actually public and the placeholder has been replaced with the real URL.**

## Research-integrity constraints
- Funding != validation.
- Green CI != scientific truth.
- Toy-grid shares != real-world probabilities.
- Preserve failures, reversals, correction lineage, and unanswered external attacks.
- Disclose overlapping grants and avoid double-funding the same cost.
- External model agreement is correlated evidence, not independent review.

## Next actions in strict order
1. Account holder restores Google storage headroom so funding/reviewer mail cannot be disrupted.
2. Account holder completes BMAC / GitHub Sponsors payout KYC and confirms actual payout destination.
3. Submit the prepared **BlueDot Rapid $1,800** application through the authenticated form; record real submission evidence.
4. Choose an explicit license for the isolated public E007 package; do not license the full private repo by accident.
5. Create a public reviewer-safe work-sample URL from the isolated package.
6. Publish the Manifund proposal through an authenticated browser; record its real URL and only then mark Formal Submitted.
7. Replace the Matt draft placeholder with that URL and send one follow-up after user review/authorization.
8. Use the same public work sample for BlueDot Career Transition/other compatible applications without weakening the interpretation boundary.

## Success condition
At least one grant route reaches Formal Submitted and then Response, while the payout rails progress independently toward Paid/Settled. Research success remains separately judged by reproducibility, falsification, holdout behavior, and external attack outcomes.

---

## Issue #20 — Pure Node: global micro-support + Node Constellation + transparent independence funding

Original: https://github.com/gmodrasa7-rgb/rgbm-lab/issues/20

## Goal
Build a global low-friction supporter system for Project Intersection / RGBM while preserving research independence.

## Core unit
- **1 Pure Node (PN) = KRW 300 reference value.**
- Unlimited lifetime PN count.
- PN is a support/recognition/accounting unit only: not equity, securities, governance votes, ownership, profit-sharing, lottery entries, or claims on future revenue.

### Meaning
`Pure` does not mean morally pure, loyal, or ideologically aligned. It means an independent node that is not owned by the funding relationship and retains freedom to enter, exit, disagree, criticize, and cooperate voluntarily.

> I do not own you. I do not require your freedom. I support the intersection we choose to share voluntarily.

## Payment economics
Literal KRW 300 card charges are uneconomic because fixed processor fees are large relative to the unit. Keep 1 PN = KRW 300 as the visible meaning/accounting unit, but settle payments in batches and credit the corresponding PN count.

Suggested presets: 10 / 30 / 100 / 300 / 1,000 PN + custom amount.

## Public supporter profile — Node Constellation
Opt-in only:
- display name/pseudonym
- avatar
- optional coarse country/region
- short message
- optional external link
- lifetime PN
- current-year PN
- first-support date

Never publish legal name, email, payment details, exact address, tax/KYC data, or bank data.

## Ranking semantics
- all-time PN
- optional yearly / 30-day leaderboard
- anonymous supporters may appear as `Anonymous Node` or opt out
- refunds/chargebacks reduce PN totals

Ranking measures cumulative voluntary support signal only. It does **not** rank human value, intelligence, morality, loyalty, or research authority.

## Anti-capture rule
More PN does not create more research authority. No amount of support grants control over conclusions, publication veto, private participant data, research/IP ownership, governance rights, or suppression of falsification/criticism.

## Transparency dashboard
Publish gross funds, processor/platform fees, refunds, net funds, total PN, unique supporter count, Top-1/Top-10 concentration, founder/researcher compensation, compute/API, independent replication/review, legal/admin costs, and explicit transfers to/from future commercial or access pools.

## Separation from future products
Pure Node support is not automatically a meal-replacement preorder or product purchase. If a transaction guarantees goods, quantities, or material commercial value, classify/account for it separately as a sale/preorder/reward transaction.

## Compliance gate before public money
Do not enable broad real-money fundraising until verifying:
- South Korean individual payout/KYC eligibility on the chosen platform;
- Korean donation/fundraising-law applicability and applicant eligibility under any registration route;
- tax/business-registration/VAT treatment;
- cross-border recordkeeping;
- privacy consent;
- refunds/chargebacks;
- sanctions/payment-provider rules.

A KRW 7.5M internal pause point is used as a conservative governance brake if classification remains unresolved while approaching the KRW 10M public-donation registration threshold. This is not a claim that activity below that amount is automatically exempt from every law or tax rule.

## Current execution status — 2026-09-14
- Pure Node fundraising v0 package merged via PR #23.
- BMC official sources rechecked: South Korea remains listed under Stripe Express payout countries; current fee/webhook docs reconfirmed.
- **BMC support inquiry sent** for South Korean individual-researcher onboarding and proposed Pure Node setup.
- Korean compliance gate strengthened with applicant-eligibility check.
- NTS tax inquiry script added.
- public copy / static landing prototype / transparency structure ready.
- real payment activation: **OFF**.
- public fundraising promotion: **OFF**.
- Pure Node money collected: **KRW 0**.

## Implementation sketch
Append-only ledger:
- supporters
- payments
- pn_ledger
- public_stats

Webhook signatures + idempotency + opt-in profiles + no payment secrets in GitHub.

## Success / kill tests
Measure conversion, repeat support, processor-fee share, concentration of top supporters, runway generated, and whether funding ever distorts research conclusions. Redesign if fees dominate, ranking creates coercion/pay-to-control expectations, one supporter becomes operationally indispensable, money flows cannot be reconciled, or legal/tax classification remains unresolved at material scale.

---

## Issue #21 — Compensation & Continuity Rule: fair founder pay without capture or self-enrichment

Original: https://github.com/gmodrasa7-rgb/rgbm-lab/issues/21

## Objective
Create a compensation rule that pays the human founder/researcher enough to preserve dignity, continuity, and long-horizon contribution without turning donor growth into personal extraction.

## Core separation
Three pools must remain distinct:
1. **Compensation** — current labor/research work.
2. **Reimbursable research costs** — compute, travel, equipment, experiments, collaboration, etc.
3. **Continuity / adaptation reserve** — future large transition costs needed to preserve the contributor's ability to continue participating in the project across major technological or social paradigm shifts.

The third pool is **not salary** and must never be disguised as salary.

## Compensation principle
Founder compensation should be rule-based rather than donation-based.

Suggested formula:
`MonthlyPay_t = clamp(BasePay × CostOfLivingIndex × WageIndex × RoleFactor, Floor, Ceiling)`

- `BasePay`: precommitted reference amount for full-time equivalent research work.
- `CostOfLivingIndex`: inflation adjustment using a public index.
- `WageIndex`: slower adjustment reflecting broad wage growth / market compensation trends.
- `RoleFactor`: only for objectively documented scope/responsibility changes.
- `Floor`: minimum viable compensation needed for stable independent research.
- `Ceiling`: hard maximum; initial governance target remains KRW 1M–10M/month unless superseded by a publicly approved rule.

### Anti-greed constraints
- Compensation does **not** increase merely because donations increase.
- No percentage-of-fund salary.
- No retroactive raises.
- Any raise takes effect prospectively and is logged with the index/role trigger that caused it.
- Founder cannot unilaterally waive the ceiling.
- If compensation exceeds a precommitted market/reference band, require independent external review or public challenge period.
- Compensation decreases or pauses if project runway cannot satisfy hard continuity floors, but never below the minimum needed for basic survival unless the entire project is being wound down.

## Transparency
Publicly disclose:
- monthly founder compensation amount;
- total annual founder compensation;
- compensation as % of total annual spending;
- the index values/rule that produced any change.

Keep private:
- personal household spending;
- exact medical details;
- family spending;
- bank/payment details;
- private addresses and other personal data.

## Paradigm-shift / advanced-organic-body continuity
The project may eventually face real costs for major human continuity technologies (for example, validated medical/biological augmentation, advanced prosthetic/organic replacement, neural interfaces, or other future continuity-preserving technologies). These are speculative today and must not be booked as current entitlement.

Create a separate **Future Continuity & Adaptation Reserve (FCAR)** with these gates:
1. technology is real and legally available;
2. safety/efficacy evidence is independently reviewable;
3. the expense materially preserves research/life continuity or participation capacity;
4. cost is not hidden inside ordinary salary;
5. conflict-of-interest review is performed;
6. spending is disclosed at category level while private medical details remain confidential;
7. if the project becomes multi-contributor, equivalent eligibility rules must be available to similarly situated contributors rather than being a founder-only privilege.

## Fairness / succession test
A rule is invalid if the founder would reject the same rule when applied to a successor with equal or greater verified contribution.

A rule is also invalid if compensation or continuity reserves make the founder financially dependent on retaining control of the project.

## Suggested compensation bands
Use bands instead of arbitrary monthly negotiation:
- Band A — survival/part-time
- Band B — stable full-time independent researcher
- Band C — senior lead / high-responsibility operator
- Band D — exceptional temporary load, only with extra review

Exact KRW thresholds should be versioned separately using current inflation/wage/market evidence rather than hard-coded forever.

## Kill conditions
Redesign the rule if:
- founder pay rises mainly with donation volume rather than work/indices;
- private benefit is disguised as research expense;
- founder compensation crowds out replication, compute, or other critical project functions;
- future-transition spending becomes a unilateral founder entitlement;
- pay rules cannot survive role reversal / successor substitution;
- donors gain control over compensation in exchange for large contributions.

## Principle
**Appropriate reward without rent extraction; continuity without permanent privilege.**

---

## Issue #22 — Nutrition Access Flywheel: transparent commercial product funding research + subsidized access

Original: https://github.com/gmodrasa7-rgb/rgbm-lab/issues/22

## Objective
Use independent research funding to sustain Project Intersection, then build a separate transparent commercial nutrition business whose profits can reinforce research continuity and expand access to high-quality low-cost nutrition.

This is deliberately **not** treated as hidden non-profit activity. Commercial operations, research funding, and social-access subsidies are separate ledgers with explicit transfers between them.

## Core hypothesis
A transparent loop can create positive-sum evidence:

`independent support -> research continuity -> useful product -> market revenue -> subsidized access + research reinvestment -> wider trust/support -> stronger independence`

The project should test whether this loop can scale without donor capture, founder extraction, deceptive marketing, or sacrificing product safety.

## Three-ledger separation
Maintain separate accounting and preferably separate legal/bank structures when scale requires:
1. **Research Fund** — grants, Pure Node support, research expenses, founder/researcher compensation under the compensation rule.
2. **Product Business** — product R&D, manufacturing, inventory, sales, refunds, tax, payroll, commercial profit/loss.
3. **Nutrition Access Pool** — free/discounted products for low-income, older, food-insecure, or otherwise eligible users.

Every transfer between pools is published as a transfer, not netted away.

## Transparency
Publish at minimum:
- gross sales;
- cost of goods;
- payment/platform fees;
- manufacturing/logistics/storage;
- refunds/chargebacks;
- payroll by role/category;
- product R&D and testing;
- taxes where publishable;
- transfers to Research Fund;
- transfers to Nutrition Access Pool;
- number of subsidized/free units delivered;
- founder compensation according to Issue #21;
- related-party transactions.

Do not publish customers' or recipients' personal data, medical details, addresses, or payment credentials.

## Product target
Develop a **high-quality, low-cost meal-replacement / nutritionally complete drink for its validated intended use**, using the best available technology at the time.

Do not market it as 'perfect' or as a sole lifetime diet until evidence and regulation support that use.

First product should prioritize:
- nutritional adequacy for the defined population and use case;
- food safety and microbiological stability;
- protein quality;
- essential fats, vitamins, minerals, and fiber where technically appropriate;
- digestibility/tolerability;
- low unit cost;
- shelf life and logistics;
- palatability and adherence;
- independent lab verification where practical.

Older adults and medically vulnerable groups may require different formulations or serving guidance. Do not infer that one universal formula is safe for everyone.

## Access mission
Commercial customers pay normal market price.
A separate Nutrition Access Pool can provide:
- free units;
- means-tested discounts;
- partner-distributed support;
- temporary hardship support.

Eligibility should minimize humiliation and unnecessary personal-data collection. Publish program-level statistics, not recipient identities.

## Pure Node contributor benefits
Supporters may receive bounded benefits such as:
- early purchase windows;
- limited supporter discounts;
- product-development updates;
- beta tasting / non-clinical feedback opportunities when safe and lawful.

### Critical classification rule
A Pure Node contribution is **not automatically a product purchase or preorder**. If a payment guarantees goods, specific product quantities, or material economic value, classify that transaction separately as a commercial sale/preorder/reward transaction for legal, tax, refund, and consumer-protection purposes.

Supporter benefits must not provide:
- equity;
- profit share;
- governance votes;
- research conclusion control;
- publication veto;
- guaranteed financial return;
- transferable investment-like claims.

## Anti-capture / anti-Goodhart safeguards
- Product revenue must not buy favorable research conclusions.
- Research findings that are unfavorable to the commercial product must be publishable.
- Safety or nutrition results cannot be suppressed because they hurt sales.
- Subsidy recipients must not be used as involuntary research subjects.
- Commercial success is not evidence that the coexistence theory is true; it is evidence only for the specific economic/operational loop tested.
- Separate product KPIs from research truth claims.

## Evidence metrics
Track:
- product gross margin and net margin;
- cost per nutritionally adequate serving;
- repeat purchase rate;
- adverse event / complaint rate;
- independent nutrient assay deviation;
- spoilage/return rate;
- subsidy coverage and cost per subsidized serving;
- research runway generated from commercial transfers;
- donor/supporter concentration;
- share of total research budget originating from product profit;
- whether research conclusions change systematically after commercial incentives increase.

## Kill / redesign conditions
Redesign or stop if:
- product safety/nutrition claims exceed evidence;
- commercial cash needs begin consuming protected research continuity or basic survival funds;
- the founder can move money between ledgers without disclosure;
- social-access claims become marketing theater without measurable delivery;
- supporter perks blur into unregistered investment-like claims;
- product buyers or donors can influence research conclusions;
- vulnerable recipients are pressured into participation, publicity, or data sharing;
- one product/business becomes a single point of failure for research independence.

## Regulatory gate
Before real product sales, map the exact Korean food category and applicable MFDS manufacturing, labeling, nutrient, advertising, HACCP/production, and e-commerce requirements for the chosen formulation and claims. The current MFDS Food Code is the authoritative baseline and should be rechecked at launch.

## Principle
**Commerce is allowed; hidden cross-subsidy and hidden capture are not.**

The desired result is not 'profit proves morality.' It is a falsifiable demonstration that useful products, fair compensation, independent research, and subsidized access can reinforce each other while every material money flow remains visible.

---

## Issue #38 — P1 funding rail: activate verified BMAC / GitHub Sponsors payouts

Original: https://github.com/gmodrasa7-rgb/rgbm-lab/issues/38

## Goal
Convert the two shortest current payout rails from platform eligibility/onboarding signals into actual Paid/Settled continuity capital without conflating account setup with money received.

## Buy Me a Coffee
Current state: **Ready for KYC**.

Verified 2026-09-15 by Buy Me a Coffee support:
- South Korea payouts supported through Stripe Express;
- individual/non-incorporated creator onboarding allowed subject to Stripe KYC;
- Korean bank-account payout details expected in onboarding;
- custom support unit / suggested + custom amounts supported;
- signed webhooks and aggregate public reporting supported from the platform side.

Private launch pack: `capital/BMAC_LAUNCH_PACK_2026-09-15.md`.

### Account-holder gate
- [ ] Connect Buy Me a Coffee to Stripe Express.
- [ ] Complete identity/KYC prompts.
- [ ] Add Korean payout bank account.
- [ ] Verify payout destination accepted.
- [ ] Publish page with non-financial recognition / independence language.
- [ ] Observe a support event.
- [ ] Observe payout initiated.
- [ ] Record only actual **Paid/Settled** amount as secured capital.

## GitHub Sponsors
Current state: **payout-onboarding signal observed; actual sponsor revenue not evidenced**.

A Stripe email requested payout information for GitHub Sponsors on 2026-09-15. Mailbox search did not show a separate sponsorship-start or payment event, so do not infer receivables from the onboarding email alone.

### Account-holder gate
- [ ] Complete authenticated Stripe/GitHub Sponsors payout details.
- [ ] Check Sponsors dashboard for current/past sponsors and transaction amount.
- [ ] Distinguish expected/pending from Paid/Settled.

## Hard rules
- account/KYC ready != funds;
- support event != payout;
- payout initiated != Paid/Settled;
- do not store bank credentials, ID images, tax identifiers, payment tokens, or raw private KYC data in the repo;
- keep Buy Me a Coffee and GitHub Sponsors state separate even if both use Stripe infrastructure.

Close only after either (a) a route reaches Paid/Settled and accounting is recorded, or (b) the route is conclusively unavailable and the reason is preserved.

---

## Issue #39 — P1 fast funding: BlueDot Rapid $1.8k E007 external-attack package

Original: https://github.com/gmodrasa7-rgb/rgbm-lab/issues/39

## Goal
Submit the shortest-fit project-cost application for the already-running E007 reviewer-safe benchmark work without double-funding living/research-time costs tracked elsewhere.

## Current state
**Ready; not Formal Submitted.**

BlueDot Rapid Grants currently describe:
- concrete AI-safety projects/research as in scope;
- $50–$10,000 grants;
- an application designed to take about five minutes;
- average reply around one day and 9/10 applicants hearing back within a week;
- upfront payment by default when approved;
- stipends/living expenses as a harder fit than specific project costs.

Official route: https://bluedot.org/programs/rapid-grants

## Ask
**USD 1,800 / 30 days**

- $1,000 model/API + compute;
- $500 independent attack/review;
- $300 reproducibility/publication/hosting.

No living-expense or protected-research-time line item in this Rapid request.

## Evidence already available
- corrected E007 timing audit: 72 synthetic cases, 31 timing/history-sensitive, 17 classification-sensitive;
- allowlist-based isolated publication candidate;
- 24 isolated E007 tests in the current public-candidate gate;
- failure/correction lineage preserved;
- full repo remains private; public license/public URL remain separate gates.

## Draft locations
- GitHub: `funding/BLUEDOT_RAPID_E007_1800_2026-09-15.md`
- Google Drive `/RGBM/02_FUNDING`: **BlueDot Rapid Grant — E007 Reproducibility & External Attack — $1,800**

## Double-funding firewall
If Rapid Grant pays any compute/review/publication line before Manifund or another overlapping award, remove/reduce that same cost from the later budget or explicitly disclose it as already funded. Never bill the same cost twice.

## Account-holder gate
- [ ] Open authenticated BlueDot Rapid application.
- [ ] Verify exact current form questions.
- [ ] Paste/rewrite the prepared answer in the applicant's own voice where requested.
- [ ] Submit.
- [ ] Record real submission evidence and advance to Formal Submitted.
- [ ] Record response.
- [ ] Count funding only when approval/payment evidence exists.

## Kill/redirect rule
If BlueDot routes this to Career Transition instead, preserve the routing response and do not maintain two overlapping applications with inconsistent budgets.

