# Repository structure repair v0.1 — English Original 2
2026-09-29

Source commit: f0c09d1113d31d92f30c936946869af311952c9c.

Observation: all 1,294 source files matched their Git blob SHAs. Inventory v0.2 contained 1,054 paths; 240 additions were absent, with no removed paths. This is a structural census, not completed semantic review.

Reproduction: `python tools/validate_repository_structure.py` reported 14 issues: 13 metadata values treated as paths and one old README mirror requirement applied to an intentional bilingual pointer. The previous session interruption's execution-environment cause was not established; these issues are not claimed to explain that interruption.

Repair: explicitly identified metadata fields are validated as strings; other reference fields retain file-existence checks. Navigation declares `root_readme_mode`: bilingual_pointer requires both real language links and files; default mirror_ko remains an exact-copy contract. Checks were not disabled and source documents were not deleted.

Organization: inventory v0.3 records paths and SHAs for the fixed source commit. It makes no recursive self-hash claim; the resulting commit diff records this repair. README, master indexes, and navigation link six questions to representative theories, experiments, counterexamples, and gaps. Korean Original 1 and English Original 2 are stored together.

Validation: structure check PASS and all question-map targets exist. Standard pytest execution was unavailable because pytest is not installed. A temporary direct harness parsed the same test module via AST, removed only its pytest import/decorators, and ran the 11 existing plus five new cases in temporary copies: 16 passed. Both missing language links, missing theory paths, registry collisions, and mirror-contract violations were injected. This is not a full-suite or CI pass claim. In an environment with pytest, rerun `python -m pytest tests/test_repository_structure.py -q`.

Prevention: update path/metadata type contracts when adding registry fields; update validation and negative cases when changing entrypoint roles; anchor every census to a source commit and explicit scope.

Remaining: complete semantic classification, duplicate assessment, sentence-level alignment of all 1,294 files, external model evaluation, and independent replication. Representative navigation is not comprehensive scientific validation.
