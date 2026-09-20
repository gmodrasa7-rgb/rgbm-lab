# Project Intersection — 공개 공개범위 프로토콜 v1.0

날짜: 2026-09-13
상태: active internal policy

## 목표
프로젝트가 진전되고 있음을 funder, reviewer, collaborator, future contributor가 검증할 수 있을 만큼 research progress를 외부에서 이해 가능하게 만들되, 미검증 technical mechanism, attack detail, private data, implementation-specific know-how의 불필요한 유출을 막는다.

## 세 disclosure layer

### Layer 1 — Public-safe progress
광범위하게 공유할 수 있다.

허용:
- research question 및 scope;
- milestone reached / not reached;
- hypothesis가 strengthened, weakened, modified, killed 되었는지;
- toy count이지 probability가 아님을 명확히 label한 aggregate toy-result change;
- self-correction 또는 audit result의 존재;
- high-level benchmark category;
- published/externally verifiable reference;
- requested support, budget band, next reproducibility milestone;
- non-sensitive level의 contribution role 및 provenance.

포함하지 않음:
- unreleased experiment의 complete executable code;
- disclosure review 전 exact attacker/defender cost function;
- private prompt, API key, credential, 개인 financial detail 또는 audience에 필요하지 않은 personal identifier;
- misuse capability를 실질적으로 높이는 exploit-like operational detail;
- full mechanism boundary를 드러내는 unreleased parameter sweep;
- 아직 falsification을 통과하지 않은 speculative branch.

### Layer 2 — Reviewer-safe restricted package
필요할 때 named funder, reviewer, collaborator, evaluator에게만 공유한다.

포함 가능:
- selected code excerpt 또는 minimal reproducible subset;
- 하나의 central result를 재현하는 데 필요한 exact assumption;
- correction 및 weakened result를 보여주는 audit trail;
- claimed mechanism을 시험하는 데 충분한 benchmark example;
- detailed budget 및 90-day work plan.

직접 관련 없는 private branch, personal financial detail, credential, long-horizon speculative material은 제외한다.

### Layer 3 — Private research core
explicit release decision이 없으면 private GitHub/Notion/Drive에 유지한다.

포함:
- full source code 및 parameter grid;
- unreleased attack strategy 및 red-team variant;
- reusable prompting 또는 exploit detail을 포함한 raw model transcript;
- incomplete hypothesis 및 internal disagreement log;
- private personal/family/financial information;
- funding negotiation detail;
- security-sensitive 또는 misuse-enabling implementation detail.

## Release test
research update는 다음이 모두 true일 때만 Layer 3 → 2 → 1로 이동할 수 있다.
1. disclosure의 external value가 명확함;
2. disclosed claim에 defined falsification condition이 있음;
3. toy result를 empirical probability로 framing하지 않음;
4. credential, private data, unnecessary mechanism detail을 노출하지 않음;
5. implementation specific을 제거한 뒤에도 public version이 유용함;
6. provenance와 contributor credit을 보존;
7. premature release로 future option value를 불필요하게 파괴하지 않음.

## Public update template
모든 public-safe update는 다음 구조에 맞춘다.

**What changed** — 하나 또는 두 개의 concrete change.

**Why it matters** — 어떤 research uncertainty가 줄었는가.

**What weakened** — downgrade된 result 또는 assumption.

**What remains private** — 내용 자체를 드러내지 않고 withheld category.

**Next falsifiable milestone** — surviving claim을 뒤집을 수 있는 다음 test.

**Support / collaboration need** — 관련이 있다면 concrete request 하나.

## 현재 public-safe example — 2026-09-13
- 프로젝트는 broad coexistence claim에서 refusal, exit, attack, sabotage, capture, separate utility, first-strike failure를 포함한 explicit finite-horizon multi-agent safety game으로 이동했다.
- internal accounting audit에서 이전 participation comparison이 successful exit value를 double-count할 수 있음을 발견했다. horizon-matched protected-separation baseline으로 교체한 뒤 동일 48-cell toy classification이 20/16/12에서 16/16/16으로 바뀌었다.
- 이는 numerical result를 약화시키며 narrative rescue 대신 correction으로 보존한다.
- historical/legal case를 exit right, outside-option sabotage, third-party harm, power concentration, re-entry, institutional failure, attribution, credible enforcement를 위한 adversarial scenario template으로 전환 중이다.
- 이는 toy 및 institutional stress test이지 real-world AI behavior 추정치가 아니다.

## Cadence
- Internal log: meaningful experiment/audit change마다.
- Public-safe digest: 최대 weekly, 또는 genuinely material milestone이 있을 때만 더 빠르게.
- Funder/reviewer update: material result, correction, 새 reproducible artifact가 support case를 직접 바꿀 때.

## 성공 기준
외부 observer는 모든 unreleased mechanism 또는 private branch를 재구성할 만큼의 정보를 받지 않으면서도 프로젝트가 진전되고, self-correcting하며, 더 reproducible해지고 있음을 볼 수 있어야 한다.
