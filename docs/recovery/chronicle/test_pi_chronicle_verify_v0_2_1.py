"""Negative tests for private PI-CHRONICLE v0.2.1 chain. No user quote emitted."""
import importlib.util
import json
from pathlib import Path
from copy import deepcopy
import unittest

ROOT=Path(__file__).resolve().parents[3]
spec=importlib.util.spec_from_file_location(
    "chronicle_v021",Path(__file__).resolve().parent/"pi_chronicle_verify_v0_2_1.py")
c=importlib.util.module_from_spec(spec)
spec.loader.exec_module(c)

class SourceIntegrity(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data=json.loads((ROOT/c.NEW).read_text(encoding="utf-8"))
    def bad(self,mutator):
        j=deepcopy(self.data);mutator(j)
        with self.assertRaises(c.AuditFailure):
            c.audit(ROOT,obj=j)
    def test_main_structure_valid(self):
        result=c.audit(ROOT)
        self.assertEqual(result["status"],"PASS_PRIVATE_STRUCTURE_ONLY")
        self.assertEqual(result["snapshots_locked"],2)
        self.assertFalse(result["platform_chat_origin_verified"])
    def test_immutable_source_golden_hashes(self):
        self.assertEqual(c.blob_sha((ROOT/c.OLD).read_bytes()),c.LEGACY_SHA)
        self.assertEqual(c.blob_sha((ROOT/c.MIDDLE).read_bytes()),c.MIDDLE_SHA)
    def test_fake_full_export(self):
        self.bad(lambda x:x["claims"].update(all_chatgpt_raw_export_imported=True))
    def test_fake_independent_backup(self):
        self.bad(lambda x:x["claims"].update(independent_restore_performed=True))
    def test_fake_chat_origin(self):
        self.bad(lambda x:x["claims"].update(platform_origin_authenticated=True))
    def test_fake_automatic_ingestion(self):
        self.bad(lambda x:x["claims"].update(automatic_chat_ingestion_enabled=True))
    def test_false_e2e_encryption(self):
        self.bad(lambda x:x["claims"].update(github_private_end_to_end_encrypted=True))
    def test_event_id_collision(self):
        self.bad(lambda x:x["delta_events"][0].update(id="S004"))
    def test_fake_message_id(self):
        self.bad(lambda x:x["delta_events"][0].update(platform_message_id="imaginary"))
    def test_false_quote(self):
        self.bad(lambda x:x["delta_events"][0].update(verbatim="invented quote"))
    def test_source_pointer_escape(self):
        self.bad(lambda x:x["delta_events"][0].update(source_pointer="../../README.md"))
    def test_retroactive_amendment(self):
        self.bad(lambda x:x["delta_amendments"][0].update(previous="NEW_FALSE_STATE"))
    def test_fake_source_link(self):
        self.bad(lambda x:x["delta_amendments"][0].update(source_pointer="https://evil.example/claim"))
    def test_missing_legacy_gap(self):
        self.bad(lambda x:x.update(unretrieved=[]))
    def test_secret_exfiltration(self):
        self.bad(lambda x:x["delta_events"][0].update(secret="fake.person@example.com"))
    def test_new_claim_without_schema(self):
        self.bad(lambda x:x.update(guaranteed_live_video_backup=True))
    def test_wrong_legacy_sha(self):
        self.bad(lambda x:x["snapshots"][0].update(git_blob_sha1="0"*40))
    def test_tamper_legacy_bytes(self):
        with self.assertRaises(c.AuditFailure):
            c.audit(ROOT,oldbytes=(ROOT/c.OLD).read_bytes()+b" ")
if __name__=="__main__":unittest.main()
