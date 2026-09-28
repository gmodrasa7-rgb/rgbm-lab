# ZERO-INCREMENTAL-COST GATE v0.1 — English Original2
### 2026-09-28
Status: ACTIVE HARD GATE

Purpose: prevent any additional monetary cost to the user during Project Intersection / IVS-0R execution.

Hard deny:
- paid APIs;
- paid GPU/CPU cloud jobs;
- trials requiring a payment method;
- free credits that can roll into automatic billing;
- free tiers that may incur overage charges;
- CI or cloud execution that may consume billable account credits;
- paid hosting/model access;
- any plugin/service requiring new user payment.

Allow only if all are true:
1. zero additional user payment;
2. no payment method required;
3. no automatic overage billing;
4. clearly no incremental charge within already available connected tools;
5. no unresolved cost uncertainty.

Uncertainty rule:
UNKNOWN COST -> DO NOT EXECUTE.

For E044 IVS-0R external/cross-model runs, execute only on a path proven to be zero-cost with no automatic billing risk. Otherwise continue only with benchmark construction, blinding, scoring validation, provenance, and registry work.

Canonical rule:
> If zero cost is not certain, do not execute.
