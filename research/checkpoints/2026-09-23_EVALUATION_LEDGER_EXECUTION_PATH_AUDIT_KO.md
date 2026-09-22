# evaluation_ledger 실행 경로 검수 — 한글 원본1

날짜: 2026-09-23
범위: 실행 경로 1개

## 관찰
직전 체크포인트는 복구된 `engine/evaluation_ledger.py`의 완전 runtime equivalence를 HOLD하고, `tests/test_evaluation_ledger.py`를 실제 실행할 경로를 확인하도록 남겼다.

현재 `.github/workflows/research-ci.yml`을 실제 재조회했다. workflow는 `workflow_dispatch`만 남긴 STORAGE-ONLY MODE이며, 파일 자체가 GitHub Actions를 현재 연구 유효성 근거로 사용하지 말고 compute/runner가 독립적으로 복구된 뒤 수동 실행하라고 명시한다.

Actions 기록도 확인했다. 검색된 최근 `research-ci` run은 2026-09-20의 run `35503949865`이고 conclusion은 `failure`다. 해당 job은 failure로 기록돼 있으나 현재 connector에서 step 목록은 비어 있고 과거 log blob 조회는 404로 소실되어 실패 위치를 재구성할 수 없다. 현재 main HEAD는 `02188604...`로 이 과거 run의 head `c85957be...`와 다르다.

## 가설
현재 관측 가능한 GitHub 상태만으로는 복구본 `evaluation_ledger.py`에 대한 새로운 pytest PASS를 주장할 수 없다.

## 숨은 가정
과거 run 실패가 현재 복구본의 실패를 뜻한다고 가정하지 않는다. 서로 다른 commit이며 실패 step/log도 관측되지 않는다.

## 경쟁가설
과거 Actions run이 존재하므로 runtime equivalence를 사실상 확인했다고 볼 수 있다.

기각한다. 관측된 run은 복구본 이전 commit이며 conclusion도 failure이고, 실패 원인을 현재 재현할 수 없다.

## 가장 강한 반례
workflow_dispatch 실행 사양 자체는 저장돼 있으므로 실행 가능성이 완전히 없는 것은 아니다. 그러나 이번 도구 표면에는 새 workflow dispatch를 시작하는 action이 제공되지 않았고, 저장소 정책도 STORAGE-ONLY 상태다.

## 반례의 약점
실행 가능성의 존재와 이번 복구본의 실행 결과 관측은 별개다. 후자가 없으므로 runtime PASS는 계속 미관측이다.

## 검증 가능한 예측
runner/dispatch가 복구된 뒤 현재 main에서 `pytest -q tests/test_evaluation_ledger.py`를 실행하면 known-good과 동일 결과가 나와야 정적 의미동등성 가설을 강화할 수 있다.

## 최소비용 실험 결과
CI 사양, Actions run 기록, job 상태를 실제 확인했다. 현재 실행 결과를 새로 만들 수 있는 경로는 관측되지 않았다. 따라서 실행을 가장하거나 과거 failure를 현재 failure로 승격하지 않는다.

## 판정
**HOLD runtime equivalence / KEEP fail-closed evidence discipline**

현재 runtime PASS: UNRESOLVED.
과거 run failure가 현재 복구본 failure라는 주장: OUTSIDE_SUPPORT.

## 다음 단일 작업
실행 경로가 없는 동안 새 ledger 기능을 추가하지 말고, known-good `075214f8`의 `engine/evaluation_ledger.py`를 현재 파일과 byte-identical하게 만드는 exact restore 방법을 Git object 수준에서 검증한다. 전체 파일 문자열을 수동 재작성하는 방식은 직전 PLACEHOLDER 사고 재발 위험 때문에 금지한다.
