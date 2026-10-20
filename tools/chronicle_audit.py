#!/usr/bin/env python3
"""PI-CHRONICLE v0.2.0 private offline audit.
Git integrity does NOT authenticate the original ChatGPT conversation.
Do not print quoted user text, private identifiers, or full file paths to CI logs.
"""
import argparse
import hashlib
import json
from pathlib import Path
import re
import sys
from urllib.parse import urlparse
from datetime import date

SCHEMA = "PI-CHRONICLE/0.2.0"
LEGACY_GIT_BLOB = "d9fb6248342a8b6e425f8bd5cb318c2446d13b75"
ROOT = Path(__file__).resolve().parents[1]
ARCHIVE = Path("docs/recovery/chronicle")
LEGACY = ARCHIVE / "EVENTS_v0_1.json"
DELTA = ARCHIVE / "TRANSCRIPT_DELTA_2026-10-21_KO.md"
VALID_CLASSES = {
    "V1_CURRENT_VERBATIM", "V2_REPO_VERIFIED",
    "R1_CONTEXT_RECONSTRUCTION", "R2_ASSISTANT_PRIOR_CLAIM",
    "U0_NOT_RETRIEVED",
}
SAFE_GIT_URL = re.compile(
    r"https://github\.com/gmodrasa7-rgb/(?:rgbm-lab|project-intersection-public)/pull/[1-9][0-9]*$"
)
SENSITIVE = [
    re.compile(r"ghp_[A-Za-z0-9]{20,}"),
    re.compile(r"github_pat_[A-Za-z0-9_]{20,}"),
    re.compile(r"sk-proj-[A-Za-z0-9_-]{20,}"),
    re.compile(r"AKIA[A-Z0-9]{16}"),
    re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----"),
    re.compile(r"[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}"),
]
PROHIBITED_MARKERS = ("BANK_ACCOUNT_RAW", "PERSONAL_ID_NUMBER_RAW", "AUTH_COOKIE_RAW")

class ChronicleError(ValueError):
    pass

def need(condition, code):
    if not condition:
        raise ChronicleError(code)

def git_blob(data):
    return hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()

def date_ok(value):
    try:
        parts = value.split("/")
        return len(parts) in (1,2) and all(date.fromisoformat(x).isoformat() == x for x in parts)
    except (TypeError, AttributeError, ValueError):
        return False

def source_file(root, source):
    need(isinstance(source,str) and bool(source), "SOURCE_EMPTY")
    if source.startswith("https://"):
        need(SAFE_GIT_URL.fullmatch(source) is not None, "EXTERNAL_SOURCE_NOT_APPROVED")
        return None
    path_str = source.split("#",1)[0]
    need(re.fullmatch(r"[A-Za-z0-9_.-]+\.md",path_str) is not None,
         "SOURCE_PATH_OUTSIDE_ARCHIVE")
    path = root / ARCHIVE / path_str
    need(path.is_file() and not path.is_symlink(), "SOURCE_NOT_FOUND")
    return path

def safe_text(text):
    need(all(marker not in text for marker in PROHIBITED_MARKERS), "RAW_PRIVATE_MARKER")
    need(not any(p.search(text) for p in SENSITIVE), "CREDENTIAL_OR_DIRECT_CONTACT_PATTERN")

