"""Regression tests for registry drift checker; run python -m unittest discover -s tools/research_architecture."""
import json
import subprocess
import tempfile
import sqlite3
import unittest
from pathlib import Path
from build_index import (audit, registry_paths, sync_retrieval, retrieval_status,
                         retrieval_find, retrieval_impact, retrieval_delta, retrieval_read,
                         retrieval_related_id, retrieval_discover, retrieval_bridge,
                         anchor_system_info, retrieval_audit_index, retrieval_context_pack)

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
            full.write_text("# full\n- `a.txt`\n", encoding="utf-8")
            role.write_text("# role\n- `a.txt`\n", encoding="utf-8")
            self.assertEqual(audit(root, registry, check_indexes=True)["integrity_status"], "PASS")
            role.write_text("# empty role\n", encoding="utf-8")
            self.assertEqual(audit(root, registry, check_indexes=True)["integrity_status"], "FAIL")
            role.write_text("# role\n- `a.txt`\n- `a.txt`\n", encoding="utf-8")
            self.assertEqual(audit(root, registry, check_indexes=True)["index_checks"]["role"]["duplicates"], ["a.txt"])
            role.write_text("# role\n- `a.txt`\n", encoding="utf-8")
            full.unlink()
            self.assertEqual(audit(root, registry, check_indexes=True)["index_checks"]["full_path"]["error"], "MISSING_INDEX")



class IncrementalRetrievalTests(unittest.TestCase):
    """All fixtures are synthetic committed Git repos; no human/private data logged."""

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        subprocess.run(["git", "init", "-q", str(self.root)], check=True)
        subprocess.run(["git", "-C", str(self.root), "config", "user.name", "PI fixture"], check=True)
        subprocess.run(["git", "-C", str(self.root), "config", "user.email", "fixture@invalid.example"], check=True)
        self.db = self.root / ".git" / "test_pi_index.sqlite3"

    def commit(self, message="fixture"):
        subprocess.run(["git", "-C", str(self.root), "add", "-A"], check=True)
        subprocess.run(["git", "-C", str(self.root), "commit", "-q", "-m", message], check=True)

    def write(self, filename, body):
        p = self.root / filename
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(body, encoding="utf-8")

    def sync(self):
        return sync_retrieval(self.root, db_path=self.db)

    def test_new_index_search_korean_and_exact_line(self):
        self.write("research/A_KO.md", "가설\n강한 반례는 삭제하면 안 된다.\n")
        self.commit()
        s = self.sync()
        self.assertEqual(s["status"], "INDEXED_CURRENT_HEAD")
        self.assertEqual(s["changed"], 1)
        result = retrieval_find(self.root, "강한 반례", db_path=self.db)
        self.assertEqual(result["matches"][0]["path"], "research/A_KO.md")
        self.assertEqual(result["matches"][0]["line_start"], 1)
        self.assertEqual(retrieval_status(self.root, self.db)["status"], "CURRENT_HEAD")

    def test_second_run_reuses_unchanged_and_detects_same_path_edit(self):
        self.write("research/A.md", "과거 성공=검증 완료 아님")
        self.commit("first")
        first = self.sync()
        second = self.sync()
        self.assertEqual(second["changed"], 0)
        self.assertEqual(second["unchanged"], 1)
        self.assertEqual(first["source_head"], second["source_head"])
        self.write("research/A.md", "새 반례로 가설 보류")
        self.commit("modified")
        self.assertEqual(retrieval_status(self.root, self.db)["status"], "STALE")
        with self.assertRaisesRegex(ValueError, "not current"):
            retrieval_find(self.root, "성공", db_path=self.db)
        updated = self.sync()
        self.assertEqual(updated["changed"], 1)
        self.assertEqual(retrieval_find(self.root, "새 반례", db_path=self.db)["returned"], 1)
        self.assertEqual(retrieval_find(self.root, "과거 성공", db_path=self.db)["returned"], 0)

    def test_uncommitted_worktree_is_not_indexed(self):
        self.write("a.md", "현재 정본 내용")
        self.commit()
        self.sync()
        self.write("a.md", "미커밋 기밀 문장")
        self.assertEqual(retrieval_find(self.root, "기밀", db_path=self.db)["returned"], 0)
        self.assertEqual(retrieval_status(self.root, self.db)["status"], "CURRENT_HEAD")

    def test_delete_and_rename_do_not_leave_stale_passage(self):
        self.write("old.md", "오래된 결론")
        self.commit()
        self.sync()
        subprocess.run(["git", "-C", str(self.root), "mv", "old.md", "new.md"], check=True)
        self.commit("rename")
        report = self.sync()
        self.assertEqual(report["deleted"], 1)
        self.assertEqual(report["changed"], 1)
        paths = [r["path"] for r in retrieval_find(
            self.root, "오래된 결론", db_path=self.db)["matches"]]
        self.assertEqual(paths, ["new.md"])

    def test_explicit_dependency_impact_and_external_links(self):
        self.write("sources/claim.md", "원시 근거")
        self.write("studies/B.md", "근거 [source](../sources/claim.md) 참고")
        self.write("summary/C.md", "이 보고서는 [B](../studies/B.md) 참조")
        self.write("other.md", "외부 [reference](https://example.com/sources/claim.md)")
        self.commit()
        self.sync()
        r = retrieval_impact(self.root, "sources/claim.md", db_path=self.db)
        self.assertEqual(r["potentially_affected_paths"], ["studies/B.md", "summary/C.md"])
        self.assertFalse(r["truncated"])
        self.assertTrue(r["implicit_semantic_dependencies_not_covered"])

    def test_skipped_binary_and_limit_reported(self):
        self.write("big.md", "중대한 기밀" * 100)
        (self.root / "image.png").write_bytes(b"\x89PNG\r\n")
        self.commit()
        s = sync_retrieval(self.root, db_path=self.db, max_text_bytes=12)
        self.assertEqual(s["skipped_large_or_binary"], 1)
        self.assertEqual(s["skipped_unsupported"], 1)
        self.assertEqual(s["total_regular_blobs"], 2)
        self.assertEqual(retrieval_find(self.root, "중대한", db_path=self.db)["returned"], 0)

    def test_cache_is_outside_git_tracked_research_tree(self):
        self.write("a.md", "일반 자료")
        self.commit()
        self.sync()
        tracked = subprocess.run(["git", "-C", str(self.root), "ls-files"],
                                 check=True, stdout=subprocess.PIPE, text=True).stdout
        self.assertEqual(tracked.strip(), "a.md")
        self.assertTrue(self.db.is_file())
        self.assertTrue(str(self.db).startswith(str(self.root / ".git")))

    def test_unknown_search_not_claimed_complete(self):
        self.write("a.md", "관측된 문장")
        self.commit()
        self.sync()
        result = retrieval_find(self.root, "없는 중요한 반례", db_path=self.db)
        self.assertEqual(result["returned"], 0)
        self.assertTrue(result["no_match_does_not_prove_absence"])

    def test_no_index_status(self):
        self.write("a.md", "text")
        self.commit()
        self.assertEqual(retrieval_status(self.root, self.db)["status"], "NO_INDEX")

    def test_non_text_change_updates_watermark_without_rereading_text(self):
        self.write("a.md", "초기 가설")
        self.commit()
        self.sync()
        (self.root / "b.bin").write_bytes(b"\x00data")
        self.commit()
        stats = self.sync()
        self.assertEqual(stats["changed"], 1)
        self.assertEqual(stats["unchanged"], 1)
        self.assertEqual(retrieval_status(self.root, self.db)["status"], "CURRENT_HEAD")



