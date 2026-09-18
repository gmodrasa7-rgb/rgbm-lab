# Repository Domain Boundary

Status: active invariant
Effective: 2026-09-18

`main` is the Project Intersection / RGBM **research repository**.

## Allowed on research main

- falsifiable claims and claim registry
- experiment code, fixtures, results, and known-failure logs
- theory and governance mechanisms that are themselves research objects
- edge-case corpus and recursive research engine
- reproducibility, provenance, CI, evaluation ledgers, reviewer-safe research artifacts
- public research documentation

Research may model resource dependence, institutional capture, incentives, markets, or outside options as experimental variables. That does not authorize storing live operational ledgers in the research tree.

## Excluded domains

### Funding / operations

Keep outside research main:
- live grant/application tracking
- sponsorship/fundraising campaigns
- payout, KYC, tax, bank, beneficiary, Stripe or payment-rail state
- personal runway or compensation operations
- live budget asks and donor/supporter ledgers
- commercial-business execution

Canonical location: private repository `gmodrasa7-rgb/funding`.

### Investment / market analysis

Keep outside research main:
- public-equity and Hyundai stock analysis
- investor-flow, short-selling, lending, price/forecast ledgers
- portfolio, deleveraging, trade timing, market-reward engines
- market-specific source adapters and scoring tests

Canonical location: private repository `gmodrasa7-rgb/Hyundai-`.

Legacy `funding`, `split/funding-ops`, and `split/hyundai-analysis` branches are retained only as migration provenance.

## Mixed-file rule

If one artifact contains both research and an excluded live domain:

1. preserve the original in the appropriate operational/archive branch;
2. extract only the research-relevant abstraction into `main`;
3. remove live account, payment, market-position, or operational state;
4. reference provenance by commit/branch rather than duplicating operational state.

## Issue-tracker rule

The research issue tracker contains only research questions, experiments, falsification work, reproducibility, and research governance. Funding/business/investment execution issues remain outside the research tracker.

## Enforcement

`tools/check_domain_boundary.py` is a CI gate. It rejects forbidden operational paths on `main`.

The boundary is about **domain separation**, not hiding history. The pre-split snapshot remains preserved in `archive/pre-domain-split-2026-09-18`.
