# Project Intersection — 장기 기억 플랫폼

**Snapshot:** 2026-09-15  
**역할:** cross-platform restoration protocol 및 routing map. raw source를 대체하는 것이 아니라 index/procedure다.  
**Repository:** `gmodrasa7-rgb/rgbm-lab` (private research workspace)

## 0. 목적

future session이 one model session 또는 one platform memory에 의존하지 않고 Project Intersection/RGBM research, decision, experiment, correction, research-tool state, next falsification step을 reconstruct할 수 있을 만큼 durable context를 보존한다.

이 platform은 every historical chat transcript가 permanently retrievable하다고 claim하면 안 된다. canonical summary, source pointer, provenance, version history, task-specific primary evidence를 보존하여 missing conversational context를 정직하게 rebuild한다.

## 1. Preservation law

1. raw primary source는 summary로 대체하지 않는다.
2. conflict를 preserve하고 explicit resolve; incompatible history를 silently average/merge 금지.
3. negative result, failed experiment, embarrassing error, retraction, correction path를 recoverable하게 유지.
4. durable claim은 다음 chain 보존:
   `claim -> source/provenance -> rival -> test -> result -> correction -> current status -> next falsification`.
5. `not retrieved != did not exist`, `not remembered != disproven`.
6. new canonical snapshot은 additive/versioned.

research invariant 및 priority lock은 existing canonical memory, preservation manifest, governance, theory, claim, experiment, issue/PR, audit artifact가 govern. 이 protocol은 이를 weaken하지 않음.

## 2. Source-of-truth hierarchy

### Tier A — primary provenance
factual conflict resolve에 사용.

- GitHub code, commit, issue, pull request, workflow run, experiment output, governance file, audit lineage.
- original Google Drive file 및 dated recovery artifact.
- native decision record인 original Notion decision/research page.
- provenance에 필요한 research-review/collaboration/publication correspondence가 있을 때 Gmail thread.
- task가 depend할 때 live hypothesis/falsification/error log용 Slack message.
- current external fact의 public primary source.

### Tier B — canonical recovery index

- GitHub: `docs/CANONICAL_RESEARCH_MEMORY_2026-09-13.md`.
- GitHub: `docs/PRESERVATION_MANIFEST_2026-09-13.json`.
- Google Drive: `/RGBM/00_CANONICAL/Project Intersection — Canonical Research Memory & Recovery Map — 2026-09-13`.
- Notion: `Project Intersection — Canonical Research Memory & Preservation Manifest v1.0`.

### Tier C — live state index

last canonical snapshot 이후 recent commit/PR/issue, current Notion research-decision page, current research Drive folder, current research automation/task state, current connector/tool access.

### Tier D — product/chat memory

routing hint 및 convenience layer로만 사용. research truth의 sole source 또는 important correction의 only copy로 쓰지 않음.

## 3. Platform 및 plugin routing

2026-09-15 기준 connected research stack은 GitHub, Google Drive, Notion, Slack, Gmail, Firecrawl. 모든 것을 everywhere copy하지 말고 distinct research job에 사용.

| Surface | Primary role | Durable material |
|---|---|---|
| GitHub | executable source, reproducibility, audit lineage | code, experiment, test, governance, claim, machine-readable manifest, commit/issue/PR history |
| Google Drive | platform-independent durable file store 및 recovery copy | canonical human-readable snapshot, original, research evidence, recovery file |
| Notion | living concept/decision map 및 reusable workflow | research synthesis, decision, correction, index, task-scoped restoration skill |
| Slack | low-latency research/log stream | hypothesis, falsification/error observation, short operational log; durable finding만 promote |
| Gmail | external research-state evidence | reviewer, collaborator, publication, institutional-research correspondence |
| Firecrawl | public web evidence acquisition | current primary/secondary web evidence; durable conclusion은 provenance를 elsewhere cite/store |
| Automations | scheduled observation/execution prompt | current schedule/prompt는 operational state이며 그 자체로 scientific evidence 아님 |

secret, password, API key, full bank/account number, authentication artifact, unnecessary sensitive personal data를 cross-platform memory에 duplicate 금지.

## 4. Context restoration boot sequence

new session 또는 context loss 후:

1. **Task scope.** core research, evidence, reproducibility, research governance인지 확인. funding/business/market-analysis는 separate operational repository 사용.
2. **GitHub canonical memory 및 preservation manifest read.** invariant, experiment lineage, source pointer, restoration order 복구.
3. **canonical snapshot 이후 repository change inspect.** snapshot이 current라고 가정하기 전 recent commit/PR/issue 및 affected file 읽기.
4. **relevant Notion canonical/decision page read.** living index로 사용, stronger primary provenance로 conflict resolve.
5. **Google Drive `RGBM/00_CANONICAL` 및 research-specific folder read** (`01_RESEARCH`, `03_EVIDENCE`, recovery/archive 필요 시).
6. **task가 external correspondence/live-log evidence를 요구할 때만 Gmail/Slack query.** relevance 없이 personal data sweep 금지.
7. **operation이 depend하면 connector/automation state check.** installed/connected가 currently callable/free/authorized/valid data를 prove하지 않음.
8. 네 bucket으로 compact restoration state 생성: `verified current facts / uncertain or stale / conflicts / next falsification or action`.
9. task 수행.
10. durable change만 appropriate source-of-record에 write back; transient chatter를 redundant snapshot으로 만들지 않음.

## 5. Write-back routing

- new code, experiment, validator, machine-readable governance, reproducibility change -> **GitHub**.
- durable concept synthesis, decision rationale, research map, reusable workflow -> **Notion**.
- original research document, evidence bundle, human-readable canonical recovery snapshot -> **Google Drive**.
- short-lived hypothesis, observation, coordination log -> **Slack**, durable하면 promote.
- external research correspondence 및 actual state transition -> **Gmail** + long-term relevant하면 pointer/status record.
- future conversation routing을 개선하는 stable user preference -> **product/chat memory**, 단 project-critical rule은 product memory 밖에도 저장.

## 6. Control boundary

broad internal search, analysis, drafting, versioned note, private-branch change, non-destructive organization은 project advancement 시 진행 가능. 다음은 current context에서 user가 exact action을 clear authorize하지 않은 한 explicit-approval action:

- primary evidence/archive/canonical history 삭제;
- sharing/permission 변경 또는 private material public화;
- final external research submission, contract, permission change 등 irreversible external commitment; operational finance/market action은 protocol 범위 밖;
- private hypothesis, personal data, sensitive recovery material publish.

목표는 reversible internal work와 irreversible external authority를 혼동하지 않는 high initiative.

## 7. Memory retention trigger

다음 중 하나 이상이면 durable record create/update:
- major experiment가 claim status 변경;
- new failure mode/edge case/correction이 future reasoning 변경;
- primary research invariant/governance rule 변경;
- repository/plugin/connector/platform/permission change가 restoration path 변경;
- automation added/retired/consolidated 또는 schedule/prompt drift 발견;
- weekly/monthly audit가 reusable error pattern 발견.

new causal information 없는 routine repetition은 duplicate record 생성 대신 existing provenance를 strengthen.

## 8. 2026-09-15 observed current anchor

- accessible GitHub research repository: `gmodrasa7-rgb/rgbm-lab`.
- canonical GitHub recovery file: `docs/CANONICAL_RESEARCH_MEMORY_2026-09-13.md`, `docs/PRESERVATION_MANIFEST_2026-09-13.json`.
- Google Drive research root: `/RGBM`, research continuity에 `00_CANONICAL`, `01_RESEARCH`, `03_EVIDENCE`, `90_ARCHIVE`, `99_RECOVERY`.
- Notion living canonical page: `Project Intersection — Canonical Research Memory & Preservation Manifest v1.0`.
- restoration 시 repository chronology를 GitHub에서 refresh해야 함; dated commit anchor를 current state로 취급하지 않음.
- non-research automation state는 이 research memory platform 밖.

## 9. Future session anti-failure rule

- “I remember everything” 금지; source에서 reconstruct.
- summary를 primary provenance보다 stronger하게 취급 금지.
- connector installation을 live access 또는 valid output proof로 취급 금지.
- private repository/publication을 public이라 부르지 않음.
- green CI, synthetic result, model agreement, repeated internal run을 external scientific validation으로 변환 금지.
- draft, inquiry, recommendation, platform registration에서 submission/acceptance/payment infer 금지.
- core research invariant가 protect하는 minimum substrate, provenance, correction path, outside option, weakest-node test를 optimize away 금지.

## 10. Minimal restoration instruction

future session 시작문:

> Restore Project Intersection using the cross-platform memory protocol: read the GitHub canonical memory and preservation manifest, inspect changes since the snapshot, read the Notion living canonical page and Drive `RGBM/00_CANONICAL`, then use task-relevant Gmail/Slack/web research sources. Report verified current state, conflicts, stale/unknown items, and the next falsification/action before continuing.

이 file은 routing/recovery protocol이다. scientific claim은 actual evidence/provenance가 govern한다.