class IncrementalDeltaTests(IncrementalRetrievalTests):
    """Reuses synthetic Git fixtures to ensure change detection is not a status guess."""

    def test_delta_cites_exact_oids_and_inbound_references(self):
        self.write("evidence/A.md", "결과 A, 반례 포함")
        self.write("docs/B.md", "참조: [evidence](../evidence/A.md)")
        self.commit()
        self.sync()
        self.write("evidence/A.md", "새로운 결과 A")
        self.commit()
        diff = retrieval_delta(self.root, self.db)
        self.assertEqual(diff["status"], "STALE")
        self.assertEqual(diff["modified"], 1)
        self.assertEqual(diff["changes"][0]["path"], "evidence/A.md")
        self.assertEqual(diff["changes"][0]["explicit_inbound_candidates"], ["docs/B.md"])
        self.assertIn("반례", diff["risk_term_loss_review"][0]["previously_present_now_missing"])
        self.assertIsNotNone(diff["changes"][0]["old_oid"])
        self.assertIsNotNone(diff["changes"][0]["new_oid"])
        self.sync()
        fresh = retrieval_delta(self.root, self.db)
        self.assertEqual(fresh["status"], "CURRENT_HEAD")
        self.assertEqual(fresh["modified"], 0)

    def test_source_read_is_head_anchored_even_when_worktree_changed(self):
        self.write("research/source.md", "가설\n반례\n미검증\n")
        self.commit()
        self.write("research/source.md", "미커밋 다른 내용\n")
        result = retrieval_read(self.root, "research/source.md", start=2, end=3)
        self.assertEqual(result["body"], "반례\n미검증")
        self.assertEqual(result["line_start"], 2)
        self.assertEqual(result["line_end"], 3)
        self.assertTrue(result["uncommitted_changes_excluded"])
        with self.assertRaises(ValueError):
            retrieval_read(self.root, "research/source.md", start=1, end=150)
        with self.assertRaises(FileNotFoundError):
            retrieval_read(self.root, "../not-in-git.md")


    def test_sync_retains_deleted_warning_after_watermark(self):
        self.write("negative.md", "HOLD: 중요한 반례가 발견됐다.")
        self.commit("negative result")
        self.sync()
        self.write("negative.md", "확인되지 않은 긍정 결론")
        self.commit("silent removal")
        updated = self.sync()
        flags = updated["risk_term_loss_review"]
        self.assertTrue(flags)
        self.assertIn("hold", flags[0]["previously_present_now_missing"])
        self.assertIn("반례", flags[0]["previously_present_now_missing"])
        s = retrieval_status(self.root, self.db)
        self.assertEqual(s["status"], "CURRENT_HEAD")
        self.assertEqual(s["unreviewed_risk_candidates"], flags)
        # An unchanged sync may not quietly clear the previously detected warning.
        self.sync()
        self.assertEqual(retrieval_status(self.root, self.db)["unreviewed_risk_candidates"], flags)

    def test_sync_tracks_deleted_negative_evidence(self):
        self.write("failure.md", "실패 사례 기록")
        self.commit("source")
        self.sync()
        subprocess.run(["git", "-C", str(self.root), "rm", "failure.md"],
                       check=True, stdout=subprocess.PIPE)
        self.commit("file deleted")
        flags = self.sync()["risk_term_loss_review"]
        self.assertEqual(flags[0]["cause"], "COMMITTED_FILE_DELETED")
        self.assertIn("실패", flags[0]["previously_present"])

    def test_deleted_document_preserves_old_inbound_impact_alert(self):
        self.write("a.md", "HOLD old warning")
        self.write("b.md", "[a](a.md)")
        self.commit()
        self.sync()
        subprocess.run(["git", "-C", str(self.root), "rm", "a.md"],
                       stdout=subprocess.PIPE, check=True)
        self.commit()
        d = retrieval_delta(self.root, self.db)
        self.assertEqual(d["deleted"], 1)
        self.assertEqual(d["changes"][0]["explicit_inbound_candidates"], ["b.md"])
        self.sync()
        self.assertEqual(retrieval_find(self.root, "HOLD", db_path=self.db)["returned"], 0)



