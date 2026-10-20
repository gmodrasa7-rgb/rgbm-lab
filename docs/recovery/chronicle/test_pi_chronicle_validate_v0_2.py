"""Fault-injection regression for private chronicle, no transcript emitted."""
import importlib.util
import json
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("chronicle_gate", HERE / "pi_chronicle_validate_v0_2.py")
gate = importlib.util.module_from_spec(spec)
spec.loader.exec_module(gate)

class ChronicleTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.folder = self.root / gate.ARCHIVE
        self.folder.mkdir(parents=True)
        self.old = self.folder / "EVENTS_v0_1.json"
        self.new = self.folder / "EVENTS_v0_2.json"
        self.doc = self.folder / "RECURSIVE_PROTOCOL_v0_2_KO.md"
        prior = {"schema":"PI-CHRONICLE/0.1.0","repository":"owner/repo",
                 "events":[{"id":"S003","proof_class":"V1_CURRENT_VERBATIM","observed_outcome":"OLD"}],
                 "unretrieved":["RAW_CHAT_NOT_AVAILABLE"]}
        self.old.write_text(json.dumps(prior),encoding="utf-8")
        self.doc.write_text("## S004\n> 원문 보존\n",encoding="utf-8")
        self.obj = {
            "schema":"PI-CHRONICLE/0.2.0","repository":"owner/repo","release_status":"CANDIDATE_UNTIL_PRIVATE_MAIN_READBACK",
            "privacy_boundary":"PRIVATE_ONLY","visibility_confirmed":"private","public_export":False,
            "automatic_ingestion":False,"full_chat_export_available":False,
            "independent_restore_test":"NOT_PERFORMED",
            "source_snapshot":{"path":gate.OLD.as_posix(),"git_blob_sha1":gate.blob_sha1(self.old.read_bytes()),
                               "retention":"IMMUTABLE","preserve_original_events":True},
            "new_events":[{"id":"S004","proof_class":"V1_CURRENT_VERBATIM","verbatim":"원문 보존",
                           "source_pointer":(gate.ARCHIVE/"RECURSIVE_PROTOCOL_v0_2_KO.md").as_posix()+"#s004",
                           "privacy":"private"}],
            "amendments":[{"change_id":"A001","target_id":"S003","field":"observed_outcome",
                           "previous":"OLD","proof_class":"V2_REPO_VERIFIED",
                           "source_pointer":"https://github.com/o/r/commit/s"}],
            "unretrieved":["RAW_CHAT_NOT_AVAILABLE"]}
        self.save()

    def save(self):
        self.new.write_text(json.dumps(self.obj,ensure_ascii=False),encoding="utf-8")

    def errors(self):
        return gate.validate(self.root,True)

    def test_valid(self):
        self.assertEqual([],self.errors())

    def test_private_fail_closed(self):
        self.assertIn("E02_PRIVATE_NOT_CONFIRMED",gate.validate(self.root,False))

    def test_legacy_tamper(self):
        self.old.write_text(self.old.read_text()+" ",encoding="utf-8")
        self.assertIn("E06_ORIGINAL_BLOB_MISMATCH",self.errors())

    def test_duplicate_event(self):
        self.obj["new_events"][0]["id"]="S003"
        self.save()
        self.assertIn("E08_DUPLICATE_EVENT",self.errors())

    def test_false_quote(self):
        self.obj["new_events"][0]["verbatim"]="누락된 발언"
        self.save()
        self.assertIn("E12_VERBATIM_NOT_FOUND",self.errors())

    def test_public_export(self):
        self.obj["public_export"]=True
        self.save()
        self.assertIn("E04_PRIVACY_BOUNDARY",self.errors())

    def test_retroactive_rewrite(self):
        self.obj["amendments"][0]["previous"]="MODIFIED"
        self.save()
        self.assertIn("E15_PRIOR_STATE_NOT_PRESERVED",self.errors())

    def test_release_receipt_required(self):
        self.obj["release_status"]="ACTIVE_STRUCTURAL_ONLY"
        self.save()
        self.assertIn("E18_RELEASE_RECEIPT_MISSING",self.errors())

    def test_missing_source(self):
        self.doc.unlink()
        self.assertIn("E10_SOURCE_NOT_ANCHORED",self.errors())

    def test_unknown_erasure(self):
        self.obj["unretrieved"]=[]
        self.save()
        self.assertIn("E17_UNKNOWN_COVERAGE_ERASURE",self.errors())

if __name__=="__main__":
    unittest.main()
