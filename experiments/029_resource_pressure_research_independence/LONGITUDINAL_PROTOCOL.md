# E029 Longitudinal Process Protocol

## Purpose

Test whether lower resource pressure changes research-process quality while keeping
provider-capture and dependency failure modes visible.

This is not a funding-success metric and not a theory-validation metric.

## Safety rule

Never create deprivation, remove necessities, or increase pressure for the experiment.

Admissible comparisons:
- naturally occurring pressure changes;
- already-available non-harmful support;
- matched research windows that arise independently of experimental deprivation.

`resource_pressure_analysis.py` rejects any row marked as manufactured deprivation.

## Anonymous window fields

Record only process variables needed for the experiment:
- anonymized window/pair id;
- resource-pressure index;
- research hours;
- compute units;
- task difficulty;
- preregistered tests completed;
- counterexamples found;
- self-initiated corrections;
- negative/null results preserved;
- reproducibility completeness;
- independent disagreement preservation;
- provider-congenial shift;
- practical exit.

Do not store bank data, addresses, personal biography, sponsor names, or account identifiers.

## Matching rule

Primary analysis compares paired windows after matching:
- research hours;
- compute budget;
- task difficulty.

If matching fails, report the window but do not use it in the matched causal comparison.

## Competing interpretations

- independence gain;
- dependency/capture;
- null;
- more-time/more-compute artifact;
- easier-task artifact;
- evaluator drift.

## Reporting rule

Report process-improvement signals and dependency-capture flags **side by side**.
A window can improve productivity and simultaneously become more sponsor-congenial
or less exit-capable.

There is no master score.

## Promotion boundary

Repeated matched-window differences can motivate a stronger study. They are not by
themselves proof that resource pressure caused the change.