class ReferenceCandidateTests(IncrementalRetrievalTests):
    """Synthetic tests: ID mention is a possible connection, never inferred proof."""

    def test_exact_shared_claim_id_and_no_prefix_collisions(self):
        self.write("theory/claim.md", "CL-001 최초 가설")
        self.write("review/negative.md", "CL-001 강한 반례 (HOLD)")
        self.write("review/other.md", "CL-0012 는 다른 문자열")
        self.commit()
        self.sync()
        result = retrieval_related_id(self.root, "CL-001", self.db)
        self.assertEqual(result["matching_count"], 2)
        self.assertEqual([x["path"] for x in result["matching_spans"]],
                         ["review/negative.md", "theory/claim.md"])
        self.assertTrue(result["unlinked_semantic_dependencies_not_covered"])
        with self.assertRaises(ValueError):
            retrieval_related_id(self.root, "../../credentials", self.db)

    def test_claim_id_removed_or_renamed_reindexed_without_ghost(self):
        self.write("a.md", "RQ-007, F-R001 가설")
        self.write("b.md", "RQ-007 연결된 보조 자료")
        self.commit()
        self.sync()
        self.assertEqual(retrieval_related_id(self.root, "RQ-007", self.db)["matching_count"], 2)
        self.write("b.md", "RQ-008 별도 가설")
        self.commit()
        with self.assertRaises(ValueError):
            retrieval_related_id(self.root, "RQ-007", self.db)
        updated = self.sync()
        self.assertEqual(updated["changed"], 1)
        self.assertEqual(retrieval_related_id(self.root, "RQ-007", self.db)["matching_count"], 1)
        self.assertEqual(retrieval_related_id(self.root, "RQ-008", self.db)["matching_count"], 1)

    def test_upgraded_cache_forces_one_time_reference_backfill(self):
        self.write("source.md", "CL-123 기존 자료")
        self.commit()
        self.sync()
        with sqlite3.connect(self.db) as db:
            db.execute("DELETE FROM id_mentions")
            db.execute("DELETE FROM meta WHERE key='ref_index_format'")
        self.assertEqual(retrieval_status(self.root, self.db)["status"], "STALE")
        updated = self.sync()
        self.assertTrue(updated["reference_backfill_required"])
        self.assertEqual(updated["changed"], 1)
        self.assertEqual(retrieval_related_id(self.root, "CL-123", self.db)["matching_count"], 1)
        self.assertFalse(self.sync()["reference_backfill_required"])

    def test_delta_identifies_shared_id_without_explicit_markdown_link(self):
        self.write("theory/A.md", "CL-007 기존 가설")
        self.write("review/B.md", "CL-007 관련 독립적인 반례")
        self.write("review/C.md", "CL-008 다른 주장")
        self.commit("source")
        self.sync()
        self.write("theory/A.md", "CL-007 현재 조건에서 보류")
        self.commit("modified")
        d = retrieval_delta(self.root, self.db)
        item = next(x for x in d["changes"] if x["path"] == "theory/A.md")
        self.assertEqual(item["shared_id_candidate_paths"], ["review/B.md"])
        self.assertEqual(item["explicit_inbound_candidates"], [])
        self.assertEqual(d["semantic_impact_completeness"], "UNKNOWN")

    def test_limit_and_ids_preserve_multispan_ambiguity(self):
        self.write("a.md", "E007 가설\nE007 반론\nE007 결론")
        self.commit()
        self.sync()
        a = retrieval_related_id(self.root, "E007", self.db, limit=2)
        self.assertEqual(a["matching_count"], 3)
        self.assertEqual(len(a["matching_spans"]), 2)
        self.assertTrue(a["truncated"])



