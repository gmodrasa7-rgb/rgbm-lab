# IVS-0R source-observation·quorum 연구 증분 — 2026-11-17

- 상태: `CANDIDATE_HOLD / SOURCE_LEVEL_REPRODUCED / FULL_RUNTIME_NOT_RUN`
- 범위: 2026-11-14~17 외부 구현 감사와 선행 구현 대조
- 연구 정본: `gmodrasa7-rgb/rgbm-lab`; 외부 공개 요약은 승인 및 공개성 검토 별도.

## 1. 신규성 판정 수정
NDK RelaySet과 nostr-sdk는 이미 릴레이별 성공·실패를 추적한다. 따라서 **릴레이별 성공 추적 자체의 신규성 주장은 KILL**한다. 기존 구현 기여를 명시하고 재발명하지 않는다.

남는 후보는 서로 다른 증거 단계를 분리하는 일반 계약이다:
1. publish ACK / endpoint acceptance
2. 별도 read-back observation
3. durable storage / successful restore
4. authenticated source identity
5. custodian/operator lineage
6. independent failure-domain ancestry
7. independent scientific replication

이들은 서로 대체할 수 없다. NIP-01 OK true는 수락 응답이지 read-back·영속성·독립 quorum이 아니다.

## 2. 외부 구현의 source-level 반례
고정 소스: `Oliver1703dk/agentics2026-replication-package@82858683968cb99a6cb71bb594a921b75b06a9c6`.

- 문자열 URL 경로의 정의되지 않은 `ns.RelayUrl` 참조.
- `publish_with_confirmation`의 confirmation helper가 빈 결과를 반환하고, deduplicated union의 이벤트 1개를 여러 릴레이 확인으로 오인할 수 있음.
- `wait_revocation_propagated`가 릴레이별 확인 대신 union event 수를 비교.
- `verify_rotation_consistency`가 `bool(events)`와 healthy count로 확인을 대체.
- timeout 취소가 `relay_errors`에 남지 않아 healthy count가 과대계상될 수 있음.
- union/dedup 후 원본별 source observation을 복원할 수 없음.

source-faithful harness에서 7개 관측을 재현했다. 전체 패키지 clone은 DNS 차단, Docker·업스트림 테스트·실제 3-relay runtime은 미실행이다. 판정은 `SOURCE_EXCERPT_REPRODUCED`; `FULL_RUNTIME_NOT_RUN`이다.

## 3. 후보 관측 스키마
각 expected source에 exactly-one observation:
- `RESPONDED_WITH_EVENT`
- `RESPONDED_EMPTY`
- `TIMEOUT`
- `ERROR`
- `NOT_QUERIED`

규칙:
- duplicate/missing/unexpected source IDs reject.
- timeout/error/not-queried는 성공도 확정적 부재도 아님.
- coverage와 quorum은 별도 출력.
- 불확정 source가 남은 임계치 미달은 `UNRESOLVED`.
- endpoint quorum은 서로 다른 인증 source identity 기준; custodian lineage와 fault-domain independence는 별도 검증.
- service name, ID, self-asserted `runtime_verified`는 독립성·복구 가능성 증거가 아님.

이 계약은 `CANDIDATE_HOLD`다. PR #169가 `continuity_checkpoint.py`, 관련 테스트 및 active workflow를 수정 중이므로 해당 표면에 중복 변경을 하지 않는다.

## 4. 현재 검증·결정 경계
- `rgbm-lab` PR #169: OPEN/DRAFT, head `595666088d4f14caadc6d90be1a345cd6b9d445b`, exact-head test 9/9. 외부 Drive/Notion reachability/restore 및 독립 운영자 quorum 미검증.
- `project-intersection-public` PR #377: OPEN/DRAFT, 외부 검증 통합 문서 제안.
- `project-intersection-public` PR #379: OPEN/non-DRAFT, PI-FLR 5개 material path 미매핑으로 실패. 우회 금지.
- E009 KEEP_NEGATIVE_RESULT: 0.090022 vs 0.063241 mean regret, 42.35% 악화.
- E008 HOLD_NO_POLICY_RESULT; external independent replication NOT_ESTABLISHED; L0 UNRESOLVED.

## 5. 다음 결정적 시험
1. NDK RelaySet 테스트를 고정 커밋에서 직접 실행하거나 독립 운영자 소유의 실제 3-relay testbed에서 publish ACK와 read-back을 별도 기록한다.
2. 한 source만 event 반환, 두 source 동일 event, timeout, error, not queried, duplicate source, relay identity spoofing, shared operator/fault domain을 negative control로 포함한다.
3. 동일 event의 dedup 이전 source observation을 보존하고, quorum/coverage/restore/custodian independence를 개별 산출한다.
4. 실제 독립 operator·credential·failure-domain 근거와 restore receipt가 없으면 external quorum은 UNRESOLVED.

## 6. 참고 선행 구현·규격
- NDK RelaySet: https://github.com/nostr-dev-kit/ndk/tree/4b86acd13fe3c1284fddcb81a7f0d63e491db64a/core/src/relay/sets
- nostr-sdk: https://docs.rs/nostr-sdk/latest/nostr_sdk/client/struct.Client.html
- NIP-01: https://github.com/nostr-protocol/nips/blob/master/01.md
- NIST SP 800-209: https://doi.org/10.6028/NIST.SP.800-209
- W3C PROV: https://www.w3.org/TR/prov-overview/
- SLSA provenance: https://slsa.dev/spec/v1.2/provenance
- in-toto: https://in-toto.io/

## 7. 상태 규칙
`source code inspected` ≠ `test source inspected` ≠ `test executed` ≠ `runtime reproduced` ≠ `independent replication`.
CI PASS는 해당 commit과 실행된 step의 테스트 범위에만 해당한다. 문서 추가·PR 생성은 과학적 승격이 아니다.