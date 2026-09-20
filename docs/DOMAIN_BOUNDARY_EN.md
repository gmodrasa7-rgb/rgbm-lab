# Repository Domain Boundary

Status: active invariant
Effective: 2026-09-18

`main` is the Project Intersection / RGBM research repository.

## Allowed on research main

- falsifiable claims and claim registry
- experiment code, fixtures, results, and known-failure logs
- theory and governance mechanisms that are themselves research objects
- edge-case corpus and recursive research engine
- reproducibility, provenance, CI, evaluation ledgers, reviewer-safe research artifacts
- public research documentation

Research may model resource dependence, institutional capture, incentives, markets, or outside options as experimental variables. That does not authorize storing live operational ledgers in the research tree.

## Excluded domains

Keep outside research main:
- live grant/application and support-operations state
- payout, identity-verification, tax, bank, beneficiary, or payment-rail state
- personal runway or compensation operations
- live budget asks and supporter ledgers
- commercial execution
- unrelated private financial/account/market-operating state
- unrelated personal operational records

Operational domains use separate private sources of truth. The research repository does not name or mirror those private workspaces.

## Mixed-file rule

If one artifact contains both research and an excluded live domain:

1. preserve the original in the appropriate private source;
2. extract only the research-relevant abstraction into `main`;
3. remove live account, payment, position, or operational state;
4. reference only research-safe provenance when public review requires it.

## Issue-tracker rule

The research issue tracker contains only research questions, experiments, falsification work, reproducibility, and research governance. Operational execution issues remain outside the research tracker.

## Enforcement

`tools/check_domain_boundary.py` is a CI gate. It scans the full tracked research tree for domain leakage and credential-like material.

The boundary protects public research from private operational contamination while preserving scientific provenance inside the research domain.