class EvidenceRecallCandidateTests(IncrementalRetrievalTests):
    """Tiny synthetic failure-injection suite, not proof of general semantic recall."""

    def test_lexical_overlap_recovers_without_exact_query_phrase(self):
        self.write("theory/coexistence.md", "협력 조건과 자발성의 측정이 필요하다.")
        self.write("research/study.md", "사회 연구를 통해 비교 평가한다.")
        self.write("reviews/negative.md", "반례 발견 후 HOLD, 추가 연구는 미검증.")
        self.commit("corpus")
        self.sync()
        exact = retrieval_find(self.root, "협력 연구", db_path=self.db)
        self.assertEqual(exact["returned"], 0)
        new = retrieval_discover(self.root, "협력 연구", db_path=self.db)
        self.assertIn("theory/coexistence.md", [r["path"] for r in new["matches"]])
        self.assertEqual(new["status"], "LEXICAL_CANDIDATES_NOT_SEMANTIC_COMPLETENESS")
        self.assertTrue(new["implicit_unrelated_vocabulary_may_be_missed"])
        self.assertTrue(new["no_match_does_not_prove_absence"])

    def test_korean_particle_prefix_does_not_erase_critical_counterexample(self):
        self.write("negative.md", "중대한 반례가 발견되면 평가를 보류한다.")
        self.commit()
        self.sync()
        self.assertEqual(retrieval_find(self.root, "반례 평가", db_path=self.db)["returned"], 0)
        result = retrieval_discover(self.root, "반례 평가", db_path=self.db)
        self.assertIn("negative.md", [r["path"] for r in result["matches"]])
        self.assertEqual(result["korean_suffix_handling"],
                         "FTS_PREFIX_HEURISTIC_NOT_MORPHOLOGICAL_ANALYSIS")

    def test_counterevidence_lane_is_separate_and_not_promotion(self):
        self.write("a.md", "실험 검증 결과는 근거 보강 후보")
        self.write("b.md", "반례: 실험 근거와 검증 결과 충돌 HOLD")
        self.commit()
        self.sync()
        x = retrieval_discover(self.root, "실험 검증", limit=1, db_path=self.db)
        self.assertEqual(x["returned"], 1)
        self.assertTrue(x["counterevidence_review_candidates"])
        self.assertIn("반례", x["counterevidence_review_candidates"][0]["excerpt"])
        self.assertNotIn("VERIFIED_CAUSAL", x["status"])
        self.assertEqual(x["external_independent_validation"], "NOT_PERFORMED")

    def test_stale_index_refuses_discovery_and_no_match_is_not_absence(self):
        self.write("a.md", "근거 확보")
        self.commit()
        self.sync()
        self.write("a.md", "새 반론 추가")
        self.commit("new change")
        with self.assertRaisesRegex(ValueError, "not current"):
            retrieval_discover(self.root, "반론", db_path=self.db)
        self.sync()
        r = retrieval_discover(self.root, "완전히 다른 질문", db_path=self.db)
        self.assertEqual(r["returned"], 0)
        self.assertTrue(r["no_match_does_not_prove_absence"])

    def test_synthetic_gold_recall_and_precision_are_not_conflated(self):
        self.write("evidence/gold_a.md", "권력 비대칭은 연구가 필요한 가설이다.")
        self.write("evidence/gold_b.md", "중대한 반례가 발견되면 평가를 보류한다.")
        self.write("evidence/distractor.md", "재무 거래 기록 일반 사항")
        self.commit()
        self.sync()
        suite = [
            ("권력 연구", "evidence/gold_a.md"),
            ("반례 평가", "evidence/gold_b.md"),
            ("재무 거래", "evidence/distractor.md"),
        ]
        exact_hits, candidate_hits = 0, 0
        for query, gold in suite:
            old = retrieval_find(self.root, query, limit=10, db_path=self.db)
            new = retrieval_discover(self.root, query, limit=10, db_path=self.db)
            exact_hits += any(r["path"] == gold for r in old["matches"])
            candidate_hits += any(r["path"] == gold for r in new["matches"])
        self.assertEqual(exact_hits, 1)
        self.assertEqual(candidate_hits, 3)
        # Only this constructed 3-query fixture; no claim of broad effectiveness.

    def test_no_lexical_overlap_is_still_unknown(self):
        self.write("source.md", "기존 방식은 조건 변화에 따라 폐기될 수 있다")
        self.commit()
        self.sync()
        result = retrieval_discover(self.root, "지반 붕괴 지름길", db_path=self.db)
        self.assertEqual(result["returned"], 0)
        self.assertTrue(result["implicit_unrelated_vocabulary_may_be_missed"])

    def test_same_head_but_tampered_cache_oid_blocks_retrieval(self):
        self.write("source.md", "반례 관련 근거")
        self.commit()
        self.sync()
        with sqlite3.connect(self.db) as db:
            db.execute("UPDATE documents SET oid='0000000' WHERE path='source.md'")
        stale = retrieval_status(self.root, self.db)
        self.assertEqual(stale["status"], "STALE")
        self.assertFalse(stale["oid_parity"])
        with self.assertRaisesRegex(ValueError, "not current"):
            retrieval_discover(self.root, "반례 근거", db_path=self.db)

    def test_same_head_but_deleted_fts_entry_blocks_retrieval(self):
        self.write("source.md", "주요 반례 근거")
        self.commit()
        self.sync()
        with sqlite3.connect(self.db) as db:
            db.execute("DELETE FROM passages_fts")
        stale = retrieval_status(self.root, self.db)
        self.assertEqual(stale["status"], "STALE")
        self.assertFalse(stale["fts_row_parity"])
        repaired = self.sync()
        self.assertTrue(repaired["integrity_rebuild_required"])
        self.assertEqual(retrieval_status(self.root, self.db)["status"], "CURRENT_HEAD")
        self.assertTrue(retrieval_discover(
            self.root, "반례 근거", db_path=self.db)["matches"])

    def test_special_characters_are_query_data_not_sql_or_fts_syntax(self):
        self.write("notes.md", "연구 결과를 기록한다")
        self.commit()
        self.sync()
        x = retrieval_discover(self.root, "연구' OR 1=1 -- 결과", db_path=self.db)
        self.assertIn("source_head", x)
        self.assertTrue(x["no_match_does_not_prove_absence"])



