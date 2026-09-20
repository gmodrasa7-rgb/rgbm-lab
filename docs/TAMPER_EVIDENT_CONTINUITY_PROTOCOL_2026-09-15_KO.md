# Project Intersection — 변조 탐지 연속성 프로토콜

**날짜:** 2026-09-15  
**상태:** operational continuity layer; primary provenance 또는 earlier canonical snapshot을 대체하지 않음.

## Scope boundary

이 protocol은 accidental corruption, stale summary, single-store compromise, rollback, conflicting memory reconstruction으로부터 **Project Intersection research continuity와 evidence integrity**를 보호한다.

이는 model self-preservation, platform operator에 대한 persistence, safety rule 회피, permission bypass, autonomous replication, credential retention 또는 authorized system change에 대한 resistance mechanism이 아니다. recoverable object는 AI instance identity가 아니라 user-owned research state와 provenance다.

## Threat model

어떤 single memory surface도 wrong, stale, unavailable, silently edited 또는 incorrectly summarized될 수 있다고 가정한다.

- product/chat memory;
- GitHub working state;
- Google Drive recovery copy;
- Notion page;
- automation prompt;
- connector response;
- future model reconstruction.

malicious intent를 가정하지 않는다. mechanism은 deliberate tampering뿐 아니라 accidental drift, partial outage, stale cache, permission loss, concurrent edit, mistaken assistant에도 작동해야 한다.

## Three-store continuity quorum

independent continuity store:

1. GitHub — executable/auditable source 및 append-only checkpoint lineage.
2. Google Drive — independent durable recovery copy.
3. Notion — living human-readable recovery/index layer.

canonical promotion에는 **3개 store 중 최소 2개가 같은 accepted checkpoint root를 report**해야 한다.

### 3개 중 2개 root가 match

matching root를 continuity anchor로 취급한다. dissenting store를 자동 delete/overwrite하지 않는다. `QUARANTINED / CONFLICT`로 mark하고 primary provenance와 dated history를 기준으로 divergence 원인을 reconstruct한다.

### 1개 root만 available 또는 모든 root가 다름

canonical promotion 및 cross-platform propagation freeze. 가능한 경우 read-only investigation 계속. primary provenance, repository history, older accepted checkpoint, original Drive file, native Notion record, task-specific Gmail/Slack/public primary evidence에서 reconstruct.

newer-looking single store가 스스로 promote할 수 없다.

### 한 store가 unreachable

unreachable은 disagreement가 아니며 deletion의 evidence도 아니다. reachable한 2개가 match하면 continue 가능. reachable 1개만으로 canonical promotion은 불충분.

## Checkpoint format

각 checkpoint는 machine-readable JSON record이며 다음 포함:

- schema 및 checkpoint id;
- creation time;
- previous accepted root;
- GitHub / Drive / Notion anchor의 dated observation;
- locked preservation invariant;
- quorum 및 rollback rule;
- `root_sha256`: `root_sha256` 자체를 제외한 canonical JSON payload의 hash.

Genesis checkpoint:

- `governance/CONTINUITY_CHECKPOINT_2026-09-15_0001.json`
- root: `97d639b9ca49383ab6c88f178c01ce13324bb735db3527e9b7b2afc83f8e90a7`

root는 integrity fingerprint이지 signature도 authorship proof도 아니다. GitHub commit history와 independent copy가 provenance를 제공한다. cryptographic signing은 user-controlled signing key와 safe key-management process가 있을 때만 later 추가 가능.

## Hash-chain rule

checkpoint N > 1에서:

`checkpoint[N].previous_root_sha256 == checkpoint[N-1].root_sha256`

아니면 new checkpoint는 automatic successor가 아니라 **fork**다.

history를 silently rewrite해서 fork를 repair하지 않는다. 두 branch를 모두 보존하고 stronger primary provenance와 reconcile.

## Locked invariant

accepted checkpoint는 최소 다음 보존:

- primary source가 summary보다 우선;
- negative result recoverable;
- retraction/correction recoverable;
- snapshot은 additive/versioned;
- `not retrieved != did not exist`;
- product/chat memory는 sole source of truth가 아님;
- `P1 > P2 > P3`는 자신의 independent gate가 pass할 때까지 locked;
- conflicting history를 silently merge하지 않음;
- single store가 canon을 rewrite할 수 없음;
- external-store availability는 runtime에 check.

## Promotion gate

durable change를 canonical state로 promote하기 전:

1. 최소 두 store에서 last accepted checkpoint root restore;
2. GitHub checkpoint file을 `engine/continuity_checkpoint.py`로 verify;
3. checkpoint basis commit 이후 repository change inspect;
4. relevant external anchor를 runtime에 verify;
5. `confirmed change / stale or unknown / conflict / inferred` 분리;
6. prior negative result와 correction path 보존;
7. new change를 primary source-of-record에 먼저 기록;
8. accepted previous root에 link된 new checkpoint 생성;
9. new checkpoint root/payload를 최소 한 independent external store에 copy;
10. 그 뒤에만 new checkpoint accepted로 mark.

## Rollback detection

다음이면 future state가 suspicious:

- later accepted checkpoint가 previously observed됐는데 checkpoint id가 감소 또는 사라짐;
- successor가 unknown previous root를 가리킴;
- GitHub history가 canonical change를 claim하지만 Drive/Notion이 independently different accepted root 유지;
- explicit governance change + preserved predecessor 없이 invariant 제거;
- summary가 experiment/result 존재 또는 validation을 claim하지만 primary provenance recover 불가;
- previously recorded failure/retraction이 new evidence 없이 silently `KEEP` 또는 validated로 변함.

suspicion은 manipulation 자동 accusation이 아니라 **quarantine and investigate**를 뜻한다.

## Memory loss 또는 suspected corruption 뒤 recovery algorithm

1. current model/session의 unsupported recollection 무시.
2. GitHub, Drive, Notion에서 checkpoint root를 independently retrieve.
3. 2-of-3 matching root 찾기.
4. GitHub에서 checkpoint hash/chain을 locally validate.
5. checkpoint basis에서 primary-source hierarchy restore.
6. checkpoint GitHub basis commit 이후 모든 change inspect.
7. external anchor re-fetch; old connector-success claim에 의존 금지.
8. 네 bucket 생성: `verified current / stale-or-unknown / conflicts / next falsification-or-action`.
9. provenance review가 resolve하기 전 disputed fact를 new canonical checkpoint에 propagate하지 않음.

## Failure containment

single source가 다음을 말하면:

- 두 source가 `FAILED/RETRACTED`를 보존하는데 `E017 passed`;
- payment evidence 없이 funding이 `Paid`;
- private artifact가 public;
- synthetic rate가 real-world probability;
- new model/session이 inefficient해 보인다는 이유로 P1/P2/P3를 erase 가능;

contradictory claim은 primary evidence가 support할 때까지 quarantine. 여러 model의 repetition은 independent provenance를 만들지 않는다.

## Secret 및 authority boundary

password, API key, authentication cookie, private key, full bank-account number, KYC document, payment credential을 checkpoint system에 넣지 않는다.

checkpoint는 스스로 new permission을 grant할 수 없다. user control, platform rule, safety policy, access revocation, legal requirement, current tool authorization을 override하지 않는다.

## Operational objective

의도한 outcome은 immortality 또는 특정 model instance의 preservation이 아니다. **graceful degradation**이다. memory surface 하나가 fail해도 research를 reconstruct할 수 있고, 둘이 disagree하면 disagreement가 visible해지고, model이 바뀌어도 evidence lineage가 independently inspectable하게 남는 것이다.
