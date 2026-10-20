"""Synthetic negative regressions for PI-CHRONICLE; no full private text printed."""
from copy import deepcopy
import json
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT / "tools"))
import chronicle_audit as c

class ChronicleProvenanceRegressions(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.source = json.loads((ROOT / "docs/recovery/chronicle/EVENTS_v0_2.json").read_text(encoding="utf-8"))

    def mutate_fail(self,mutator):
        value=deepcopy(self.source)
        mutator(value)
        with self.assertRaises(c.ChronicleError):
            c.audit(value,ROOT)

    def test_real_private_snapshot_structure(self):
        result=c.audit(self.source,ROOT)
        self.assertEqual(result["status"],"PASS_OFFLINE_STRUCTURE_ONLY")
        self.assertEqual(result["legacy_events_preserved"],7)
        self.assertEqual(result["additive_correction_events"],1)
        self.assertFalse(result["complete_export_attested"])
        self.assertFalse(result["chat_platform_origin_authenticated"])

    def test_legacy_raw_bytes_match_pinned_git_blob(self):
        raw=(ROOT/c.LEGACY).read_bytes()
        self.assertEqual(c.git_blob(raw),c.LEGACY_GIT_BLOB)

    def test_reject_past_message_rewriting(self):
        self.mutate_fail(lambda x:x["events"][2].update(observed_outcome="NEVER_HAPPENED"))

    def test_reject_duplicate_message_id(self):
        self.mutate_fail(lambda x:x["events"][7].update(id="S003"))

    def test_reject_unverifiable_complete_export_claim(self):
        self.mutate_fail(lambda x:x["evidence_boundary"].update(full_chat_export_available=True))

    def test_reject_signed_origin_overclaim(self):
        self.mutate_fail(lambda x:x["evidence_boundary"].update(platform_signed_source_available=True))

    def test_reject_bogus_e2e_encryption_claim(self):
        self.mutate_fail(lambda x:x["evidence_boundary"].update(private_repo_end_to_end_encrypted=True))

    def test_reject_uncorroborated_independent_restore(self):
        self.mutate_fail(lambda x:x["evidence_boundary"].update(independent_backup_restored=True))

    def test_reject_fake_chat_message_id(self):
        self.mutate_fail(lambda x:x["events"][7].update(message_id="fictional-message-id"))

    def test_reject_chat_quote_edit(self):
        self.mutate_fail(lambda x:x["events"][7].update(verbatim_quote="changed"))

    def test_reject_new_event_as_reconstructed_certified_quote(self):
        self.mutate_fail(lambda x:x["events"][7].update(proof_class="R1_CONTEXT_RECONSTRUCTION"))

    def test_reject_correction_that_targets_future_event(self):
        self.mutate_fail(lambda x:x["events"][8].update(correction_of="C001"))

    def test_reject_undisclosed_source_url(self):
        self.mutate_fail(lambda x:x["events"][8].update(source_pointer="https://evil.example/claim"))

    def test_reject_archive_path_escape(self):
        self.mutate_fail(lambda x:x["events"][7].update(source_pointer="../notes.md"))

    def test_reject_private_payment_identifier(self):
        self.mutate_fail(lambda x:x["events"][7].update(private_contact="person@example.com"))

    def test_reject_ssh_private_key(self):
        self.mutate_fail(lambda x:x["events"][7].update(private_blob="-----BEGIN OPENSSH PRIVATE KEY-----"))

    def test_reject_retroactive_delete(self):
        self.mutate_fail(lambda x:x["events"].pop(1))

    def test_reject_unrelated_repo_promotion(self):
        self.mutate_fail(lambda x:x.update(repository="gmodrasa7-rgb/project-intersection-public"))

if __name__=="__main__":
    unittest.main()
