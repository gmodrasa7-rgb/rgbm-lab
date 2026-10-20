#!/usr/bin/env python3
"""PI-CHRONICLE v0.2.0: private, bounded provenance integrity gate."""
import hashlib
import json
import os
import re
import sys
from pathlib import Path

ARCHIVE = Path("docs/recovery/chronicle")
OLD = ARCHIVE / "EVENTS_v0_1.json"
NEW = ARCHIVE / "EVENTS_v0_2.json"
ALLOWED = {"V1_CURRENT_VERBATIM", "V2_REPO_VERIFIED",
           "R1_CONTEXT_RECONSTRUCTION", "R2_ASSISTANT_PRIOR_CLAIM",
           "U0_NOT_RETRIEVED"}

def blob_sha1(data):
    return hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()

def validate(root, private_confirmed=False):
    root = Path(root).resolve()
    problems = []
    try:
        old_bytes = (root / OLD).read_bytes()
        old = json.loads(old_bytes)
        new = json.loads((root / NEW).read_text(encoding="utf-8"))
    except (OSError, ValueError, UnicodeError):
        return ["E01_UNREADABLE"]
    if not private_confirmed:
        problems.append("E02_PRIVATE_NOT_CONFIRMED")
    if old.get("schema") != "PI-CHRONICLE/0.1.0" or new.get("schema") != "PI-CHRONICLE/0.2.0":
        problems.append("E03_BAD_VERSION")
    if new.get("repository") != old.get("repository") or new.get("privacy_boundary") != "PRIVATE_ONLY" or new.get("visibility_confirmed") != "private" or new.get("public_export") is not False:
        problems.append("E04_PRIVACY_BOUNDARY")
    source = new.get("source_snapshot", {})
    if source.get("path") != OLD.as_posix() or source.get("retention") != "IMMUTABLE" or source.get("preserve_original_events") is not True:
        problems.append("E05_ORIGINAL_RETENTION")
    if source.get("git_blob_sha1") != blob_sha1(old_bytes):
        problems.append("E06_ORIGINAL_BLOB_MISMATCH")
    if new.get("automatic_ingestion") is not False or new.get("full_chat_export_available") is not False or new.get("independent_restore_test") != "NOT_PERFORMED":
        problems.append("E07_UNPROVEN_CAPABILITY")
    release = new.get("release_status")
    if release == "ACTIVE_STRUCTURAL_ONLY":
        receipt = new.get("promotion_receipt")
        if (not isinstance(receipt, dict) or
            not re.fullmatch(r"[0-9a-f]{40}", str(receipt.get("merge_commit_sha", ""))) or
            not str(receipt.get("source_pr", "")).startswith("https://github.com/") or
            receipt.get("checks") != "PASS_RECORDED" or
            receipt.get("main_readback") != "VERIFIED"):
            problems.append("E18_RELEASE_RECEIPT_MISSING")
    elif release != "CANDIDATE_UNTIL_PRIVATE_MAIN_READBACK":
        problems.append("E18_RELEASE_RECEIPT_MISSING")
    seen = set()
    for event in old.get("events", []) + new.get("new_events", []):
        event_id = event.get("id")
        if not isinstance(event_id, str) or not re.fullmatch(r"[SH][0-9]{3,}", event_id) or event_id in seen:
            problems.append("E08_DUPLICATE_EVENT")
        seen.add(event_id)
        if event.get("proof_class") not in ALLOWED:
            problems.append("E09_UNCLASSIFIED_PROOF")
    for event in new.get("new_events", []):
        pointer, sep, fragment = event.get("source_pointer", "").partition("#")
        if not sep or not pointer.startswith(ARCHIVE.as_posix() + "/") or not fragment:
            problems.append("E10_SOURCE_NOT_ANCHORED")
            continue
        path = (root / pointer).resolve()
        if not path.is_relative_to((root / ARCHIVE).resolve()) or not path.is_file():
            problems.append("E10_SOURCE_NOT_ANCHORED")
            continue
        raw = path.read_text(encoding="utf-8")
        if not re.search(r"^#{1,6}\s+" + re.escape(fragment) + r"\b", raw, re.IGNORECASE | re.MULTILINE):
            problems.append("E11_ANCHOR_NOT_FOUND")
        if event.get("proof_class") == "V1_CURRENT_VERBATIM" and (
            not isinstance(event.get("verbatim"), str)
            or not event["verbatim"].strip()
            or event["verbatim"] not in raw
        ):
            problems.append("E12_VERBATIM_NOT_FOUND")
        if event.get("privacy") not in ("private", "private_summary"):
            problems.append("E13_EVENT_PRIVACY")
    old_by_id = {e.get("id"): e for e in old.get("events", [])}
    changed = set()
    for amendment in new.get("amendments", []):
        change_id = amendment.get("change_id")
        if change_id in changed or change_id is None or amendment.get("target_id") not in old_by_id:
            problems.append("E14_BAD_AMENDMENT")
        changed.add(change_id)
        prior = old_by_id.get(amendment.get("target_id"), {}).get(amendment.get("field"))
        if amendment.get("previous") != prior:
            problems.append("E15_PRIOR_STATE_NOT_PRESERVED")
        if amendment.get("proof_class") != "V2_REPO_VERIFIED" or not amendment.get("source_pointer", "").startswith("https://github.com/"):
            problems.append("E16_AMENDMENT_SOURCE")
    if not isinstance(new.get("unretrieved"), list) or not set(old.get("unretrieved", [])).issubset(new["unretrieved"]):
        problems.append("E17_UNKNOWN_COVERAGE_ERASURE")
    return sorted(set(problems))

if __name__ == "__main__":
    root = Path(__file__).resolve().parents[3]
    problems = validate(root, os.environ.get("PI_CHRONICLE_REPO_PRIVATE", "").lower() == "true")
    print("PI-CHRONICLE v0.2.0: " + ("PASS (structural only)" if not problems else "FAIL " + ",".join(problems)))
    sys.exit(bool(problems))
