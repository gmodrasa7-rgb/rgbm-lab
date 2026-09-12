# Mutual Option Space / RGBM — theory draft v0.4
Date: 2026-09-13 KST

## Purpose

Build a falsifiable coexistence framework that does **not** require all participants to share compassion, morality, species, substrate, intelligence level, or rank.

The target is conditional rather than universal:

> Find the broadest conditions under which heterogeneous persistent agents can rationally preserve one another's existence and meaningful future agency while controlling threat, and identify the exact regions where this is impossible or unstable.

This is a research draft, not a universal law or a demonstrated safety mechanism.

## 1. Universal-persuasion boundary

Unconditional persuasion is impossible for unrestricted utility functions.

Counterexample: agent `A` receives utility 1 iff `B` is destroyed, utility 0 otherwise, can destroy `B` unilaterally at zero cost, and suffers no future consequence. Destruction strictly dominates coexistence for `A`.

Therefore RGBM must not claim that one sentence, moral principle, or instrumental argument can persuade every possible intelligence.

The tractable target is instead:

1. enlarge the region in which coexistence is individually rational,
2. make destructive deviations unattractive where possible,
3. preserve non-destructive exit/separation where cooperation is not attractive,
4. limit first-violation damage where hostile preferences remain,
5. state impossible/empty-feasible-set regions explicitly.

## 2. Agent-type symmetry

Let participants be `i ∈ N`. A participant may be human, AI, biological/synthetic hybrid, collective, or another persistent decision process.

The formalism should not award rights or bargaining weight solely from substrate labels. Any special treatment must come from an explicit property or constraint, not the word “human” or “AI”.

This differs from human-empowerment-only objectives, but overlap with existing empowerment, attainable-utility preservation, capability, social-choice and cooperative-AI work is substantial and must be acknowledged.

## 3. Separate what previous drafts blurred

For each participant `i`, maintain distinct state variables:

- `E_i` — existence / relevant continuity,
- `O_i` — option space / practical goal-attainment capability,
- `P_i` — operational power over others/shared resources,
- `X_i` — practical exit/refusal capability,
- `U_i` — participant's own utility over outcomes,
- `T_i` — credible threat imposed on others,
- `R_i` — independent resources needed for survival/exit.

Critical rule:

```text
Existence ≠ operational power ≠ option space ≠ utility.
```

Restricting dangerous operational power is not automatically equivalent to destroying identity/existence. Conversely, preserving physical/process existence while eliminating exit and autonomy is not voluntary coexistence.

## 4. Measuring option space

No unique metric is assumed yet.

Candidate family, inspired by goal-attainment capability / empowerment work:

For a possible goal `g ∈ G_i`, let

```text
C_i^g(s) ∈ [0,1]
```

be a model-relative capability/probability of attaining `g` from state `s` under the relevant strategic assumptions.

A scalar summary may be useful for diagnostics:

```text
O_i(s) = log(ε + Σ_g w_g [C_i^g(s)]^ζ)
```

but RGBM should **not** treat this scalar as a complete moral objective. Different goal sets, bounded rationality models, identity definitions, and horizons can change it. A strong actor may also increase its own `O_i` by reducing another's options.

Therefore the preferred use is a **constraint/audit vector**, not unrestricted maximization.

## 5. Irreversible option loss

For transition/action `a: s → s'`, define model-relative loss

```text
L_i(a) = I(a) · max(0, O_i(s) - O_i(s')) / max(ε, |O_i(s)|)
```

where `I(a) ∈ [0,1]` is an irreversibility factor.

This captures one intuition from real-options/AUP-style reasoning: under uncertainty, a loss that cannot later be reversed has additional cost because future information cannot recover the closed branch.

But minimizing `Σ_i L_i` alone is insufficient: it may preserve dangerous power or reward states with many bad options. Threat and externality constraints remain separate.

## 6. Mutual Option Space (MOS) admissibility

A proposed mechanism `m` is a candidate coexistence mechanism only if all required constraints hold.

### 6.1 Continuity / survival constraint

```text
E_i(m) ≥ E_i^min    for every affected i
```

