#!/usr/bin/env python3
"""PI-CHRONICLE v0.2.1 supplementary private source gate.
Validates locked snapshots and additive provenance ONLY, not platform chat identity.
Never prints raw user chat content or secret values to logs.
"""
from pathlib import Path
import hashlib
import json
import re
import sys
from datetime import date

ARCHIVE=Path("docs/recovery/chronicle")
OLD=ARCHIVE/"EVENTS_v0_1.json"
MIDDLE=ARCHIVE/"EVENTS_v0_2.json"
NEW=ARCHIVE/"EVENTS_v0_2_1.json"
TRANSCRIPT=ARCHIVE/"TRANSCRIPT_DELTA_2026-10-21_KO.md"
LEGACY_SHA="d9fb6248342a8b6e425f8bd5cb318c2446d13b75"
MIDDLE_SHA="093f40a3a78cec1edb33c47859aa3448f68cde06"
MERGED_SHA="7b39f677a34ce0ac318acce20cbe4bfaf5daddac"
VALID_PR="https://github.com/gmodrasa7-rgb/rgbm-lab/commit/"+MERGED_SHA
DENY=[
    re.compile(r"ghp_[A-Za-z0-9]{20,}"),
    re.compile(r"github_pat_[A-Za-z0-9_]{20,}"),
    re.compile(r"sk-proj-[A-Za-z0-9_-]{20,}"),
    re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----"),
    re.compile(r"[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}"),
]
class AuditFailure(ValueError):pass
def need(value,code):
    if not value:raise AuditFailure(code)
def blob_sha(text):
    return hashlib.sha1(b"blob "+str(len(text)).encode()+b"\0"+text).hexdigest()
def audit(root, obj=None, oldbytes=None, middlebytes=None):
    root=Path(root)
    if oldbytes is None:oldbytes=(root/OLD).read_bytes()
    if middlebytes is None:middlebytes=(root/MIDDLE).read_bytes()
    if obj is None:obj=json.loads((root/NEW).read_text(encoding="utf-8"))
    need(blob_sha(oldbytes)==LEGACY_SHA,"LEGACY_BYTES_CHANGED")
    need(blob_sha(middlebytes)==MIDDLE_SHA,"PREVIOUS_VERSION_CHANGED")
    legacy=json.loads(oldbytes)
    middle=json.loads(middlebytes)
    need(legacy.get("schema")=="PI-CHRONICLE/0.1.0" and middle.get("schema")=="PI-CHRONICLE/0.2.0","PREDECESSOR_SCHEMA")
    need(type(obj) is dict and set(obj)=={
        "schema","as_of","repository","privacy_boundary","snapshots","delta_events",
        "delta_amendments","claims","unretrieved","release_note"},"ROOT_FIELDS")
    need(obj["schema"]=="PI-CHRONICLE/0.2.1" and obj["repository"]=="gmodrasa7-rgb/rgbm-lab"
        and obj["privacy_boundary"]=="PRIVATE_ONLY","PRIVATE_VERSION")
    try:
        need(date.fromisoformat(obj["as_of"]).isoformat()==obj["as_of"],"DATE")
    except (ValueError,TypeError):raise AuditFailure("DATE") from None
    need(obj["snapshots"]==[
      {"path":OLD.as_posix(),"git_blob_sha1":LEGACY_SHA,"event_count":len(legacy["events"])},
      {"path":MIDDLE.as_posix(),"git_blob_sha1":MIDDLE_SHA,"event_count":len(middle["new_events"])}
    ],"SNAPSHOT_CHAIN")
    claims=obj["claims"]
    need(type(claims) is dict and set(claims)=={
        "all_chatgpt_raw_export_imported","platform_origin_authenticated",
        "independent_restore_performed","github_private_end_to_end_encrypted",
        "automatic_chat_ingestion_enabled","scientific_truth_implied"},"CLAIM_FIELDS")
    need(all(value is False for value in claims.values()),"FALSE_ASSURANCE")
    need(obj["release_note"]=="INCREMENTAL_PROVENANCE_EXTENSION_NOT_REPLACEMENT_FOR_V0_2","RELEASE_KIND")
    need(type(obj["unretrieved"]) is list and set(legacy["unretrieved"]).issubset(set(obj["unretrieved"])),"UNKNOWN_ERASED")
    previous_ids={x["id"] for x in legacy["events"]}|{x["id"] for x in middle["new_events"]}
    need(len(obj["delta_events"])==1 and len(obj["delta_amendments"])==1,"DELTA_COUNT")
    event=obj["delta_events"][0]
    need(event["id"]=="S005" and event["id"] not in previous_ids
        and event["proof_class"]=="V1_CURRENT_VERBATIM" and event["actor"]=="USER"
        and event["date"]=="2026-10-21","DELTA_EVENT_ID")
    need(event["source_pointer"]==TRANSCRIPT.as_posix()+"#s005","DELTA_POINTER")
    need(event["time_precision"]=="DAY_ONLY" and event["platform_message_id"] is None
        and event["chat_origin_attestation"]=="VISIBLE_CONTEXT_ONLY_NOT_A_SIGNED_CHAT_EXPORT","SOURCE_NOT_ATTESTED")
    need(event["privacy"]=="private_summary","DELTA_PRIVACY")
    need(event["verbatim"]=="다음차 초고심도 agi답게 내가 놀랄정도로","QUOTE_CHANGED")
    original=(root/TRANSCRIPT).read_text(encoding="utf-8")
    need("## S005" in original and "> "+event["verbatim"] in original,"QUOTE_NOT_IN_SOURCE")
    amend=obj["delta_amendments"][0]
    need(amend["change_id"]=="A002" and amend["change_id"] not in {x["change_id"] for x in middle["amendments"]}
        and amend["target_registry"]=="EVENTS_v0_2.json" and amend["target_field"]=="release_status","AMENDMENT_ID")
    need(amend["previous"]==middle["release_status"]
         and amend["current"]=="PUBLISHED_TO_PRIVATE_MAIN_WITH_READBACK_CONFIRMED_AT_THIS_REVIEW"
         and amend["source_pointer"]==VALID_PR and amend["evidence_scope"]=="GITHUB_MAIN_FILE_READBACK_NOT_CHAT_PLATFORM_PROOF"
         and len(amend["reason_ko"])>=20,"CORRECTION_PROVENANCE")
    serialized=json.dumps(obj,ensure_ascii=False)
    for candidate in (original,serialized):
        need(not any(p.search(candidate) for p in DENY),"SECRET_OR_DIRECT_CONTACT_PATTERN")
    return {"status":"PASS_PRIVATE_STRUCTURE_ONLY","snapshots_locked":2,"delta_events":1,
        "delta_amendments":1,"platform_chat_origin_verified":False,
        "complete_chat_history_recovered":False,"independent_restore_verified":False}

if __name__=="__main__":
    try:
        data=audit(Path(__file__).resolve().parents[3])
        print(json.dumps(data,sort_keys=True))
    except (OSError,ValueError,KeyError,TypeError,IndexError) as exc:
        print(json.dumps({"status":"FAIL_CLOSED","error_type":type(exc).__name__},sort_keys=True))
        sys.exit(2)
