# 세션 부트스트랩 — 열린 재귀커널 v0.2
### 2026-09-30 · 한국어 단일 정본·사용량 절감

목적: 검증된 연구를 다시 만들지 않고 마지막 확인 지점에서 재개한다.

## 시작
1. `state/FOUNDER_LOW_BANDWIDTH_CONTINUITY_MODE_v0_1.json`의 사용량 절감 규칙과 현재 체크포인트부터 확인한다. 사용자의 최신 명시 요청이 오래된 작업 목록보다 우선한다.
2. 같은 세션에서 확인한 자료는 재사용한다. 필요한 원문·현재 외부 상태·쓰기 대상만 추가 조회한다. 새 세션이나 근거가 부족한 판단은 필요한 정본을 읽어 보완한다. 요약을 원문 검증으로 승격하지 않는다.
3. `governance/CANONICAL_LANGUAGE_POLICY_v0_2_KO.md`가 언어 기준이다. 한국어가 유일한 최신 정본이며 영어는 외부 제출·협업·명시 요청 때만 번역한다. 기존 영어본 부재·노후화만으로 연구를 중단하지 않는다.
4. 한 질문을 근거 확인 → 반례·계산 → 판정 → 저장 검증까지 완결한다. 반복 계산은 기존 API 없는 코드와 체크포인트를 사용한다. 대형 로그는 파일에 보존하고 판단에 필요한 차이·오류만 문맥에 넣는다.
5. 완료 보고에는 실제 결과와 저장 확인을 구분한다. 중단 시 현재 질문·근거·막힌 점·다음 행동·마지막 확인 커밋을 기존 상태파일에 갱신한다.

## 연구 기준
- 원문 가설을 보존하고 형식화 손실·전제·경쟁가설·최강 반례·검증 예측·판정을 한국어로 남긴다.
- 정본·커널·불변조건 자체도 반증 가능하다. 발견 분기의 존재와 비가역 행동 승격을 분리한다.
- 미관측과 거짓, 규범·논리·합성·현실·독립 재현을 구분한다. 불확실성만으로 무차별 HOLD하지 않는다.
- 목표출처·평가자 권력·자기예외·입장 반전·최약체의 ICM·독립 복구·이탈·재진입·미래 생성 가능성을 관련된 판단에서 검사한다.
- 합의와 실제 독립 검증을 혼동하지 않는다. 소수·보류·과거 전제하 폐기 분기는 새 정보가 있을 때 재검토하고 억지 합성을 하지 않는다.
- 구조적 오류는 원인·회귀사례·수정·재검증으로 기록한다. 중요한 변경은 근거 차이와 상태 이력, 사용 원문의 버전/해시를 남긴다.

## 재귀개선 경험 기억: 교차 세션 복원 실험 (2026-10-11, 비승격)

