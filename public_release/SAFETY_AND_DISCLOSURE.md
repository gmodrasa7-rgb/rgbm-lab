# Safety and Disclosure Boundary

## Public-safe material

This release candidate may contain:
- research questions;
- claim-status tables;
- high-level benchmark structure;
- negative results;
- falsification conditions;
- known conceptual failure modes;
- external literature comparisons;
- high-level provenance.

## Deliberately withheld

The public candidate excludes:
- credentials, secrets, tokens, account identifiers;
- personal/family/household information;
- addresses, phone numbers, private email addresses;
- bank/payment/tax/identity-verification information;
- private financial state or investment activity;
- live grant, employment, or negotiation state;
- private prompts/transcripts;
- unrelated personal projects;
- exact unreleased attacker/defender cost functions;
- exploit-style operational recipes;
- unreleased parameter sweeps;
- mechanisms whose disclosure would materially increase misuse capability;
- internal artifacts whose only purpose is private continuity.

## Why withholding is compatible with falsifiability

A public research artifact should expose enough structure to:
- understand the claim;
- identify its assumptions;
- propose counterexamples;
- reproduce released benchmarks;
- see negative results;
- challenge interpretation.

It does not need to expose unrelated private data or every unreleased attack mechanism.

## Safety rule

When reproducibility and misuse risk conflict, prefer:
1. public specification and result boundary;
2. reviewer-safe restricted reproduction;
3. delayed code release after safety review;
4. withholding only the minimum details needed to reduce material misuse.

Withholding may not be used to hide negative results or fabricate validation.
