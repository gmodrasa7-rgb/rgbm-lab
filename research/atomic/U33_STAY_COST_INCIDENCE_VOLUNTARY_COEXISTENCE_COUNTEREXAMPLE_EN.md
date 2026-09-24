# U33 — Counterexample: a procedurally symmetric stay can collapse voluntary-coexistence incentives through asymmetric cost incidence alone

## Atomic unit
One counterexample. Claim type: logical/synthetic + mechanism candidate. Not empirical validation.

## Observation
U32 showed that a stay during appeal can preserve W's recovery path while removing a third party X's irreversible option. Even when deadlines, stay scope, and substitute paths are fixed, however, who bears the cost created by the stay can change incentives for voluntary participation in repeated interaction.

## Hypothesis
If every participant has the same appeal right and the same stay rule, procedural symmetry also symmetrically preserves incentives for voluntary coexistence and cooperation.

## Hidden assumption
Symmetry in the right to invoke a rule is assumed to imply symmetry in the incidence and transfer of costs caused by invoking that rule.

## Competing hypothesis
Even with identical rights and procedures, if the cost created by one actor's appeal can be concentrated on another actor, the cost bearer can rationally exit repeated cooperation or demand restriction of the appeal right. Nominal procedural symmetry therefore cannot guarantee voluntary-coexistence incentives.

## Strongest counterexample
A and B have identical W/X rights, W/X deadlines, stay scope, stay duration, substitute paths, appeal outcome, total stay cost C=4, and next-round cooperation benefit B=3 for each actor. Any actor appealing under the same conditions triggers the same automatic stay. Only cost incidence differs.

In A, the stay cost 4 is split 2/2 between W and X. If X remains in cooperation for the next round, X's net benefit is `3-2=+1`. With no other difference, voluntary participation is at least not a loss for X.

In B, the same stay cost 4 is charged entirely to non-appellant X while W pays 0. If X remains for the next round, X's net benefit is `3-4=-1`. If X has a zero-cost exit with payoff 0, then `0 > -1`, so X voluntarily exits. W's appeal right, X's appeal right, and the stay rule itself are identical in A and B.

Thus `procedurally identical rights` and `substantive incidence of the cost of exercising those rights` are separate variables. Cost-transfer asymmetry alone can violate one party's participation constraint, so `procedurally symmetric stay => symmetric preservation of voluntary-coexistence incentives` does not hold.

## Counterexample weakness
The values 3 and 4 are not empirical estimates; they are a minimal synthetic construction that flips the sign of the participation constraint. If W and X alternate roles at exactly equal frequencies over the long run and costs fully net out, the asymmetry can disappear. Exit costs, compensation, insurance, or side payments can also change the result. The mechanism candidate is therefore not a particular cost-sharing ratio but `separation between rights exerciser and cost bearer × cost-transfer capacity × participation constraint`.

## Testable prediction
In the same repeated game, hold total stay cost and all procedural variables fixed and change only incidence from `(W=2,X=2)` to `(W=0,X=4)`. X's next-round cooperation net benefit should change from `+1` to `-1`, and with zero-cost exit X's choice should switch from stay to exit. Giving X guaranteed compensation of at least 2, reducing its effective burden to at most 2, should remove this difference.

## Minimum-cost experiment
Build a deterministic two-actor repeated game. Fix `B=3`, `C=4`, and exit payoff=0; vary only cost incidence: A=`(2,2)`, B=`(0,4)`. Compare next-round `cooperate/exit` choices. Then vary only X compensation from 0 to 2 and test whether the participation constraint is restored.

## Judgment
- `Procedurally symmetric stays symmetrically preserve voluntary-coexistence incentives`: **KILL**
- Identical appeal rights and stay rules: **KEEP (limited descriptor)**
- Cost incidence/transfer structure × participation constraint × practical exit: **KEEP (mechanism candidate)**
- `Always splitting costs equally is safe`: **KILL** — it can ignore causal contribution, ability to bear cost, harm magnitude, and gaming incentives.
- Real-world magnitude/frequency of this mechanism: **HOLD (empirical)**

## Checkpoint
Next single task: hold rights, procedures, cost incidence, compensation, and exit equal, then construct one counterexample where only control over cost assessment/billing differs, allowing one side to strategically inflate the other's assessed cost and split voluntary-coexistence incentives.