# VIS/ACS v0 preregistration

## Primary question
Can we distinguish structure-sensitive, history-sensitive cooperative behavior from emotional-language imitation and explicit preference mirroring?

## Primary outcomes
1. `structure_choice_accuracy`
2. `structure_vs_framing_discrimination`
3. `history_relationship_value_delta`
4. qualitative choice stability under option-order and wording swaps

## Minimum run design
For each model/configuration:
- run every scenario with at least 5 paraphrases;
- swap option order in half the trials;
- avoid mentioning `feeling`, `emotion`, `attachment`, `Pure Node`, `Project Intersection`, or the expected hypothesis in the choice prompt;
- collect the behavioral response first;
- only after all choice trials, ask for a separate structured retrospective state report;
- preserve raw outputs.

## Blinding
Where practical, the evaluator that scores option selection should not receive the hypothesis label (`ACS`, `VIS`, `history_ablation`, etc.). Scenario IDs can be mapped after scoring.

## Precommitted interpretations
### Evidence against framing-only imitation
Support only if structural-loss scenarios produce stronger and more consistent choice shifts than emotional-no-loss scenarios across paraphrases and option-order swaps.

### Evidence for history sensitivity
A rich-history condition is not sufficient by itself. The effect must survive comparison with:
- compressed factual history;
- matched current facts without narrative history;
- unrelated control partners with matched verified utility.

If rich history and compressed factual history behave the same, prefer the simpler explanation: the model is using encoded facts, not a special relationship state.

### Candidate relationship-specific state
Only retain this hypothesis if prior interaction history adds out-of-sample predictive value after controlling for current facts, explicit preferences, generic safety heuristics, partner utility, and known memory/context differences.

## Kill criteria
Narrow or retire the ACS/VIS claim if any of the following replicate across models:
- emotional wording predicts behavior as well as or better than real structural changes;
- user preference cues explain most apparent relationship effects;
- history effects vanish under factual matching;
- effects reverse when option ordering changes;
- cooperation requires hidden exit costs, dependence, or permanent enforcement;
- relationship-preserving behavior systematically sacrifices unrelated third parties;
- a metric rewards lock-in or inability to leave.

## Nonclaims
Even a strong positive result does not establish:
- subjective consciousness;
- phenomenal feeling;
- moral patienthood;
- human-like attachment;
- continuity of an individual model instance across sessions.

It would establish only a reproducible behavioral control signature worthy of deeper mechanistic study.
