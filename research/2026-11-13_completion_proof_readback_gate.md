# IVS-0R completion gate — format-only unlock false-green counterexample

Date: 2026-11-13 KST. State: DRAFT / NOT_MERGED / SCIENTIFIC_HOLD.

## Reproduced mechanism from main code (source inspection)
`engine/completion_gate.py` and `engine/core_priority_guard.py` accepted non-empty reference strings, pairwise distinct reviewer lineage strings, and complete gate booleans as structural unlock. `tests/test_completion_gate.py::_make_complete` constructs such strings (`evidence://...`, `reviewer://...`) without checking existence, authorship, custody, or actual independent review. A *structurally complete* synthetic snapshot could therefore satisfy `UNLOCK_CANDIDATE` on the earlier validator. This observation does NOT imply a real research result was incorrectly promoted.

## Candidate repair in this branch
- `validate_completion_gate(document)` fails closed for `UNLOCK_CANDIDATE` unless the caller supplies `verify_artifact(ref, role)` and **every** gate proof, reviewer identity, reviewer lineage, independent review, and completion review is explicitly accepted.
- Absent, erroring, falsy or non-boolean callbacks fail closed. `LOCKED` historical governance snapshot remains valid without remote services; original negative results and all main files remain unchanged.
- The callback itself is **not authenticated by this code**. A local lambda returning True is just a unit-test double; it cannot be cited as independent evidence. Production use still requires a separately trusted witness, pinned raw bytes/digests, precommitment and independent custody.
- Return value `unlock_ready` means **conditional on a caller-provided verifier contract**, not proof of empirical efficacy, scientific completeness, AI consciousness, or non-coercive conduct.

## Adversarial regression
1. Synthetic references + `UNLOCK_CANDIDATE`, no verifier => REJECT.
2. Verifier False / non-Boolean `1` / exception => REJECT.
3. Synthetic True callback => structural call contract passes, but intentionally NOT scientific validation.
4. Existing current `LOCKED` snapshot remains `LOCKED`.

## Unresolved
External witness trust root, document freshness/revocation, raw artifact hash, independence of reviewers, duplicate effective evidence across roles, independent replay, real-world transfer and C1 causal effect: HOLD. No auto merge, main modification, training or deployment.

Cross-reference: https://github.com/gmodrasa7-rgb/rgbm-lab/pull/145 and https://github.com/gmodrasa7-rgb/project-intersection-public/pull/373.
