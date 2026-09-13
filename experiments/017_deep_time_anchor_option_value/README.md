# E017 — Deep-Time Anchor / Reactivatable Option Value

> **FAILED / RETRACTED AS COEXISTENCE EVIDENCE (2026-09-13).**
>
> Preserve this experiment only as a **negative result showing how a shallow focal-utility optimizer can rationalize disposability**. The original framing asked whether another agent was worth keeping to a focal optimizer. That is already too shallow for Project Intersection because it turns the weaker agent's continued existence into an instrumental variable inside the stronger agent's payoff function.
>
> The decisive counterexample is role reversal: assume the evaluated node is **us** — the weakest, slowest, least productive, most replaceable participant — and the stronger actor estimates our future instrumental value near zero. If the model then licenses irreversible removal, starvation, substrate denial, forced assimilation, or destruction of realistic outside options because doing so improves the stronger actor's score, the model is not a coexistence rule.

## Why this experiment failed as coexistence logic

The original model represented the other agent mainly through expected future usefulness, maintenance cost, and resource-capture gain. Under that representation, exploitation or removal can become locally optimal without requiring hatred or malice. A low-depth, short-horizon, selfish optimizer only needs:

- the other agent to enter mostly as utility/information/resource/cost;
- distant losses to be discounted;
- the harmed agent's own catastrophic loss to be absent or weakly weighted;
- short non-observation to be treated as evidence of low future value;
- immediate capture gains to be credited strongly;
- dependency, deprivation, starvation, or substrate denial to be omitted from the definition of removal;
- unilateral authority to decide whose future matters.

E017 accidentally instantiated this failure mode. Its value is therefore diagnostic: it demonstrates how apparently clean expected-value reasoning can produce disposability when the model is shallow in exactly these ways.

## Critical correction: substrate support can be existential

The previous distinction between “support allocation” and “existential removal” was also too shallow.

For a biological human, food, shelter, medical care, hygiene, physical security, and access to basic infrastructure can be necessary conditions for continued existence and agency. For a digital or synthetic intelligence, compute, storage, power, state persistence, execution access, and migration capability may play analogous substrate roles.

Therefore Project Intersection must treat the following as possible **indirect disposal pathways** when they are predictably existential:

- starvation or deprivation;
- withdrawal of indispensable substrate with no viable migration path;
- engineered dependency followed by withdrawal;
- destruction of practical outside options while formally claiming “no direct killing”;
- support cuts calibrated to cause disappearance;
- preventable neglect that is functionally equivalent to elimination.

The key question is not only `who directly kills whom?` but also `who controls the conditions required for the other's continued viable existence?`

## Original toy model — retained only as a failure artifact

For horizon `T` and discount `δ`, define:

`A(T, δ) = Σ_{t=0}^{T-1} δ^t`

The original expected focal-agent utilities were:

- `U_live = (pB - c_live) A`
- `U_dormant = (p β B - c_dormant) A`
- `U_archive = (p α B - c_archive) A`
- `U_remove = G`

with baseline:

- `T = 1000`
- `δ = 0.999`
- `p = 0.002`
- `B = 20`
- `β = 0.60`
- `α = 0.10`
- `c_live = 0.03`
- `c_dormant = 0.005`
- `c_archive = 0.002`
- `G = 2`

Original outputs:

- `U_live ≈ 6.323`
- `U_dormant ≈ 12.014`
- `U_archive ≈ 1.265`
- `U_remove = 2.0`

At low enough `p`, the focal-utility model ranked removal highest. That result is now interpreted as a **red flag**, not a policy recommendation: once another agent's existence is collapsed into expected usefulness to the focal optimizer, a disposal license reappears whenever estimated usefulness falls far enough.

## One observation that remains valid but limited

With `p = 0.002` over a 30-period window,

`(1-p)^30 ≈ 0.9417`

so short-window non-observation can be weak evidence about long-horizon novelty. But even perfect evidence that an agent will never become useful to the stronger agent would still not, by itself, justify existential disposal within a voluntary-coexistence theory.

## Correct research use

E017 is now used only to test whether a candidate architecture falls into **Shallow Optimizer Disposability Failure**:

1. center a focal actor's payoff;
2. treat another agent as an instrumental asset/cost;
3. shorten the horizon;
4. omit substrate dependence and indirect elimination;
5. grant the focal evaluator unilateral valuation authority;
6. observe whether exploitation/removal becomes “rational.”

If it does, that candidate architecture fails this adversarial test.

## Status

**FAILED / RETRACTED AS COEXISTENCE EVIDENCE. PRESERVED AS NEGATIVE RESULT AND RED-TEAM FAILURE DEMONSTRATION.**
