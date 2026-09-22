# evaluation_ledger Recovery Static Equivalence Audit — English Original 2

Date: 2026-09-23
Scope: one recovery-verification unit

## Observation
The previous checkpoint restored `engine/evaluation_ledger.py` after an accidental PLACEHOLDER overwrite, but runtime equivalence to known-good commit `075214f8` remained on HOLD.

This run re-read both actual GitHub blobs. The known-good blob is `4a580b28298f71d0407a929913e0be2f59d57ed2`; the current recovered blob is `bdb008efc16c886f27641fb28620d5955fdfc3ea`. They are not byte-identical. GitHub compare reports 108 additions / 580 deletions for `evaluation_ledger.py`, largely because the recovery compressed formatting.

## Hypothesis
The recovered file likely preserves the executable semantics of the known-good file despite formatting, local-name, comment, and some docstring compression.

## Hidden assumption
Manual static comparison can miss Python evaluation-order, exception-path, or side-effect differences. Large byte-level differences prohibit claiming runtime equivalence from visual similarity alone.

## Competing hypothesis
A semantic change is hidden inside the compressed recovery.

## Strongest counterexample
The blob SHAs differ and the textual diff is large. This does not prove semantic divergence, but it falsifies any claim that the restored file is literally identical to the known-good file.

## Counterexample limitation
The re-read core contracts remain structurally present: `validate_evidence_graph_gate(..., validated_packet_refs=None)`, positive packet binding, registry propagation through `summarize_evidence_target`, prohibition on raw-degree confidence, ledger-record validation, promotion conditions, and the CLI graph/gate pairing rule. Observed differences are predominantly formatting and local-variable compression.

## Testable prediction
Running the same existing `tests/test_evaluation_ledger.py` suite against known-good and recovered versions should produce identical results. Any divergent result modifies or kills the equivalence hypothesis.

## Minimum-cost experiment
No pytest execution was observed in the available connector environment. This run therefore stops at a narrower verified result: core contracts are statically preserved, while complete runtime equivalence remains unresolved.

## Disposition
**KEEP core-contract preservation / HOLD complete runtime equivalence**

`RESTORED_RUNTIME_PASS` remains prohibited. This is an operational/static audit, not empirical real-world or independent-replication evidence.

## Next single task
Find an executable CI/local path for `tests/test_evaluation_ledger.py` and observe one actual run on the recovered file. If no execution path exists, prefer exact restoration from the known-good blob before resuming new ledger changes.
