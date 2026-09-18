# RRG review workflow

Generate a safe HOLD-state review skeleton:

```bash
python tools/create_rrg_review.py theory/NEW_THEORY.md
```

The generator intentionally sets:

- `decision = HOLD`;
- every hard blocker to `true`;
- evaluator conflict to `unresolved`;
- weakest-node and power-reversal results to `unclear`.

That means the generated record **cannot accidentally authorize promotion**.

To promote an artifact, explicitly:

1. choose the relevant canonical invariant IDs;
2. state the strongest contradiction;
3. separate oracle variables from deployable variables;
4. classify reversibility;
5. identify affected independent branches;
6. resolve evaluator conflict;
7. run weakest-node and power-reversal tests;
8. list previously killed hypotheses and genuinely new evidence, if any;
9. clear each blocker only with a reason;
10. change the decision to `KEEP` or `MODIFY`.

The artifact's Git blob SHA is captured automatically.
If the artifact changes afterward, that review becomes stale and no longer satisfies CI.