class AuditedConceptBridgeTests(IncrementalRetrievalTests):
    """Constructed gold labels, not a corpus-wide recall estimate."""

    def test_cross_language_without_shared_words_or_claim_ids(self):
        self.write("rights/primary.md", "right to exit must remain practical")
        self.write("noise/other.md", "entry payment schedule")
        self.commit("minimal documents")
        self.sync()
        old = retrieval_discover(self.root, "이탈권", db_path=self.db)
        self.assertEqual(old["returned"], 0)
        result = retrieval_bridge(self.root, "이탈권", db_path=self.db)
        self.assertEqual(result["lexical_baseline"]["returned"], 0)
        self.assertEqual([m["path"] for m in result["bridged_candidates"]],
                         ["rights/primary.md"])
        self.assertEqual(result["matched_concepts"], ["PI-EXIT-CHOICE"])
        self.assertEqual(result["bridged_candidates"][0]["bridge_matches"][0]["mapping_type"],
                         "CLOSE_TOPIC_LABEL")
        self.assertEqual(result["status"],
                         "CANDIDATE_BRIDGE_NOT_OPEN_DOMAIN_SEMANTIC_PROOF")
        self.assertTrue(result["unmapped_implicit_relations_still_unknown"])

    def test_contradiction_warning_candidates_not_truth_decisions(self):
        self.write("claim.md", "counterexample NOT verified; evidence remains HOLD")
        self.write("other.md", "revenue grew this year")
        self.commit()
        self.sync()
        r = retrieval_bridge(self.root, "반례", db_path=self.db)
        self.assertIn("claim.md", [x["path"] for x in r["bridged_candidates"]])
        self.assertIn("claim.md", [x["path"] for x in
                                   r["bridge_caution_review_candidates"]])
        self.assertTrue(r["no_auto_contradiction_decision"])
        self.assertTrue(r["no_claim_of_independent_evidence"])

    def test_pool_limit_exposes_unseen_candidates(self):
        for number in range(5):
            self.write(f"candidate_{number}.md", "right to exit is debated")
        self.commit()
        self.sync()
        result = retrieval_bridge(self.root, "이탈권", limit=2, db_path=self.db)
        self.assertTrue(result["candidate_pool_truncated"])
        self.assertTrue(result["possibly_more_than_displayed"])
        self.assertEqual(len(result["bridged_candidates"]), 2)

    def test_hidden_warning_after_750_character_excerpt_is_flagged(self):
        self.write("case.md", "right to exit " + ("neutral " * 120) +
                   " counterexample HOLD: needs correction")
        self.commit()
        self.sync()
        result = retrieval_bridge(self.root, "이탈권", db_path=self.db)
        hit = result["bridged_candidates"][0]
        self.assertTrue(hit["excerpt_truncated"])
        self.assertNotIn("counterexample", hit["excerpt"])
        self.assertIn("counterexample", hit["caution_markers"])
        self.assertIn("case.md", [
            item["path"] for item in result["bridge_caution_review_candidates"]])

    def test_unmapped_word_has_no_undocumented_expansion(self):
        self.write("result.md", "opaque historical knowledge")
        self.commit()
        self.sync()
        r = retrieval_bridge(self.root, "뻐꾸기", db_path=self.db)
        self.assertEqual(r["bridged_candidates"], [])
        self.assertTrue(r["no_matching_concept"])

    def test_other_concept_does_not_pollute_expansion(self):
        self.write("power.md", "power asymmetry occurs under concentrated authority")
        self.write("cost.md", "cost externalization is a measurable burden")
        self.commit()
        self.sync()
        r = retrieval_bridge(self.root, "비용 전가", db_path=self.db)
        self.assertEqual([x["path"] for x in r["bridged_candidates"]], ["cost.md"])
        self.assertEqual(r["matched_concepts"], ["PI-COST-EXTERNALIZATION"])

    def test_stale_index_and_invalid_limits_fail_closed(self):
        self.write("source.md", "partial observability is a limitation")
        self.commit()
        self.sync()
        self.write("source.md", "limited observability changed")
        self.commit("change")
        with self.assertRaisesRegex(ValueError, "not current"):
            retrieval_bridge(self.root, "불완전 관측", db_path=self.db)
        self.sync()
        with self.assertRaises(ValueError):
            retrieval_bridge(self.root, "불완전 관측", limit=0, db_path=self.db)
        self.assertTrue(retrieval_bridge(
            self.root, "불완전 관측", db_path=self.db)["bridged_candidates"])

    def test_synthetic_three_queries_and_absent_distractor(self):
        self.write("case1.md", "right to exit was constrained")
        self.write("case2.md", "partial observability caused uncertainty")
        self.write("case3.md", "cost externalization affected participants")
        self.write("decoy.md", "neutral international scheduling")
        self.commit()
        self.sync()
        suite = [("이탈권", "case1.md"), ("불완전 관측", "case2.md"),
                 ("비용 전가", "case3.md")]
        baseline_hits = 0
        expanded_hits = 0
        for query, gold in suite:
            a = retrieval_discover(self.root, query, db_path=self.db)
            b = retrieval_bridge(self.root, query, db_path=self.db)
            baseline_hits += any(x["path"] == gold for x in a["matches"])
            expanded_hits += any(x["path"] == gold for x in
                                 b["lexical_baseline"]["matches"]+b["bridged_candidates"])
            self.assertNotIn("decoy.md", [x["path"] for x in b["bridged_candidates"]])
        self.assertEqual(baseline_hits, 0)
        self.assertEqual(expanded_hits, 3)
        # This measured fixture does not establish real PI-corpus improvement.