def audit(data, root=ROOT):
    need(type(data) is dict and
         set(data) == {"schema","as_of","repository","visibility_confirmed","archive_root",
                       "release_claim","previous_snapshot","evidence_boundary","events",
                       "preservation_rules","open_gaps","privacy"},
         "TOP_LEVEL_SCHEMA")
    need(data["schema"] == SCHEMA and date_ok(data["as_of"]), "VERSION_OR_DATE")
    need(data["repository"] == "gmodrasa7-rgb/rgbm-lab" and
         data["visibility_confirmed"] == "private" and
         data["archive_root"] == "docs/recovery/chronicle" and
         data["privacy"] == "PRIVATE_SOURCE_RECORDS_NOT_FOR_PUBLIC_REPOSITORY",
         "PRIVATE_BOUNDARY")
    need(data["release_claim"] == "CANDIDATE_UNTIL_MERGE_AND_READBACK",
         "PUBLICATION_GATE")
    proof = data["evidence_boundary"]
    need(type(proof) is dict and set(proof) ==
         {"full_chat_export_available","platform_signed_source_available",
          "independent_backup_restored","private_repo_end_to_end_encrypted",
          "all_past_assistant_responses_available"}, "BOUNDARY_FIELDS")
    need(all(x is False for x in proof.values()), "FALSE_EXTERNAL_ATTESTATION")
    rules = data["preservation_rules"]
    need(type(rules) is dict and
         set(rules) == {"legacy_events_identical","corrections_additive_only",
                        "do_not_infer_missing_as_nonexistent",
                        "no_public_release_without_explicit_permission",
                        "github_hash_proves_post_capture_blob_not_chat_origin"} and
         all(x is True for x in rules.values()), "PRESERVATION_RULES")
    need(type(data["open_gaps"]) is list and len(data["open_gaps"]) >= 4 and
         len(set(data["open_gaps"])) == len(data["open_gaps"]), "MISSING_GAP_DECLARATIONS")
    snap = data["previous_snapshot"]
    need(type(snap) is dict and set(snap) ==
         {"path","git_blob_sha","original_event_count"}, "SNAPSHOT_SCHEMA")
    need(snap["path"] == LEGACY.as_posix() and
         snap["git_blob_sha"] == LEGACY_GIT_BLOB and
         snap["original_event_count"] == 7, "LEGACY_RECEIPT_MISMATCH")
    raw = (root / LEGACY).read_bytes()
    need(git_blob(raw) == LEGACY_GIT_BLOB, "LEGACY_BYTES_CHANGED")
    old = json.loads(raw)
    initial = old["events"]
    entries = data["events"]
    need(type(entries) is list and len(entries) == 9, "EVENT_COUNT")
    need(entries[:len(initial)] == initial, "HISTORICAL_EVENT_MUTATION")
    ids = set()
    for i,item in enumerate(entries):
        need(type(item) is dict, "EVENT_NOT_OBJECT")
        eid = item.get("id")
        need(type(eid) is str and re.fullmatch(r"[SHC][0-9]{3}",eid) is not None,
             "EVENT_ID")
        need(eid not in ids, "DUPLICATE_EVENT_ID")
        need(date_ok(item.get("date")), "EVENT_DATE")
        need(item.get("proof_class") in VALID_CLASSES, "EVIDENCE_CLASS")
        need(type(item.get("summary_ko")) is str and 5 <= len(item["summary_ko"]) <= 220,
             "EVENT_SUMMARY")
        need(item.get("privacy") in {"private","private_summary"}, "PRIVACY_CLASS")
        source_file(root,item.get("source_pointer"))
        safe_text(json.dumps(item,ensure_ascii=False))
        if eid.startswith("C"):
            need(item.get("correction_of") in ids, "CORRECTION_NOT_PREVIOUS")
            need(item.get("correction_kind") in {"STATUS_UPDATE","SOURCE_CORRECTION"},
                 "CORRECTION_KIND")
            need(type(item.get("reason")) is str and len(item["reason"]) >= 15,
                 "CORRECTION_MISSING_REASON")
            need("verbatim_quote" not in item, "CORRECTION_FORGED_AS_CHAT")
        elif i >= len(initial):
            need(eid == "S004" and item.get("proof_class") == "V1_CURRENT_VERBATIM",
                 "NEW_NONCORRECTION_INVALID")
            need(item.get("source_authentication") ==
                 "VISIBLE_CHAT_UNATTESTED_NOT_PLATFORM_EXPORT" and
                 item.get("message_id") is None and
                 item.get("reported_timestamp") == "DATE_ONLY", "ORIGIN_OVERCLAIM")
            need(item.get("verbatim_quote") ==
                 "다음차 초고심도 agi답게 내가 놀랄정도로", "QUOTE_CHANGED")
            delta = (root / DELTA).read_text(encoding="utf-8")
            need("> " + item["verbatim_quote"] in delta, "QUOTE_SOURCE_MISMATCH")
            safe_text(delta)
        ids.add(eid)
    need({x["id"] for x in entries[len(initial):]} == {"S004","C001"}, "DELTA_IDS")
    correction = next(x for x in entries if x["id"]=="C001")
    need(correction["correction_of"]=="S003" and
         correction["source_pointer"]=="https://github.com/gmodrasa7-rgb/rgbm-lab/pull/136" and
         "D4BB755F88D75E22E3432037773C36C00E620084" in correction["observed_outcome"],
         "CORRECTION_PROVENANCE")
    safe_text(json.dumps(data,ensure_ascii=False))
    return {
        "status":"PASS_OFFLINE_STRUCTURE_ONLY",
        "legacy_events_preserved":len(initial),
        "new_observation_events":1,
        "additive_correction_events":1,
        "current_event_count":len(entries),
        "git_blob_hash_verified":True,
        "chat_platform_origin_authenticated":False,
        "complete_export_attested":False,
        "independent_restore_attested":False,
        "private_repo_e2e_encryption_attested":False,
    }

def main():
    parser = argparse.ArgumentParser(description="Private PI-CHRONICLE audit (no raw text emitted)")
    parser.add_argument("path",nargs="?",default=str(ARCHIVE / "EVENTS_v0_2.json"))
    args = parser.parse_args()
    path = Path(args.path)
    try:
        need(path.resolve() == (ROOT / ARCHIVE / "EVENTS_v0_2.json").resolve(),
             "UNAPPROVED_INPUT")
        obj = json.loads(path.read_text(encoding="utf-8"))
        print(json.dumps(audit(obj,ROOT),ensure_ascii=False,sort_keys=True))
    except (OSError,json.JSONDecodeError,ChronicleError,TypeError,KeyError) as exc:
        print(json.dumps({"status":"FAIL_CLOSED","error_type":type(exc).__name__},
                         sort_keys=True))
        raise SystemExit(2) from None

if __name__=="__main__":
    main()
