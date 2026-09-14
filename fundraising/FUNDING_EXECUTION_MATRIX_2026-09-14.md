# Funding Execution Matrix — 2026-09-14

## Objective

Secure a 30-day independent-research bridge without overstating evidence, duplicating outreach, or activating legally ambiguous public-payment collection.

## Verified project evidence now available

- E007 executable exit/consent finite-horizon baseline is merged to `main` via PR #15.
- The baseline has explicit outside-option and exit-destination state, separate A/B utilities, attack/sabotage/protection, refusal/re-consent, monitoring/enforcement/capture, role reversal, lethal-attack coverage, and 14 regression tests.
- The first KF-002 timing package is also merged to `main` via PR #27 after full `research-ci` success:
  - execute-before-response attack semantics;
  - exogenous pre-response surprise-attack state;
  - seven timing-specific regression tests;
  - a small observed-vs-execute-first parameter probe.
- Correction history is preserved rather than hidden:
  - KF-001 horizon-denominator mismatch — fixed.
  - KF-007 inert `REFUSE` semantics — fixed.
  - KF-008 survivor-horizon truncation — fixed.
  - KF-002 remains open pending quantified timing sensitivity and stronger no-observation modeling.
  - KF-003–KF-006 remain explicit promotion gates.
- This is still a toy-game research program, not evidence about frontier models or humans.

## Funding state machine

`Idea -> Candidate -> Draft -> Ready -> Formal Submitted -> Response -> Accepted / Rejected / Withdrawn`

A sent inquiry is not counted as funding. A recommendation to apply is not counted as acceptance. A platform-country listing is not counted as payout eligibility for the actual applicant.

## Channel status

| Priority | Channel | Current state | Evidence / next irreversible action |
|---|---|---|---|
| P0 | Manifund | **Formal email submitted; public proposal not yet published** | Matt Brooks / grantmaking.ai recommended posting the funding ask on Manifund. A 30-day bridge follow-up was sent to Manifund asking for the correct intake route. The public copy is now updated with the merged timing work. Next: publish the public proposal; only then send Matt the public URL. |
| P1 | BlueDot Rapid / Career Transition | **Formal application + fit check sent; awaiting response** | Do not duplicate-send while the current application is fresh. If a reply requests a form or different route, convert immediately. |
| P2 | Buy Me a Coffee / Pure Node | **Eligibility inquiry sent; payment activation OFF** | South-Korea applicant onboarding, Korean donation-law classification, tax/business-registration treatment, account/recordkeeping/privacy/refund rules remain gates. Do not broadly solicit public money before these are documented. |
| P3 | Additional aligned funders / paid evaluation work | **Candidate discovery** | Prefer one tailored application at a time, using the merged E007 artifact as evidence. Avoid mass generic outreach. |

## 30-day funding ask

- **Minimum:** USD 3,000 equivalent.
- **Goal:** USD 4,500 equivalent.
- Purpose: purchase focused researcher time and the compute/review capacity needed to turn E007 from a small executable baseline into an adversarially tested benchmark package.
- Funding does **not** purchase a positive conclusion.

## 30-day deliverables

1. **KF-002 timing sensitivity** — quantify how classifications and policy histories change between exit-priority and execute-first timing; extend surprise/no-observation modeling beyond the current stress-state constructor.
2. **KF-003 stochastic enforcement** — model missed detection, delayed enforcement, irreversible harm, and high-penalty/low-probability regimes.
3. **KF-004 tie-set sensitivity** — enumerate tied or near-tied best responses instead of hiding equilibrium-selection dependence behind deterministic action order.
4. **KF-005 dynamic participation** — check state-conditional continuation value against protected withdrawal at every reachable state.
5. **KF-006 copy/substitution baseline** — test whether preservation incentives disappear when the other actor's useful capabilities/information can be cheaply substituted.
6. Run parameter sweeps and publish a **failure-region map**, not only successful cooperation cases.
7. Produce a reviewer/replication packet with exact commands, known limitations, correction history, and negative-result reporting rules.

## Budget envelope

### Minimum — USD 3,000

- USD 2,500 — independent researcher time / continuity.
- USD 400 — model/API/compute and reproducibility costs.
- USD 100 — hosting, data, documentation and operational contingency.

### Goal — USD 4,500

- USD 3,400 — independent researcher time / continuity.
- USD 600 — model/API/compute and reproducibility costs.
- USD 300 — independent replication/review honoraria where feasible.
- USD 200 — hosting, data, documentation and operational contingency.

Any platform fees, tax treatment, or legally required accounting reduce the net research runway and should be reported separately rather than hidden inside research-output claims.

## Falsification / downgrade rules

The project should report a negative or downgraded result if any of the following occurs:

- the apparent voluntary region exists only because exit resolves before attack;
- cooperation disappears across tied best-response sets;
- an actor rationally prefers protected withdrawal at an intermediate state even when the final aggregate value looks acceptable;
- cheap copying/substitution removes the instrumental value of preserving an independent partner;
- stochastic enforcement makes irreversible attack attractive before punishment can matter;
- results depend on undocumented parameter choices or hidden evaluator assumptions.

## Outreach rule

Every external pitch should contain three layers in this order:

1. **What already exists:** merged executable artifacts + tests + correction ledger.
2. **What is unknown:** named open kill tests and non-claims.
3. **What the bridge buys:** a fixed 30-day package that can fail cleanly and still produce useful evidence.

Do not lead with universal coexistence claims, AGI claims, personal destiny, or claims that the theory is already validated. Lead with the falsifiable benchmark problem and the evidence trail.

## Current funding truth

- **Confirmed cash secured for this bridge: KRW 0 / USD 0.**
- **Manifund public listing: not yet confirmed published.**
- **BlueDot acceptance: not confirmed.**
- **Pure Node public-payment activation: OFF.**

The next high-value external event is a real public Manifund proposal URL or a funder response that advances the state machine. The next high-value internal event is quantified KF-002 timing sensitivity.