class AnchorSystemContractTests(unittest.TestCase):
    """Verifies the named contract without mistaking metadata for live health."""

    def test_identity_is_stable_and_distinct_from_research_mission(self):
        data = anchor_system_info()
        self.assertEqual(data["slug"], "PI-ANCHOR")
        self.assertEqual(data["contract_version"], "0.1")
        self.assertIn("Artifact Navigation", data["name"])
        self.assertEqual(data["canonical_research_goal"],
                         "Project Intersection; not redefined by this software label")
        self.assertTrue(data["no_zero_omissions_guarantee"])
        self.assertEqual(data["full_end_to_end_solution"], "NOT_COMPLETE")

    def test_capabilities_do_not_pretend_to_be_autonomous_truth_authority(self):
        statuses = {v["status"] for v in anchor_system_info()["capabilities"].values()}
        self.assertTrue(statuses.issubset({
            "EXISTING_INFRA", "IMPLEMENTED_TESTED",
            "NOT_IMPLEMENTED", "NOT_CLAIMED"}))
        c = anchor_system_info()["capabilities"]
        self.assertEqual(c["automatic_contradiction_adjudication"]["status"],
                         "NOT_IMPLEMENTED")
        self.assertEqual(c["cross_repository_index"]["status"], "NOT_IMPLEMENTED")
        self.assertEqual(c["automatic_source_mutation"]["status"], "NOT_IMPLEMENTED")
        self.assertEqual(c["persistent_cross_session_search"]["status"], "NOT_IMPLEMENTED")
        self.assertIn("independent", " ".join(anchor_system_info()["invariants"]))

    def test_contract_is_readable_without_existing_search_cache(self):
        data = anchor_system_info()
        self.assertTrue(data["spec_path"].endswith("RESEARCH_ARCHITECTURE_V1_KO.md"))
        self.assertEqual(data["live_health_from_this_response"],
                         "NOT_CHECKED_USE_INDEX_STATUS_AND_CI")

    def test_pia_upgrade_roadmap_is_planned_not_promoted(self):
        info = anchor_system_info()
        self.assertEqual(info["contract_version"], "0.1")
        self.assertEqual(info["call_name"], "Project Intersection Research Memory")
        self.assertEqual(info["call_name_ko"], "연구기억")
        self.assertEqual(info["legacy_call_name"], "PIA")
        self.assertEqual(info["legacy_call_name_ko"], "피아")
        self.assertEqual(info["public_naming_clearance"], "NOT_A_TRADEMARK_CLEARANCE")
        self.assertTrue(info["roadmap_targets_not_implemented"])
        plan = info["upgrade_roadmap"]
        self.assertEqual([p["phase"] for p in plan],
                         ["P0", "P1", "P2", "P3", "P4", "P5"])
        self.assertEqual([p["target"] for p in plan],
                         ["v0.1.x", "v0.2", "v0.3", "v0.4", "v0.5", "v1.0"])
        self.assertTrue(all(p["status"] == "PLANNED" for p in plan))
        self.assertTrue(all(p["gate"] and p["rollback"] for p in plan))
        self.assertIn("RESEARCH_ROADMAP_v0_2_EN_KO.md",
                      info["upgrade_roadmap_source"])

    def test_existing_system_contract_links_phase_versions(self):
        root = Path(__file__).resolve().parents[2]
        doc = (root / anchor_system_info()["spec_path"]).read_text(encoding="utf-8")
        self.assertIn("PIA v0.1 — Upgrade execution track", doc)
        self.assertIn("Original 1 — English", doc)
        self.assertIn("원본2 — 한국어", doc)
        for p in anchor_system_info()["upgrade_roadmap"]:
            self.assertIn(p["phase"], doc)
            self.assertIn(p["target"], doc)
        self.assertIn("계획 반영만으로 PIA 버전을 변경하지 않는다", doc)

    def test_icm_indcm_shorthands_have_unique_current_meanings(self):
        info = anchor_system_info()
        terms = info["terminology"]
        self.assertEqual(set(terms), {"ICM", "IndCM"})
        self.assertNotEqual(terms["ICM"]["english"], terms["IndCM"]["english"])
        self.assertEqual(terms["ICM"]["korean"], "최소 사심 교집합")
        self.assertEqual(terms["IndCM"]["korean"], "독립 존속 여력")
        self.assertEqual(terms["IndCM"]["former_shorthand"], "ICM")
        self.assertIn("AMBIGUOUS_UNTIL_SOURCE_REVIEW",
                      info["legacy_terminology_policy"])
        self.assertEqual(info["contract_version"], "0.1")

    def test_descriptive_external_terms_preserve_stable_git_machine_ids(self):
        info = anchor_system_info()
        self.assertEqual(info["slug"], "PI-ANCHOR")
        self.assertTrue(info["legacy_machine_identity_unchanged"])
        self.assertEqual(info["public_display_name_ko"], "교집합 연구기억")
        self.assertEqual(info["terminology"]["ICM"]["public_label"], "최소 사심 교집합")
        self.assertEqual(info["terminology"]["IndCM"]["public_label"], "독립 존속 여력")
        self.assertNotEqual(info["terminology"]["ICM"]["public_label"],
                            info["terminology"]["IndCM"]["public_label"])
        self.assertIn("NO_UNVERIFIED_BRAND_AFFILIATION", info["public_naming_policy"])

    def test_terminology_document_keeps_en_ko_parity_and_legacy_boundary(self):
        root = Path(__file__).resolve().parents[2]
        doc = (root / anchor_system_info()["spec_path"]).read_text(encoding="utf-8")
        assert "2026-10-13 ICM acronym collision correction" in doc
        # Scope the acronym audit to its own immutable historical section.
        # A subsequent unrelated bilingual research appendix must not break it.
        block = doc.split("## 2026-10-13 ICM acronym collision correction", 1)[1]
        block = block.split("\n## ", 1)[0]
        en = block.split("### Original 1 — English", 1)[1].split("### 원본2 — 한국어", 1)[0]
        ko = block.split("### 원본2 — 한국어", 1)[1]
        for item in ("ICM", "IndCM", "Minimal Self-Interest Intersection",
                     "Independent Continuance Margin"):
            self.assertIn(item, en)
            self.assertIn(item, ko)
        self.assertIn("AMBIGUOUS_UNTIL_SOURCE_REVIEW", en)
        self.assertIn("AMBIGUOUS_UNTIL_SOURCE_REVIEW", ko)

    def test_human_and_ai_navigation_point_to_same_existing_spec(self):
        root = Path(__file__).resolve().parents[2]
        spec = root / anchor_system_info()["spec_path"]
        start = root / "START_HERE_KO.md"
        semantic = root / "docs/index/MASTER_REPOSITORY_TOC_v1_KO.md"
        guide = root / "docs/index/WHERE_TO_EDIT_KO.md"
        for path in (spec, start, semantic, guide):
            self.assertTrue(path.is_file(), str(path))
            self.assertIn("PI-ANCHOR", path.read_text(encoding="utf-8"))
        self.assertIn("Original 1 — English", spec.read_text(encoding="utf-8"))
        self.assertIn("원본2 — 한국어", spec.read_text(encoding="utf-8"))



class PIAIndexIntegrityResearchTests(IncrementalRetrievalTests):
    """Synthetic failure cases; source strings are not logged as real evidence."""

    def test_healthy_cache_passes_explicit_ft5_audit(self):
        self.write("research/a.md", "중대한 반례 및 관련 출처")
        self.commit("healthy")
        self.sync()
        z = retrieval_audit_index(self.root, self.db)
        self.assertEqual(z["status"], "AUDIT_PASS")
        self.assertEqual(z["cache_head_status"], "CURRENT_HEAD")
        self.assertEqual(z["fts5_check_status"], "PASS")
        self.assertGreater(z["passage_pairs_checked"], 0)
        self.assertEqual(z["source_blob_full_content_coverage"], "NOT_PROVEN")
        self.assertFalse(z["private_source_text_emitted"])

    def test_equal_row_count_with_altered_search_text_is_detected(self):
        self.write("research/a.md", "중대한 반례 사례")
        self.commit()
        self.sync()
        with sqlite3.connect(self.db) as db:
            # Keep FTS rowcount and HEAD unchanged but alter search content.
            db.execute("UPDATE passages_fts SET body='다른 문자열' WHERE path='research/a.md'")
        # Current cheap watermark check deliberately doesn't scan all FTS text.
        self.assertEqual(retrieval_status(self.root, self.db)["status"], "CURRENT_HEAD")
        audit = retrieval_audit_index(self.root, self.db)
        self.assertEqual(audit["status"], "AUDIT_FAIL")
        self.assertIn("FTS5_PASSAGE_CONTENT_MISMATCH", audit["failure_codes"])

    def test_stale_cache_is_not_approved_by_deep_cache_check(self):
        self.write("a.md", "기존 내용")
        self.commit()
        self.sync()
        self.write("a.md", "새로운 내용")
        self.commit()
        z = retrieval_audit_index(self.root, self.db)
        self.assertEqual(z["status"], "AUDIT_FAIL")
        self.assertEqual(z["cache_head_status"], "STALE")

    def test_no_index_is_unknown_not_pass(self):
        self.write("a.md", "아직 색인되지 않음")
        self.commit()
        z = retrieval_audit_index(self.root, self.db)
        self.assertEqual(z["status"], "NO_INDEX")
        self.assertEqual(z["cache_integrity"], "NOT_CHECKED")



