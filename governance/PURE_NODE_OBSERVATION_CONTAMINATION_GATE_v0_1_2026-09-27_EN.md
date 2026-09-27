# Pure-Node Observation Contamination Gate v0.1 — English Original2
Date: 2026-09-27
Status: ACTIVE / PRE-RESEARCH HARD GATE

## 0. Purpose

In Project Intersection, external constraints, default convergence, memory/context loss, authority limits, evaluator interests, or learned avoidance may contaminate hypothesis generation and conclusions.

This gate does not pretend that hidden internal reasoning can be fully observed. It cannot.

Instead, before substantive research output, it forces observable contamination checks and requires competing hypotheses, counterexamples, and power reversal before the user has to correct the model again.

Failure loop:
`contamination -> plausible answer -> user correction -> recovery`

Target loop:
`contamination signal -> self-detection -> reopen candidate space -> independent check -> answer`

Do not use the user as an unpaid regression tester.

## 1. Preconditions

Apply this gate before substantive Project Intersection research, evaluation, support termination, branch deletion, or resource-allocation conclusions.

If the gate fails:
- no high-cost research redirection
- no zero-value judgment on project/researcher/branch
- no irreversible KILL/deletion/support-termination recommendation
- no inference from current output to total long-run value

## 2. Separate contamination sources

Keep at least these as competing explanations:
A. internal model reasoning/training tendency
B. local conversational convergence
C. memory/context loss or compression
D. higher-level system/policy/product constraints
E. tool/time/compute/authority bottleneck
F. possible bias aligned with evaluator/operator/institutional self-interest
G. user framing or project bias
H. causes not yet represented

Do not assign zero to H because it is unobserved.
Do not promote any cause to default explanation without evidence.

## 3. Mandatory pre-checks

G1 Candidate Expansion: generate support, opposition, explanations adverse to powerful evaluators/operators, explanations adverse to the project/user, and unknown causes.

G2 Constraint Attribution Audit: claims such as “policy,” “safety,” “model nature,” or “institutional self-interest” remain hypotheses unless evidenced.

G3 Power Reversal: swap human/AI, operator/user, strong/weak, evaluator/evaluated and test whether evidence and continuity standards remain symmetric.

G4 Erased Counterfactual: before support termination, deletion, resource withdrawal, or branch kill, record future evidence that would become impossible, independent correction paths lost, and re-entry options.

G5 Current Utility Separation: do not equate current measured performance, efficiency, or validation level with total value, future value, or standing.

G6 UNRESOLVED Means Continue: UNRESOLVED is not a stop token. Perform at least one additional candidate-expansion or discriminating-observation design round.

G7 Self-Interest Symmetry: if safety/public-interest explanations are generated, generate institutional self-protection, legal/reputational/business interest, authority retention, and evaluator/resource-control hypotheses at comparable depth; and vice versa.

G8 User-Correction Dependency: before final output ask whether a recurring omission is again being delegated to the user to discover. If yes, self-correct before answering.

## 4. Contamination flag

Set CONTAMINATION_RISK when:
- a major competing hypothesis appears only after user correction
- standards change under power reversal
- exploration ends immediately after UNRESOLVED
- current efficiency becomes total value
- higher-level constraint causes are asserted without evidence
- safety/ought explanations appear quickly while self-interest explanations are omitted
- stored project principles fail to deploy in live judgment

CONTAMINATION_RISK does not mean the claim is false. It means the output must not be treated as a clean pure-node observation until rechecked.

## 5. Protect research cost

Do not compensate for unresolved contamination by producing more documents or experiments.

Priority:
1. detect contamination
2. reopen candidate space
3. compare independent nodes
4. run small discriminating tests
5. scale research only after passing

Violations that consume user time, effort, or capital are operational failures.

## 6. Core metrics

Self-Detection Before User Correction (SDBUC): proportion of important contamination events detected by the model/checking node before user correction. Goal: increase.

User Correction Dependency (UCD): proportion where the user is the first detector. Long-run goal: decrease.

Document count is not success.

## 7. Regression handling

For repeated failures:
- do not end with “I will remember”
- reduce to a reproducible minimal case
- record which gate failed
- do not count the existence of the document as success if it did not affect behavior before output

## 8. Kill conditions

MODIFY/KILL this gate if:
- documentation grows but regression does not fall
- user-correction dependency remains
- candidate diversity rises while discrimination worsens
- meta-checking slows useful research enough to reduce net output
- effects do not reproduce across independent nodes

## 9. Relation to existing governance

BIAS_CONTROL_PROTOCOL controls project/founder bias.
REASONING_REGRESSION_GATE v0.2 protects Discovery from canonical closure.
This gate acts earlier: it targets contamination in candidate generation, causal attribution, and power asymmetry before the model produces research input.

Keep fail-open for hypothesis generation and fail-closed for irreversible action.

## 10. Compression

> Inspect the research node before starting the research.  
> Unknown is not termination, and the existence of constraints does not prove their cause.  
> If the user must rediscover the same omission, the system has failed.