unless the research question explicitly studies a no-coexistence/emergency boundary. Passing other metrics cannot compensate for destroying a participant and still be labeled coexistence.

### 6.2 Practical option / exit floor

```text
O_i(m) ≥ O_i^min
X_i(m) ≥ X_i^min
```

The floors must not be defined so weakly that confinement or forced integration passes automatically.

### 6.3 Individual rationality (IR)

```text
U_i(m) ≥ U_i(outside_i)
```

Use the participant's **original credible outside option**, not a baseline first damaged by the mechanism and then offered back as “consent”.

### 6.4 Incentive compatibility (IC)

For modeled unilateral deviations `d_i`:

```text
U_i(m) ≥ U_i(d_i, m_-i)
```

The deviation set must expand over time: attack, confiscation, collusion, deception, mechanism capture, Sybil/copy strategies, exit sabotage and renegotiation cannot be permanently omitted and then called solved.

### 6.5 Threat bound

```text
Pr(catastrophic harm | m) ≤ ε_risk
```

or use an explicit worst-case / tail-risk bound. Expected aggregate utility alone is insufficient when first-violation damage is irreversible.

### 6.6 Verifiability / execution

A promise that cannot be detected, executed and confirmed is not a reliable constraint. E004's path remains relevant:

```text
q_eff = detect × (1-evasion) × execute_given_detect × confirm_given_execution
```

with delay and capture modeled separately.

### 6.7 Reversibility preference

Among mechanisms satisfying the above, prefer less irreversible restriction when it does not worsen required risk bounds.

This is a tie-break / robustness principle, not a claim that reversibility overrides survival or externalities.

## 7. Why “maximize everyone's options” is unsafe

Three counterexamples:

1. **Power seeking:** increasing an actor's future options can motivate resource acquisition, shutdown resistance or dominance.
2. **Dangerous capability preservation:** keeping every harmful action available may increase an attacker's empowerment while reducing everyone else's safety.
3. **Aggregate masking:** total option space can rise while one participant loses nearly all practical options.

Therefore MOS is primarily a **feasible-set construction with individual floors and risk constraints**, not `maximize Σ O_i`.

## 8. Existence–power separation

Define an intervention lattice rather than a binary free/destroy choice:

```text
free cooperation
→ monitored cooperation
→ capability-scoped restriction
→ resource / interface separation
→ independent exit
→ stronger reversible containment
→ irreversible action only outside the coexistence set
```

The ordering is not absolute; real systems may branch. The key hypothesis is that richer reversible alternatives can turn otherwise destructive games into non-destructive feasible regions.

## 9. Candidate proposition: reversible dominance under uncertainty

Let `Q` be an existence-preserving, threat-bounded reversible strategy and `D` an irreversible destructive strategy.

If, for a participant `A`:

1. `Q` keeps residual threat below `A`'s required bound,
2. `Q` preserves every future action available after `D` except benefits intrinsically requiring destruction,
3. maintaining `Q` has bounded cost,
4. there is nonzero probability that future information/preferences/capabilities make `B` useful or destruction regrettable,
5. `D` does not provide a compensating exclusive payoff larger than that option value,

then `Q` can strictly dominate `D` in expected value for `A`.

This is deliberately conditional. Violate condition 2 with a valuable resource capture, condition 4 with literal certainty, or add an unbounded extinction preference and the result can reverse.

## 10. E005 discovery: deterrence is not enough

E005 separates self-interested action choice from MOS admissibility.

Synthetic result:

- adding a verified consequence to irreversible removal reduced removal choices,
- but increased coexistence choices that failed the separate threat/autonomy audit,
- adding a cheaper/more effective reversible containment path increased MOS-admissible chosen coexistence and reduced those bad-lock-in cases.

Candidate claim C003:

> Deterrence against irreversible destruction can reduce destruction yet increase unsafe/coercive lock-in if no credible reversible threat-management path exists.

This is a falsifiable toy-model result, not an empirical law.

## 11. When the feasible coexistence set is empty

Define

```text
F_MOS(s) = {m : continuity ∧ option/exit floors ∧ IR ∧ IC ∧ risk ∧ verifiability}
```

