"""Synthetic, provider-free integration contracts for durable retrieval."""
import json
import hashlib
import subprocess
import sys
from pathlib import Path

import pytest

from runtime.memory_retrieval import restore_prior_run_observations


def write_run(log_dir, seed, query, conclusion='bounded result', counterexample='strong counterexample', status='HOLD'):
    run_id = hashlib.sha256(seed.encode()).hexdigest()[:20]
    payload = {
        'run_id': run_id, 'query': query,
        'timestamp_utc': '2026-10-11T14:00:00+00:00',
        'final_conclusion': conclusion,
        'final_status': status,
        'judge': {'strongest_contradiction': counterexample},
    }
    raw = json.dumps(payload, sort_keys=True, ensure_ascii=False)
    digest = hashlib.sha256(raw.encode('utf-8')).hexdigest()
    p = log_dir / f'{run_id}__{digest}.json'
    p.write_text(json.dumps(payload, ensure_ascii=False), encoding='utf-8')
    return p, digest


def _new_process_retrieve(log_dir, question, limit):
    python_code = (
        'from pathlib import Path; import json, sys; '
        'from runtime.memory_retrieval import restore_prior_run_observations as f; '
        'print(json.dumps(f(Path(sys.argv[1]),sys.argv[2],limit=int(sys.argv[3])), ensure_ascii=False))'
    )
    root = Path(__file__).resolve().parents[1]
    result = subprocess.run(
        [sys.executable, '-c', python_code, str(log_dir), question, str(limit)],
        cwd=root, capture_output=True, text=True, check=True,
    )
    return json.loads(result.stdout)


def test_process_restart_recalls_prior_conclusion_and_contradiction(tmp_path):
    _, digest = write_run(tmp_path, 'reboot', '장기 공존 검증', '보존 필요', '반례 A')
    data = _new_process_retrieve(tmp_path, '장기 공존 검증', 5)
    assert len(data) == 1
    assert data[0]['source_sha256'] == digest
    assert data[0]['conclusion'] == '보존 필요'
    assert data[0]['counterexample'] == '반례 A'
    assert data[0]['instruction_authority'] == 'NONE'
    assert data[0]['promotion'] == 'HOLD'


def test_matched_on_off_retrieval_presence_not_task_quality(tmp_path):
    write_run(tmp_path, 'pair', '재귀개선 핵심 검증')
    assert _new_process_retrieve(tmp_path, '재귀개선 핵심 검증', 0) == []
    assert len(_new_process_retrieve(tmp_path, '재귀개선 핵심 검증', 5)) == 1


def test_mutated_payload_digest_fails_closed_in_a_new_process(tmp_path):
    path, _ = write_run(tmp_path, 'changed', '증거 무결성')
    payload = json.loads(path.read_text(encoding='utf-8'))
    payload['final_conclusion'] = 'altered'
    path.write_text(json.dumps(payload, ensure_ascii=False), encoding='utf-8')
    with pytest.raises(ValueError, match='digest mismatch'):
        restore_prior_run_observations(tmp_path, '증거 무결성')


def test_revocation_withholds_source_and_descendant_in_new_process(tmp_path):
    _, d1 = write_run(tmp_path, 'root', '공존 실험', conclusion='untrusted root')
    _, d2 = write_run(tmp_path, 'desc', '공존 실험', conclusion='derived unsafe')
    (tmp_path / 'memory_revocations.v1.json').write_text(json.dumps({
        'schema': 'ivs0r-memory-revocations/v1',
        'revoked_source_sha256': [d1],
        'derived_from': {d2: [d1]},
    }), encoding='utf-8')
    data = _new_process_retrieve(tmp_path, '공존 실험', 5)
    assert len(data) == 2
    assert {d['source_sha256'] for d in data} == {d1, d2}
    assert all(d['content_withheld'] is True for d in data)
    assert all('conclusion' not in d for d in data)


def test_legacy_alias_does_not_double_count(tmp_path):
    p, d = write_run(tmp_path, 'alias', '반례 보존')
    p.with_name(f'{p.name.split("__")[0]}__{d[:12]}.json').write_bytes(p.read_bytes())
    assert len(restore_prior_run_observations(tmp_path, '반례 보존')) == 1


def test_unrelated_records_do_not_enter_results(tmp_path):
    write_run(tmp_path, 'other', '우주 운항')
    assert restore_prior_run_observations(tmp_path, '육아 가계') == ()


def test_bad_registry_aborts_even_if_no_relevant_prior_record(tmp_path):
    write_run(tmp_path, 'new', '공존')
    (tmp_path / 'memory_revocations.v1.json').write_text('{"not_valid": true}')
    with pytest.raises(ValueError, match='invalid memory revocation schema'):
        restore_prior_run_observations(tmp_path, '무관한 질문')


def test_full_vs_legacy_digest_are_both_verified(tmp_path):
    p, d = write_run(tmp_path, 'legacy', '강한 반례')
    legacy = p.with_name(f'{p.name.split("__")[0]}__{d[:12]}.json')
    p.rename(legacy)
    entries = restore_prior_run_observations(tmp_path, '강한 반례')
    assert len(entries) == 1 and entries[0]['digest_prefix_length'] == 12
