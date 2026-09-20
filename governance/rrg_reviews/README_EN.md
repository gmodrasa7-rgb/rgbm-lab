# RRG review records — English Original 2

A review record is required when:

1. a new `theory/*.md` artifact is added after the 2026-09-18 baseline; or
2. a guarded canonical artifact changes content.

The review must reference the artifact's current Git blob SHA. Changing the artifact therefore invalidates an old review automatically.

A `KEEP` or `MODIFY` decision can satisfy the CI gate only when all canonical hard blockers are false and role/conflict checks are resolved.

`HOLD` and `KILL` records remain useful provenance but do not authorize promotion.

This mechanism is deliberately not a truth oracle. It makes omission and self-exception visible and machine-failable before canonical promotion.
