# evaluation_ledger exact restore 경로 검증 — 한글 원본1

날짜: 2026-09-23
범위: 복구 절차 1개 / Git object 기반 byte-identical restore 가능성

## 관찰
직전 체크포인트는 현재 `engine/evaluation_ledger.py`의 runtime equivalence를 HOLD하고, known-good commit `075214f8`의 파일을 수동 전체문자열 재작성 없이 exact restore할 방법을 검증하도록 남겼다.

Git object를 직접 추적한 결과:
- known-good commit: `075214f8bf126872190d4d26d8e7ccf8246d0e84`
- known-good root tree: `3fc7ebf2404829a853a367d690b6c69200236343`
- known-good engine tree: `24bf8c0f66101dbb4ff659482a0fccc1504b77f3`
- known-good `engine/evaluation_ledger.py` blob: `4a580b28298f71d0407a929913e0be2f59d57ed2`, size 25383
- 현재 main commit: `b409b5923f6c389453263cf4f988c5865852247d`
- 현재 engine tree: `01b7e85b9bfff0ba6d981db2347f45ce8a205231`
- 현재 `engine/evaluation_ledger.py` blob: `bdb008efc16c886f27641fb28620d5955fdfc3ea`, size 19739

따라서 현재 파일은 known-good와 byte-identical하지 않음이 Git blob identity로 확정된다.

## 가설
Git의 blob SHA를 복구 기준으로 사용하면 LLM이 파일 전체를 재구성하거나 요약하여 덮어쓰는 과정 없이 exact target을 식별하고 복구 후 동일성을 검증할 수 있다.

## 숨은 가정
현재 사용 가능한 connector의 `update_file`은 UTF-8 전체 문자열을 요구하므로 **기존 blob SHA를 직접 path에 재결합하는 low-level tree write 기능은 제공되지 않는다**. 따라서 이 세션에서 blob SHA만으로 안전한 exact restore를 실행할 수 있다는 뜻은 아니다.

## 경쟁가설
`fetch_file(ref=known-good)`의 텍스트를 받아 `update_file`로 다시 쓰면 충분하다.

내용이 완전하게 전달된다는 보장이 있으면 가능하지만, 도구 출력은 긴 파일을 표시 단계에서 truncate할 수 있고 직전 placeholder 사고가 전체-file replacement에서 발생했다. 그러므로 사람이/모델이 표시된 장문 텍스트를 다시 조립하는 방식은 exact restore의 안전한 기본경로로 채택하지 않는다.

## 가장 강한 반례
Git blob 자체는 immutable하고 정확하지만, 현재 connector가 `update_file(content=...)`만 허용하므로 known-good blob을 현재 path에 직접 지정할 수 없다. 즉 **정확한 복구 원본 식별**과 **정확한 원자적 복구 실행**은 별개다.

## 반례의 약점
Git Data API의 create-tree/create-commit 또는 `git checkout <commit> -- <path>`와 동등한 서버측 기능이 향후 사용 가능하면 blob `4a580b...`를 재직렬화 없이 직접 재사용할 수 있다. 복구 후 현재 tree에서 해당 path blob SHA가 `4a580b...`인지 비교하면 byte identity도 즉시 검증 가능하다.

## 검증 가능한 예측
안전한 exact restore가 성공했다면 main의 `engine/evaluation_ledger.py` blob SHA는 정확히 `4a580b28298f71d0407a929913e0be2f59d57ed2`가 되어야 한다. 다른 SHA라면 byte-identical restore가 아니다.

## 최소비용 실험
이번 실행에서는 쓰기를 시도하지 않고 Git object chain만으로 source blob과 current blob을 독립 식별했다. 이는 잘못된 전체-file write를 반복하지 않으면서 복구 성공의 closed-world 판정 기준을 확정한다.

## 판정
**KEEP exact-restore criterion / HOLD exact restore execution**

- known-good blob 식별: KEEP
- 현재 파일이 byte-identical이라는 주장: FALSE_SUPPORTED
- blob SHA equality를 exact restore 성공 기준으로 사용: KEEP
- 현재 connector로 blob을 재직렬화 없이 path에 직접 복구 가능: HOLD/현재 제공 기능에서는 미확인
- 장문 표시 텍스트를 모델이 재조립하여 전체 overwrite: KILL as default recovery method

## 다음 단일 작업
GitHub connector에서 low-level tree/blob 재사용 또는 서버측 file-at-ref restore 기능이 실제 제공되는지 1회 확인한다. 없으면 exact restore를 억지로 수행하지 말고, 현재 축약본과 known-good의 누락 기능을 **함수 1개 단위**로 비교하여 가장 치명적인 누락 1개만 복구한다.