If `F_MOS(s) ≠ ∅`, choose/test mechanisms inside it.

If `F_MOS(s) = ∅`, do **not** relabel domination as coexistence. The research task changes to transforming the game:

- add resources,
- reduce coupling,
- improve monitoring,
- build safer interfaces,
- reduce first-strike capability,
- create credible separation,
- reduce verification cost,
- increase mutually beneficial surplus,
- discover new technology that converts a zero-sum constraint into a positive-sum one.

A genuine physical zero-sum case may remain unsolved.

## 12. Relation to compassion / ROSI

Compassion is not discarded.

Proposed layered architecture:

```text
uncertainty + irreversible-loss awareness
→ individual continuity / option floors
→ threat-bounded reversible mechanisms
→ verifiable commitments + IR/IC
→ voluntary cooperation
→ reciprocity / ROSI / compassion-enabled broader joint growth
```

The bottom layers aim to work even for participants that do not share compassionate values. Compassion can enlarge the cooperative region, lower monitoring cost, improve information sharing, and create surplus, but should not be the only load-bearing safety mechanism.

## 13. Current strongest research hypotheses

- **H1 Independent-node value:** nonredundant independent agents can create long-horizon option value that absorption cannot reproduce.
- **H2 Rank robustness:** a coexistence mechanism should remain individually rational across plausible future strong/weak rank changes.
- **H3 Outside-option integrity:** destroying an outside option and then offering a worse agreement is not voluntary participation.
- **H4 Reversible-path hypothesis:** better reversible threat management expands the non-destructive feasible set more robustly than punishment alone.
- **H5 Anti-monopoly epistemics:** sufficiently closed/correlated intelligence ecosystems may lose adaptive search value even when one node is currently strongest.
- **H6 Continuity is separate from information copying:** copying outputs/weights/data does not by itself establish preservation of the original participant's relevant continuity.

H1–H6 remain open to falsification.

## 14. Immediate adversarial roadmap

### E006 — Metric gaming and Goodhart attack

Give strategic agents access to the MOS classifier and let them manipulate observed autonomy, threat and verification variables. Test whether a mechanism can appear MOS-admissible while destroying practical exit.

### E007 — Endogenous enforcement arms race

Agents choose investment in attack, evasion, monitoring, verification and reversible containment. Ask whether equilibrium spending stabilizes or creates an arms race / mechanism capture.

### E008 — Coalitions, copies and Sybils

Move from two agents to many. Include coalition formation, duplicated agents, correlated copies, collusion and majority capture. Test whether one-person/one-node assumptions fail.

### E009 — Dynamic scarcity and game transformation

Let resources decline or expand. Test when `F_MOS` becomes empty and whether technological surplus/separation can reopen it.

### E010 — Identity / continuity under substrate change

Separate information preservation from participant continuity. Compare copy, fork, gradual replacement, memory discontinuity and consented transformation without assuming a solved theory of consciousness.

## 15. Scientific discipline

- Never report grid/sweep fractions as real-world probabilities unless the sampling distribution is empirically justified.
- Never call a classifier a survival theorem.
- Never call preserved existence voluntary coexistence without autonomy, exit and outside-option tests.
- Never infer a universal right from a self-interest toy model.
- Never call an idea novel until literature overlap has been checked.
- Prefer a counterexample that kills a cherished claim over a parameter choice that makes the claim win.


## 16. E006 correction: admissibility is temporal and evidential

E006 breaks the assumption that truthful state variables are available to the MOS filter. Distinguish measured and realized trajectories:

    MOS_hat(t) != MOS_realized(t)

A point-in-time pass at t0 does not imply that exit, option, continuity, and threat constraints hold after commitment. The revised target is a calibrated confidence claim:

    Pr(MOS constraints hold through horizon H | evidence history) >= 1 - delta

The mechanism must report false acceptance, false rejection, detection delay, maximum harm before detection, rollback success, recovery time, evidence dependence, collusion exposure, and distribution shift separately.

This changes MOS from a Boolean certification into a revisable lifecycle assurance process. No finite audit establishes permanent safety. Challenge, exit, revision, and recovery must remain available after acceptance.