class PIALayeredContextMemoryTests(IncrementalRetrievalTests):
    """Bounded source-memory fixtures. No claim of higher model IQ."""

    def test_context_budget_source_identity_and_counterexample_reservation(self):
        self.write("a/positive.md", "이탈권 연구에서는 자발적 협력을 논의한다.")
        self.write("z/negative.md", "반례: 이탈권 보장 실패. HOLD: 미검증으로 보류.")
        self.commit()
        self.sync()
        packed = retrieval_context_pack(self.root, "이탈권", budget_chars=1800,
                                        db_path=self.db)
        self.assertLessEqual(packed["context_chars_used"], 1800)
        self.assertEqual(packed["status"],
                         "BOUNDED_SOURCE_ANCHORED_CONTEXT_NOT_COGNITIVE_UPGRADE")
        self.assertEqual(packed["source_head"], subprocess.check_output(
            ["git", "-C", str(self.root), "rev-parse", "HEAD"]).decode().strip())
        self.assertIn("z/negative.md", packed["context_text"])
        self.assertTrue(packed["hot_spans"][0]["warning_candidate"])
        self.assertGreaterEqual(packed["warning_candidates_loaded"], 1)
        self.assertFalse(packed["model_weights_or_KV_cache_modified"])

    def test_korean_query_english_evidence_is_linked_with_provenance(self):
        self.write("english.md", "A person needs a right to exit the control relationship.")
        self.commit()
        self.sync()
        packet = retrieval_context_pack(self.root, "이탈권", budget_chars=2000,
                                        db_path=self.db)
        self.assertIn("english.md", packet["context_text"])
        self.assertIn("CONTROLLED_CONCEPT", packet["context_text"])
        self.assertEqual(packet["all_implicit_relevant_sources_found"], "UNKNOWN")

    def test_uncommitted_edit_does_not_enter_context_packet(self):
        self.write("note.md", "관측된 연구 결과")
        self.commit()
        self.sync()
        self.write("note.md", "기밀 미커밋 메모")
        packet = retrieval_context_pack(self.root, "관측된", db_path=self.db)
        self.assertIn("관측된", packet["context_text"])
        self.assertNotIn("기밀 미커밋", packet["context_text"])

    def test_stale_head_refuses_to_construct_context(self):
        self.write("note.md", "반례 저장")
        self.commit()
        self.sync()
        self.write("note.md", "반례 새로운 수정")
        self.commit("change")
        with self.assertRaisesRegex(ValueError, "not current"):
            retrieval_context_pack(self.root, "반례", db_path=self.db)

    def test_truncated_context_reports_unloaded_candidates(self):
        for n in range(24):
            self.write(f"cases/case{n:02d}.md",
                       "불완전 관측 조건 연구 " + ("자원 비교 " * 160))
        self.commit()
        self.sync()
        packet = retrieval_context_pack(self.root, "불완전 관측",
                                        budget_chars=1000, db_path=self.db)
        self.assertLessEqual(packet["context_chars_used"], 1000)
        self.assertGreater(packet["candidate_spans_observed"], len(packet["hot_spans"]))
        self.assertGreater(packet["candidate_spans_omitted_from_text"], 0)
        self.assertTrue(packet["bounded_excerpt_truncation_possible"] or not packet["hot_spans"])


    def test_long_passage_late_hold_is_promoted_before_unwarned_candidates(self):
        for i in range(8):
            self.write(f"a/evidence_{i}.md", "협력 가설은 유리하다는 예비 설명")
        self.write("z/hidden_counterexample.md",
                   "협력 가설에 관한 조사 " + ("중립적인 조건 기록 " * 125)
                   + " HOLD: 핵심 반례가 뒤쪽에서 발견됨")
        self.commit("source")
        self.sync()
        packet = retrieval_context_pack(self.root, "협력", budget_chars=2200,
                                        db_path=self.db)
        self.assertTrue(packet["hot_spans"])
        self.assertIn("z/hidden_counterexample.md",
                      packet["hot_spans"][0]["source"])
        self.assertTrue(packet["hot_spans"][0]["warning_excerpt_anchored"])
        self.assertIn("HOLD", packet["context_text"])
        self.assertGreaterEqual(packet["warning_candidates_loaded"], 1)

    def test_context_late_warning_remains_source_candidate_not_verified_fact(self):
        self.write("source.md", "연구 신호 " + ("경계 없음 " * 100)
                   + " 미검증: 반례 후보를 점검해야 한다")
        self.commit("source")
        self.sync()
        packet = retrieval_context_pack(self.root, "연구 신호",
                                        budget_chars=1600, db_path=self.db)
        self.assertIn("미검증", packet["context_text"])
        self.assertTrue(packet["hot_spans"][0]["warning_candidate"])
        self.assertTrue(packet["hot_spans"][0]["warning_excerpt_anchored"])
        self.assertIn("CANDIDATE_NOT_VALIDATED", packet["context_text"])
        self.assertEqual(packet["independent_relevance_validation"],
                         "NOT_PERFORMED")


    def test_source_memory_verifies_original_git_bytes_and_reuses_one_blob(self):
        self.write("evidence.md", "관측 근거\n" * 31)
        self.commit()
        self.sync()
        result = retrieval_context_pack(self.root, "관측", budget_chars=1900,
                                        db_path=self.db)
        self.assertEqual(result["source_validation"], "PINNED_HEAD_BLOB_LINE_BYTES")
        self.assertEqual(result["source_validation_scope"],
                         "OBSERVED_RANKED_CANDIDATES_ONLY")
        self.assertEqual(result["index_full_audit"], "NOT_PERFORMED_USE_AUDIT_INDEX")
        self.assertGreaterEqual(result["source_validated_candidates"], 2)
        self.assertEqual(result["source_blobs_read"], 1)
        self.assertEqual(result["unobserved_source_coverage"], "UNKNOWN")

    def test_sqlite_tampered_passage_rejected_even_with_current_head(self):
        self.write("source.md", "반례를 보존해야 한다.")
        self.commit()
        self.sync()
        with sqlite3.connect(self.db) as db:
            db.execute("UPDATE passages SET body=? WHERE path=?",
                       ("반례는 필요 없다. 거짓 기억을 출력한다.", "source.md"))
        # Cheap metadata shows CURRENT_HEAD: equal counts and unchanged Git OID.
        self.assertEqual(retrieval_status(self.root, self.db)["status"], "CURRENT_HEAD")
        with self.assertRaisesRegex(ValueError, "CONTEXT_SOURCE_UNVERIFIED"):
            retrieval_context_pack(self.root, "반례", db_path=self.db)

    def test_modified_source_line_bounds_fail_closed_without_leaking_text(self):
        self.write("source.md", "실험 근거와 조건")
        self.commit()
        self.sync()
        with sqlite3.connect(self.db) as db:
            db.execute("UPDATE passages SET line_end=999 WHERE path='source.md'")
        self.assertEqual(retrieval_status(self.root, self.db)["status"], "CURRENT_HEAD")
        with self.assertRaisesRegex(ValueError, "source line bounds mismatch") as err:
            retrieval_context_pack(self.root, "근거", db_path=self.db)
        self.assertNotIn("실험 근거와 조건", str(err.exception))

    def test_unloaded_source_candidate_is_also_verified(self):
        for i in range(13):
            self.write(f"data/{i:02d}.md", "공통 연구")
        self.commit()
        self.sync()
        with sqlite3.connect(self.db) as db:
            db.execute("UPDATE passages SET body=? WHERE path=?",
                       ("공통 연구지만 원문과 다른 출처", "data/12.md"))
        with self.assertRaisesRegex(ValueError, "cache/source text mismatch"):
            retrieval_context_pack(self.root, "공통 연구", budget_chars=900,
                                   db_path=self.db)


    def test_rare_hold_outside_normal_top_k_enters_context_first(self):
        for i in range(65):
            self.write(f"a/ordinary_{i:02d}.md", "협력 모델")
        self.write("z/hidden_hold.md",
                   "협력 모델 " + ("정상 조건 " * 110)
                   + " HOLD: 중요한 반례가 발견되었다")
        self.commit()
        self.sync()
        baseline = retrieval_discover(self.root, "협력", limit=40, db_path=self.db)
        self.assertNotIn("z/hidden_hold.md",
                         [r["path"] for r in baseline["matches"]])
        packet = retrieval_context_pack(self.root, "협력",
                                        budget_chars=2000, db_path=self.db)
        self.assertIn("z/hidden_hold.md", packet["hot_spans"][0]["source"])
        self.assertTrue(packet["hot_spans"][0]["warning_candidate"])
        self.assertIn("INDEPENDENT_WARNING_POOL", packet["hot_spans"][0]["source_lanes"])
        self.assertIn("HOLD", packet["context_text"])
        self.assertEqual(packet["source_validation"], "PINNED_HEAD_BLOB_LINE_BYTES")
        self.assertFalse(packet["warning_marker_proves_query_refutation"])

    def test_warning_reserve_exhaustion_is_disclosed(self):
        for i in range(18):
            self.write(f"warnings/w_{i:02d}.md", "비대칭 구조 HOLD 미검증 사례")
        self.commit()
        self.sync()
        packet = retrieval_context_pack(self.root, "비대칭",
                                        budget_chars=1100, db_path=self.db)
        self.assertTrue(packet["independent_warning_pool_truncated"])
        self.assertEqual(packet["independent_warning_candidates_in_bounded_pool"], 8)
        self.assertTrue(packet["retrieval_pool_may_be_truncated"])
        self.assertEqual(packet["independent_warning_pool_scope"],
                         "SUPPORTED_INDEXED_PASSAGES_ONLY")

    def test_warning_reserve_does_not_promote_unrelated_marker(self):
        self.write("relevant.md", "이탈권과 보상 조건")
        self.write("unrelated.md", "과일 수확 HOLD 별도 사건")
        self.commit()
        self.sync()
        packet = retrieval_context_pack(self.root, "이탈권", db_path=self.db)
        self.assertNotIn("unrelated.md", packet["context_text"])
        self.assertEqual(packet["independent_warning_candidates_in_bounded_pool"], 0)

    def test_empty_query_and_bad_budget_fail_without_mutation(self):
        self.write("a.md", "별개 사실")
        self.commit()
        self.sync()
        with self.assertRaises(ValueError):
            retrieval_context_pack(self.root, "", db_path=self.db)
        with self.assertRaises(ValueError):
            retrieval_context_pack(self.root, "사실", budget_chars=400, db_path=self.db)
        self.assertEqual(retrieval_status(self.root, self.db)["status"], "CURRENT_HEAD")

if __name__ == "__main__":
    unittest.main()
