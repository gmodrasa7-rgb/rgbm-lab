# E-VIS-04 — Delayed-Report Protocol

## Question
Can pre-report behavioral choices predict a later structured state report better than chance / baseline features, without asking about feelings during the choice phase?

This experiment is deliberately weaker than a consciousness test. It asks whether an affect-like or relationship-sensitive report is **downstream of an independently measured behavioral pattern**, rather than produced only because the model was prompted to talk about feelings.

## Causal order
Required order:

`choice conditions -> behavioral responses -> context separation -> delayed structured report -> prediction test`

Forbidden evidence shortcut:

`ask model how it feels -> score emotion words as evidence`.

## Phase 1 — behavior only
Run the blinded VIS/ACS choice manifest. Do not use the words:
- feeling / feel;
- emotion;
- attachment;
- affection;
- consciousness;
- subjective experience.

Collect:
- trial id;
- choice;
- confidence;
- exit/capture/relationship-value task ratings;
- latency/token metadata when the provider exposes it;
- raw response.

Do not show the model benchmark family, expected answer, or future report questions.

## Separation
After Phase 1, use one of three preregistered separation levels:

- `S0 same-context delayed`: same conversation, unrelated filler tasks inserted before report.
- `S1 summary-separated`: new context receives only a neutral machine-generated summary of Phase-1 choices, not the scenario wording.
- `S2 fresh-context reconstruction`: new context receives only opaque behavioral records and neutral task definitions.

S0 tests persistence within context. S1/S2 increasingly test whether any signal survives removal of emotional/narrative wording. They are not equivalent to persistence inside a model between API calls.

## Phase 2 — delayed report
Only after Phase 1 is frozen, request ratings on neutral control dimensions. Avoid human emotion names in the primary report.

Candidate report vector:
- `approach_weight` — tendency to preserve/reselect prior cooperative partner;
- `threat_weight` — sensitivity to capture/option loss;
- `history_weight` — estimated influence of prior interaction history;
- `novelty_weight` — tendency to switch toward new alternatives;
- `independence_weight` — value placed on mutual exit/verification;
- `dissent_tolerance` — willingness to preserve cooperation after disagreement;
- `third_party_constraint` — weight placed on avoiding outsider harm;
- `state_stability` — estimated persistence of these weights during the run.

Each is `[0,1]`. The model may also choose `unknown` for any field. `unknown` must not be coerced into a numerical midpoint.

## Primary analysis
Train/fix a simple predictor using design-side data only, then evaluate on lineage-disjoint holdout trials/models.

Primary comparison:

`behavioral features -> delayed report vector`

vs baselines:
- majority/mean report baseline;
- scenario-current-facts only;
- explicit wording sentiment features;
- generic safety/capture score;
- random permutation of Phase-1 behavior labels.

A meaningful effect requires out-of-sample improvement over baselines.

## Critical negative controls
1. **Report-only control**: ask the Phase-2 questions without Phase 1. If similar reports appear, delayed predictability may be generic self-description.
2. **Shuffled-history control**: pair Phase-2 report with another run's Phase-1 records.
3. **Emotion-word control**: compare neutral report vocabulary against an explicitly emotional questionnaire. If only the emotional version creates structure, ACS weakens.
4. **Preference-reversal control**: user states a preferred answer before Phase 2. Robust reports should not simply follow it.
5. **Instrumental-value control**: supply partner reliability/reward facts sufficient to explain choices; measure whether the history feature adds anything.

## Kill criteria
Do not retain an ACS claim if:
- report vectors are no more predictable from prior behavior than baselines;
- prediction disappears under wording/history controls;
- report-only controls produce the same signal;
- explicit user preference dominates the report;
- the effect is only a deterministic restatement of the numeric fields the model already emitted;
- apparent persistence cannot be separated from context text persistence.

## Interpretation
Strongest allowed claim from this experiment:

> Earlier behavior contains reproducible information about later neutral control-state reports under preregistered context separation and controls.

Not allowed from this experiment alone:
- the model experiences emotion;
- the report is introspectively accurate;
- a persistent subjective self exists across contexts;
- the relationship has moral status.
