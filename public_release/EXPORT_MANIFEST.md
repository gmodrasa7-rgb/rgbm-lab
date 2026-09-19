# Export Manifest

Publish **only** the files under `public_release/` that are listed below after the final release checklist passes.

Included:
- README.md
- RESEARCH_OVERVIEW.md
- CLAIMS_STATUS.md
- EMBODIMENT_LONG_HORIZON.md
- EXTERNAL_BASELINES.md
- PROVENANCE.md
- SAFETY_AND_DISCLOSURE.md
- RELEASE_CHECKLIST.md
- LICENSE_STATUS.md
- LICENSE_CODE_APACHE-2.0.txt
- LICENSE_DOCUMENTATION_CC-BY-4.0.md
- REVIEW_REQUEST.md
- EXPORT_INTEGRITY_2026-09-19.json
- SECURITY.md
- CODE_OF_CONDUCT.md
- CONTRIBUTING.md
- benchmark/e041_history_compression/EXPECTED_OUTPUT.json
- benchmark/e041_history_compression/run.py
- benchmark/e041_history_compression/README.md

Internal tooling may be used to validate this tree, but the whole private repository must not be made public merely because this curated directory passes.

Explicitly excluded from the first public export:
- private repository history outside this curated tree;
- raw transcripts;
- private research notes;
- operational/funding files;
- internal red-team implementations;
- unrelated branches;
- unpublished personal provenance records;
- account or identity information.

The public export should be generated from a clean copy of this manifest, not by toggling the private repository visibility.
