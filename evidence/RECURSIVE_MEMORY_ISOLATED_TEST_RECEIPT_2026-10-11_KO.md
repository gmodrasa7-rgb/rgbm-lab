# IVS-0R — 격리 실행 테스트 영수증 (2026-10-11)
상태: EXECUTED_IN_ASSISTANT_ISOLATED_PYTHON / SELF_REPORTED / NOT_INDEPENDENT / NOT_FULL_REPO_CI / HOLD

## 범위
GitHub PR #84의 비공개 기능 브랜치에서 다음 4개 Python 파일을 읽어, 별도 격리 Python 작업폴더에 정확한 소스와 테스트를 구성한 뒤 실행했다. Git blob SHA-1(내용 바이트 기반)을 비교해 GitHub 재조회 파일과 동일함을 확인했다.

| GitHub 원본 경로 | 확인한 Git blob SHA |
|---|---|
| runtime/memory_revocation.py | 2dfd41d3cebf6be594e391633c0bb3d3a2bf7c51 |
| runtime/memory_retrieval.py | 37d4ab3809664990af276d1deebc475a7dfbade7 |
| tests/test_memory_revocation_contract.py | 7b3cc01e7baa8b1e236efa1d737acf236c11f821 |
| tests/test_memory_retrieval_contract.py | 09b193b2d4e8a35ef230efb7d9ca3237e14aa7df |

실행 명령(모듈 검색 경로는 임시 격리 프로젝트 루트):
```bash
PYTHONPATH=. python -m pytest -q tests/test_memory_revocation_contract.py tests/test_memory_retrieval_contract.py
```

출력:
```text
..............                                                           [100%]
14 passed in 2.49s
```

환경: Python 3.13.5, pytest 9.0.2, Linux 기반 격리 환경. 실험은 synthetic logs와 provider-free mock 데이터만 사용하며 사용자 실기록/모델 비밀번호는 필요하지 않음.

## 재현하여 확인한 속성
- 파일 기반의 이전 결론 및 최강 반례를 다른 Python 프로세스에서 재조회
- memory_limit=0(off) 과 5(on)에서 회수 출력 차이 확인 (모델 과제 품질 평가가 아님)
- 파일 내용의 변조를 digest 불일치로 차단
- 원본 SHA가 철회될 때 derived_from 전이 연결을 따라 파생 SHA도 보류, 텍스트 비노출
- 중복 full/prefix alias 제거, 구형 12자리 digest 지원, 무관기억 비회수
- 비정상 registry 및 symlink 방어 실패경로

## 아직 검증하지 않은 것
1. 전체 비공개 저장소의 pytest/전용 runtime end-to-end 검사는 환경에 private GitHub repo checkout/CI 실행권한이 없어 미실행.
2. 실제 외부 AI 노드가 과거 기억을 활용하여 독립 신규 과제에서 성능을 개선했는지 미측정.
3. 악의적 권한자가 원본 파일과 digest 이름을 함께 다시 만들면 SHA-256 무결성 검사를 우회할 수 있음. 외부 신뢰앵커/다중 저장소 같은 root 비교 미실증.
4. 저장소 연속성/백업 및 로컬 로그 분실 후 이기종 환경 복구 미실증.
5. 이 영수증 자체는 동일 실행 주체의 자기 보고다. 독립 재현/정본 승격 권한 없음.

승격 판단: HOLD. 이전 실패·음의 결과·사용자 원기여는 삭제·대체하지 않는다.
