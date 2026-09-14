# Three-Month Continuity Firewall — 2026-09-14

Status: ACTIVE / survival-first decision layer

## Diagnosis
The immediate risk is not simply low net worth. It is a **liquidity + cash-flow + caregiving + leverage/concentration** problem occurring while a large share of total assets may be illiquid or market-sensitive.

A household can own substantial total assets and still enter a near-term crisis if spendable cash, debt service, medical/care obligations, and volatile collateral move against it at the same time.

## Working 90-day objective
Preserve food, housing, essential utilities, medical/care obligations, and enough cognitive/research bandwidth to keep external funding and research options alive.

Do not optimize net worth over 90 days. Optimize **survival runway + option value + reversibility**.

## Hard buckets
1. **Essential household reserve** — food, housing, utilities, mandatory debt service, transport required for care/work.
2. **Medical/care reserve** — father's treatment/surgery/care needs. Never treat this as trading capital.
3. **Collateral / settlement buffer** — only the amount that is genuinely required to avoid forced liquidation or settlement failure; verify actual loan balance, withdrawable cash, and collateral ratio rather than inferring from screenshots.
4. **Research continuity minimum** — only costs that directly preserve active funding applications, repository operation, essential model/API access, and communications.
5. **Risk capital** — everything else. This is the first bucket to shrink when runway is threatened.

## 90-day crisis metric
Track daily/weekly:

`RunwayDays = verified_liquid_and_withdrawable_cash / unavoidable_daily_net_burn`

where `unavoidable_daily_net_burn` includes household essentials, mandatory debt service, and known medical/care obligations, minus reliable income actually received.

Also track:
- `MedicalReserveCoverage`
- `CollateralHeadroom`
- `FundingPipelineFormalSubmitted`
- `ExpectedCashIn_30d` only when there is evidence, not hope
- `SingleAssetConcentration`
- `LeverageExposure`
- `CareHoursPerWeek`
- `ResearchHoursAvailable`

## Cognitive contamination rule
When `RunwayDays` falls, survival-related salience will rationally dominate attention. Do not interpret this as a research failure or personal weakness. Treat it as a state variable that changes decision quality.

Operational response:
- reduce the number of simultaneous decisions;
- precommit red lines before market/funding stress spikes;
- move reversible administrative work to the assistant/tools;
- reserve the user's attention for decisions that cannot be delegated;
- avoid making large irreversible financial decisions while acute stress is peaking unless a precommitted safety trigger has fired.

## 72-hour actions
1. Establish the exact number for **today's actually withdrawable cash**.
2. Establish exact outstanding credit/loan principal, interest, maturity, and current collateral ratio.
3. Ring-fence 90 days of household essentials plus the medical/care reserve before counting any money as risk capital.
4. Convert at least two ready funding drafts into true Formal Submitted applications.
5. Publish or prepare the Manifund bridge proposal to publication-ready state; once a real public URL exists, update the Matt Brooks reply.
6. Keep Pure Node payment activation OFF until onboarding/legal/tax gates are cleared, but finish every reversible launch component.
7. Ask the treating hospital/social-work channel and relevant public support channels for concrete medical-cost/care eligibility; record actual decisions, not assumptions.

## Decision rule for market exposure
No new leverage.

Do not sell or hold simply because of fear or hope. Any de-risking decision should be driven by one of three precommitted triggers:
- verified runway reserve is below the 90-day target;
- collateral/maturity risk becomes binding;
- a position's expected value no longer compensates for the option value lost by keeping essential liquidity trapped.

The medical/care reserve is outside this trade-off.

## Funding triage
Funding routes are ranked by time-to-cash and independence preservation, not prestige:
1. rapid/career-transition grants with live forms;
2. Manifund/public bridge support;
3. diversified Pure Node support once compliant;
4. paid evaluation/benchmark work and non-exclusive research contracts;
5. employment only when cash, autonomy, publication, IP/data portability, and exit terms dominate the independent path.

## 30-day success
- verified RunwayDays rises rather than falls;
- medical/care reserve remains intact;
- no new ruin-risk leverage;
- at least two Formal Submitted funding routes;
- at least one substantive external response or decision;
- research package remains externally reviewable;
- user attention is no longer continuously consumed by survival calculations.

## Failure condition
If the project continues producing artifacts while verified RunwayDays falls, medical/care reserve is consumed, or leverage risk rises, then the project is failing operationally even if research output looks strong.

Short form: **protect the substrate first; research quality depends on it.**