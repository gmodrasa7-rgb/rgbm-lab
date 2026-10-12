"""Regression tests for registry drift checker; run python -m unittest discover -s tools/research_architecture."""
import json
import subprocess
import tempfile
import unittest
from pathlib import Path
from build_index import audit, registry_paths

class RegistryTests(unittest.TestCase):
    def test_registry_paths(self):
        self.assertEqual(registry_paths({"entries": [{"path": "b"}, {"path": "a"}]}), ["a", "b"])
        with self.assertRaises(ValueError):
            registry_paths({"entries": [{"path": "a"}, {"path": "a"}]})
        with self.assertRaises(ValueError):
            registry_paths({"entries": [{}]})

    def test_provenance_and_classification_gates(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            subprocess.run(["git", "init", "-q", str(root)], check=True)
            (root / "a.txt").write_text("evidence")
            subprocess.run(["git", "-C", str(root), "add", "a.txt"], check=True)
            registry = root / "registry.json"
            entry = {"path": "a.txt", "primary_class": "EVIDENCE_TESTS",
                     "snapshot_relation": "post_source_commit_provisional"}
            registry.write_text(json.dumps({"entries": [entry], "class_order": ["EVIDENCE_TESTS"]}))
            report = audit(root, registry)
            self.assertEqual(report["integrity_status"], "PASS")
            self.assertEqual(report["provisional_metadata_paths"], ["a.txt"])
            entry["primary_class"] = "UNKNOWN_CLASS"
            registry.write_text(json.dumps({"entries": [entry], "class_order": ["EVIDENCE_TESTS"]}))
            report = audit(root, registry)
            self.assertEqual(report["integrity_status"], "FAIL")
            self.assertEqual(report["invalid_class_paths"], ["a.txt"])

    def test_audit_detects_new_tracked_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            subprocess.run(["git", "init", "-q", str(root)], check=True)
            (root / "a.txt").write_text("test")
            subprocess.run(["git", "-C", str(root), "add", "a.txt"], check=True)
            registry = root / "registry.json"
            registry.write_text(json.dumps({"entries": [{"path": "a.txt"}], "source_commit": "fixture"}))
            self.assertEqual(audit(root, registry)["new_or_unregistered"], [])
            (root / "b.txt").write_text("new")
            subprocess.run(["git", "-C", str(root), "add", "b.txt"], check=True)
            self.assertEqual(audit(root, registry)["new_or_unregistered"], ["b.txt"])
            registry.write_text(json.dumps({"entries": [{"path": "a.txt"}, {"path": "b.txt"}, {"path": "gone.txt"}]}))
            self.assertEqual(audit(root, registry)["registered_but_untracked"], ["gone.txt"])
            self.assertEqual(audit(root, registry)["new_or_unregistered"], [])

    def test_derived_index_parity_gate(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            subprocess.run(["git", "init", "-q", str(root)], check=True)
            (root / "a.txt").write_text("x", encoding="utf-8")
            subprocess.run(["git", "-C", str(root), "add", "a.txt"], check=True)
            registry = root / "registry.json"
            registry.write_text(json.dumps({"entries": [{"path": "a.txt",
                "primary_class": "EVIDENCE_TESTS"}], "class_order": ["EVIDENCE_TESTS"]}))
            d = root / "docs/index"
            d.mkdir(parents=True)
            full = d / "FULL_PATH_INDEX_v0_1_KO.md"
            role = d / "REPOSITORY_ROLE_INDEX_v0_3_KO.md"
            full.write_text("# full\\n- `a.txt`\\n", encoding="utf-8")
            role.write_text("# role\\n- `a.txt`\\n", encoding="utf-8")
            self.assertEqual(audit(root, registry, check_indexes=True)["integrity_status"], "PASS")
            role.write_text("# empty role\\n", encoding="utf-8")
            self.assertEqual(audit(root, registry, check_indexes=True)["integrity_status"], "FAIL")
            role.write_text("# role\\n- `a.txt`\\n- `a.txt`\\n", encoding="utf-8")
            self.assertEqual(audit(root, registry, check_indexes=True)["index_checks"]["role"]["duplicates"], ["a.txt"])
            role.write_text("# role\\n- `a.txt`\\n", encoding="utf-8")
            full.unlink()
            self.assertEqual(audit(root, registry, check_indexes=True)["index_checks"]["full_path"]["error"], "MISSING_INDEX")

if __name__ == "__main__":
    unittest.main()