선행연구: [Reflexion](https://papers.neurips.cc/paper_files/paper/2023/hash/1b44b878bb782e6954cd888628510e90-Abstract-Conference.html), [Voyager](https://arxiv.org/abs/2305.16291), [ACE](https://arxiv.org/abs/2510.04618), [ReasoningBank](https://arxiv.org/abs/2509.25140), [AIDE²](https://arxiv.org/abs/2609.26457). 기존 Issue [#82](https://github.com/gmodrasa7-rgb/rgbm-lab/issues/82)를 근거 정본으로 유지한다.

런타임 후보 구현: `runtime/intersection_runtime.py`의 `retrieve_verified_prior_experiences()`.
- 기존 `log_dir`의 완료 로그를 읽고 파일명의 해시와 전체 기록의 해시를 대조한 후, 주제 중첩·최대 3개·길이 제한으로 과거 시행을 선별한다.
- 새 `IntersectionRuntime` 인스턴스가 동일한 **지속 저장 디렉터리**에 연결된 경우 이전 기록을 `packet.restored_experience`로 전달한다. 실패/HOLD 기록도 제외하지 않는다.
- `packet.experience_restore_receipt`와 `experience_restore_checked`, `result_readback_verified` 이벤트로 검색/복원/저장 검증을 별도로 측정한다. 저장 후 read-back이 불일치하면 오류를 발생시킨다.
- 복원 경험은 generator에만 제공하며 critic/judge 패킷에서는 제외해 이전 자기평가 출력의 직접적인 노출을 방지한다. 다만 generator의 제안이 이미 영향을 받을 수 있으므로 완전한 독립성은 별도 검증한다.
- 복원된 내용은 **UNVERIFIED_SELF_REPORT**이다. 해시 일치는 위변조 감지를 돕지만 저자 인증·독립 평가·사실성·실제 성능 향상을 증명하지 않는다. 자동 승격/정책 변경·모델 가중치 변경은 수행하지 않는다.
- 외부 모델 노드에 이전 결론 일부가 재전달될 수 있으므로 민감 자료가 포함된 로그 디렉터리를 외부 노드와 공유하지 않는다. 권한·저장소 범위·기여 출처는 별도 통제한다.
- `log_dir=None`, 임시 디렉터리 삭제, 다른 기기/세션의 경로 미연결에서는 기억이 영구 유지되지 않는다. GitHub 코드 저장과 실행 데이터 백업은 별개다.

### 최신 연구 반영: 기억이 성능에 기여했는지 분리 (HOLD)
- PAST-Bench(2026-08)의 fresh-session ON/OFF 비교를 위해 `IntersectionRuntime.run(..., experience_mode='on'|'off')` 및 `tools/run_intersection.py --experience-mode on|off`를 구현. 최초 상태 로그를 고정한 별도 디렉터리에서 짝지어 비교한다.
- **기본값은 off**: 검증되지 않은 과거 생성 내용이 현재 모델에 자동 재투입되는 것을 방지한다. 명시적으로 on을 선택해도 이전 결론은 UNVERIFIED_SELF_REPORT로만 다룬다.
- 실행 기록에 `experience_mode`, `experience_exposure`, `retrieved_episode_run_ids`, `experience_applied_verified=false` 저장. 검색·노출·실제 추론 반영·성과 향상을 절대 같은 상태로 치환하지 않는다.
- Recuris/MetaSkill-Evolve의 다층 기억·개선기 진화는 연구 후보이지만, 현재 구현을 증거 없이 모델 자체 발전으로 승격하지 않는다.
- MemCalib/MemSecBench/Memora 기준: 기억 과신·과소사용·악성 기억 주입·오래된 기억의 사실 오인을 별도 실패로 평가한다. 기존 이력과 현재 정본을 구분하고 독립 비판자에게 복원 memory 텍스트를 직접 노출하지 않는다.
- 신규 시험은 코드 작성 단계이며 전체 저장소 pytest/현실 성능 차이의 실행 PASS는 확인 전까지 HOLD. 상세 문헌·반례·평가 프로토콜은 [Issue #82](https://github.com/gmodrasa7-rgb/rgbm-lab/issues/82).
검증 경계: `tests/test_intersection_runtime.py`에 새 런타임 인스턴스 재호출·HOLD 보전·로그 변조 거부·저장소 부재 판정 테스트를 추가했다. 해당 브랜치에서 실제 테스트 실행 및 독립 평가가 확인되기 전까지 **IMPLEMENTED_CANDIDATE / HOLD**로 유지한다. 변경은 분리된 브랜치에 놓아 롤백 가능하게 한다.
## 필요할 때 확장
목적·불변조건: `theory/FINAL_PURPOSE_AND_INVARIANTS_v0_7_KO.md`.
분기·회귀 판단: `governance/BRANCH_LIFECYCLE_PROTOCOL_v0_1_2026-09-20_KO.md`, `governance/REASONING_REGRESSION_GATE_v0_2_2026-09-20_KO.md`.
기계 실행: `runtime/OPEN_RECURSIVE_KERNEL_v0_2.json`.
과거 복구 감사: `state/RESEARCH_RECOVERY_MANIFEST_2026-09-20_KO.md`.
모든 문서의 매회 일괄 로드는 요구하지 않는다. 필요한 근거·반증·안전 검토는 절약을 이유로 생략하지 않는다.

## 적용 한계
이 지침은 계정 한도·모델·속도 설정을 바꾸지 않는다. 한도 초기화·무제한 연산·상시 독립 가동을 완료했다고 주장하지 않는다. 실제 사용량 절감량은 계측 전까지 미확인이다.


### 인증된 장기 경험 저장·복원 (2026-10-11, HOLD)
- 단순 SHA-256 이름 검증은 공격자가 과거 로그와 해시를 동시에 고쳐도 통과한다. 그래서 runtime은 별도의 `memory_authentication_key`(최소 32바이트)가 없으면 과거 기억 재생을 중단한다(`AUTHENTICATION_KEY_REQUIRED`).
- 인증 키로 각 완결 기록에 도메인 분리 HMAC-SHA256을 계산하여 `.hmac` 보조 파일로 저장하고, 내용 해시·HMAC·정본 안정 커널 버전 일치를 모두 통과한 경우에만 생성 노드에 제한된 자기보고 힌트를 제공한다. 서명 없는 기존 로그는 삭제하지 않지만 자동 재호출하지 않는다.
- `tools/run_intersection.py`는 키를 기본적으로 사용자 홈의 `.ivs0r/episode-auth-key-v1`에 생성·재사용한다(Windows/Unix 등 OS 지원 범위에 의존). 저장소와 로그 폴더 밖에 두고, POSIX 환경은 디렉터리 0700/파일 0600을 확인한다. `--episode-key-file`은 운영상 다른 개인 파일 경로가 필요한 경우에만 사용한다. 키 본문은 AI 노드 패킷이나 결과 로그에 포함하지 않는다.
- 기억 재생 기본값 `off`; 명시적 `--experience-mode on`에서도 키 누락·불일치·서명없음은 복원 거부. 정상 인증된 기록도 출처 확인에 그치며 내용의 과학적 정확성, 검증된 개선, 독립 평가를 뜻하지 않는다. 비판·판정 노드는 과거 기억 원문을 직접 받지 않는다.
- 핵심 두 안전 커널 SHA 변경은 격리하고, 자주 바뀌는 부트스트랩 문서·브랜치 목록 변경은 `source_context_drift`로 표시해 과거 기록을 통째로 소거하지 않는다. 구식 주장 사용 여부는 별도 실험에서 검증한다.
- 임시 파일을 동일 디렉터리 원자 교체하고 저장 파일·서명 파일에 `fsync` 및 read-back을 수행한다(POSIX 디렉터리 sync 포함). 이는 정상 로컬 파일시스템 내 내구성 향상일 뿐 외부 백업, 다른 장치·새 ChatGPT 대화 자동 복원을 보장하지 않는다.
- 키가 사라지면 이전 인증 로그를 더 이상 자동 복원할 수 없다. 서명 재계산을 통한 무검증 이관은 하지 않는다. 개인 홈·로그의 안전한 보관과 복원은 별도 운영 과제다. 동일 계정에서 임의 코드가 실행되어 키까지 읽는 공격은 이 경계로 방어되지 않는다.
- 검증 이력: 실제 Pytest/GitHub CI 없음. 핵심 기억 함수와 키 관리 코드를 분리한 임시 로컬 Python smoke test는 수행; repo 전체·독립 모델·장치 이식·사용자 편익은 미검증. [PR #83](https://github.com/gmodrasa7-rgb/rgbm-lab/pull/83) 유지.


### 반복 실행·실험 오염·Git 반출 방지 (2026-10-11)
- 동일 `query`와 `nonce`를 반복 실행해도 `.events.jsonl` 경로를 O_EXCL 예약해 실행별 독립 ID를 만들고, 이전 실행의 결과/감사 로그를 덮어쓰지 않는다. 동시 실행은 OS 파일 생성 원자성에 의존한다.
- ON/OFF 비교의 두 갈래 및 동일 nonce 재시도는 `comparison_group_id`로 묶고, ON 경로에서는 같은 그룹의 OFF 결과를 과거 기억으로 회수하지 않는다. 타 출처·공통 holdout 유출이 없다는 뜻은 아니다.
- 인증 실패가 하나라도 있는 경우 `AUTHENTICATION_REJECTED` 또는 `PARTIAL_AUTHENTICATION_REJECTIONS`로 명시한다. 조용히 `CHECKED` 성공으로 처리하지 않는다.
- 루트 `.gitignore`는 `/runtime/runs/`, `**/*.events.jsonl`, `**/*.hmac`, `**/*.hmac.tmp`를 무시하도록 수정했다. 실수로 기록·서명이 Git에 추가되는 위험을 줄이나, 강제 추가(`git add -f`)나 이미 추적 중인 파일의 제거를 보장하지 않는다.
- 로컬 별도 Python 재현: 순차 반복 nonce, 동시 32회 nonce 예약, 이전 결과만 잔존하는 경우의 재사용 방지 3항목 PASS. 분리된 Git ignore 규칙 테스트에서 4가지 비밀/실행 파일이 무시되고 2개 코드/문서 파일은 보이는 것을 확인. **GitHub 전체 repo checkout·pytest/CI 실행 증거는 없음.**
- 정본 `main`에 이 보안 수정이 반영된 것은 아니다. 현재 feature branch의 Draft PR #83에만 존재하며, 실제 사용자 PC에서 로그/인증키가 생성되었음을 의미하지 않는다.


### 2026-10-12 기본 실행 nonce 격리 회귀수정 (PR #83, HOLD)
- 발견: 종전 CLI 기본 `nonce="cli"` 및 런타임 기본 `nonce="default"`는 질문이 동일할 때 매 실행의 `comparison_group_id`를 동일하게 만들었다. 따라서 기억 재생 시 같은 그룹 전체를 제외하는 올바른 A/B 유출방지 로직이 정상적인 독립 반복 실행의 과거 경험까지 차단했다.
- 수정: 명시적 nonce가 없는 실행은 `secrets.token_hex(16)`으로 새 비교군을 배정한다. 사용자가 `--nonce paired-id`를 명시한 ON/OFF 실험은 기존처럼 같은 그룹으로 묶여 유출을 차단한다.
- 회귀검사: 고정 nonce 없이 기록→새 런타임 인스턴스의 동일 질문 복원, 비교군 분리, 이전 이력의 생성 노드 노출, 적용 검증 플래그의 보수적 유지를 `tests/test_intersection_runtime.py`에 추가했다.
- 증거 상태: GitHub 브랜치 코드 쓰기 및 재조회 완료. 전체 pytest·실제 모델의 개선·다른 장치/새 ChatGPT 세션 자동 복원은 미검증. Draft/HOLD 유지, main 미승격.
