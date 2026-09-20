# E002 audit and correction
Date: 2026-09-12 UTC
Audited code blob: 0f836877d44426fc4b2f0802a54212135ef08874

## Retractions of interpretation, not deletion of history

The earlier phrase "voluntary coexistence success probability" is unsupported.
The measured quantities are frequencies at which fixed-policy trajectories pass
a hand-coded, ex-post welfare/rights classifier. No agent chose a policy, negotiated,
refused, exited, or optimized an objective.

Specific issues visible in simulate.py:

- The coexist branch never changes survival, autonomy or exit from their initial
  values. Those protections are assumed, not an emergent success.
- The dominate branch decreases rights by construction and eliminate removes an
  agent. Rejection by the classifier checks a chosen definition; it does not
  independently establish that self-interested actors prefer freedom.
- Cooperative B is hard-coded to share even when its sampled help/deception says
  otherwise: shared = (...) or kind_b == "cooperative".
- "Trust" adjusts a payoff penalty but does not actually gate exchange or create
  an exit action. A charge for safeguards is not a implemented safeguard.
- Type is fixed and used directly by the policy, including hostility deductions.
  It is not inferred from noisy evidence.
- Only B's disposition varies. "Selfish", "hostile", etc. are labels for hand-set
  action frequencies, not distinct optimized utility functions.
- Outside value is a scalar threshold, not an independently available simulated
  alternative. classify hard-codes 240 even though run accepts other round counts.
- Power affects bonuses and attack damage; it does not determine endogenous
  agreement formation or strategic choice.
- No learned agents, functional identity continuity, explicit extinction hazard,
  resource scarcity or unmodeled-player effects were implemented.

Thus the reported 0% for hostile/deceptive types is NOT proof of impossibility;
100% for cooperative types is NOT evidence of guaranteed survival or voluntary
agreement. C002's classification is an operational/normative definition, not a
discovered universal law. Its empirical status remains unestablished.

E003 tests a narrower missing ingredient: conditional individual participation and
deviation incentives in both ranks. It still assumes safe separation and cannot
certify physical safety or freedom against an unconstrained attacker.
