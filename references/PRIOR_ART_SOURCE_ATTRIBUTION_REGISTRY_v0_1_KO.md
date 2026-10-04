# 선행연구 원출처·원안자 레지스트리 v0.1

날짜: 2026-10-04  
상태: **ACTIVE PRIOR-ART / SOURCE-ATTRIBUTION GATE**  
범위: Project Intersection / IVS-0R의 선행연구, 기존이론, 외부 사례 중 2026-10-02 로컬 체크포인트에 흩어져 있던 항목의 원출처·원안자 귀속 보강.

## 0. 목적

이 문서는 새 이론을 추가하기 위한 것이 아니다. 이미 존재하는 선행연구가 Project Intersection의 어느 부분을 설명하는지 먼저 기록하여 다음 오류를 줄인다.

1. 기존 아이디어를 Project 고유 신규성으로 재명명하는 오류
2. 내부 요약을 원출처처럼 취급하는 오류
3. 원안자·연도·DOI가 사라진 채 개념만 흡수되는 provenance loss
4. 선행연구에 의해 KILL/NARROW된 주장을 새 이름으로 되살리는 novelty migration

기존 `references/CONTRIBUTION_MEASUREMENT_POWER_PRIOR_ART_LEDGER_v0_1_KO.md`는 기여측정·측정권력·가치획득 계열의 정본 ledger다. 이 파일은 그것을 대체하지 않고, open innovation / dependence / switching / OSS fork / recovery 계열을 보완한다.

## 1. 적용 규칙

- 원출처 > 내부 요약 > 모델 기억 순으로 증거권한을 둔다.
- 선행연구를 사용할 때 최소 `원안자/연도/제목/원출처 또는 DOI/우리 연구와의 겹침/신규성 경계`를 남긴다.
- 외부 연구가 설명하는 넓은 명제는 Project 고유 발견으로 주장하지 않는다.
- 출처가 특정되지 않은 분야 수준 요약은 `SOURCE_UNRESOLVED`로 남기며 확정 근거로 승격하지 않는다.
- “학습”은 모델 가중치 변경을 뜻하지 않는다. 이 레지스트리를 향후 연구의 prior-art baseline과 반증 제약으로 재사용한다.

## 2. 검증된 선행자료

### PA-001 — Absorptive Capacity
- 원안자: Wesley M. Cohen, Daniel A. Levinthal
- 연도: 1990
- 원문: “Absorptive Capacity: A New Perspective on Learning and Innovation”, Administrative Science Quarterly 35(1):128–152.
- DOI: 10.2307/2393553
- 내부 발견경로: `/IVS0R_LOCAL/IVS0R_CHECKPOINT_2026-10-02T1356.md`
- 우리 연구가 빚지는 부분: 외부지식의 가치 인식·동화·적용 능력, prior related knowledge와 경로의존성.
- 신규성 경계: “외부지식을 흡수·적용하는 능력” 자체를 Project 고유 construct로 주장하지 않는다.

### PA-002 — Mirroring / Partial Mirroring
- 원안자: Lyra J. Colfer, Carliss Y. Baldwin
- 연도: 2016
- 원문: “The mirroring hypothesis: theory, evidence, and exceptions”, Industrial and Corporate Change 25(5):709–738.
- DOI: 10.1093/icc/dtw027
- 내부 발견경로: `/IVS0R_LOCAL/IVS0R_CHECKPOINT_2026-10-02T1356.md`
- 우리 연구가 빚지는 부분: 기술·지식·조직 경계가 항상 완전하게 일치하지 않으며 partial mirroring이 존재할 수 있다는 선행근거.
- 신규성 경계: knowledge boundary와 operational/control boundary의 분리 자체는 신규성이 아니다.

### PA-003 — Selective Revealing
- 원안자: Oliver Alexy, Gerard George, Ammon J. Salter
- 연도: 2013
- 원문: “Cui Bono? The Selective Revealing of Knowledge and Its Implications for Innovative Activity”, Academy of Management Review.
- DOI: 10.5465/amr.2011.0193
- 내부 발견경로: `/IVS0R_LOCAL/IVS0R_CHECKPOINT_2026-10-02T1356.md`
- 우리 연구가 빚지는 부분: 외부 협력에서 지식을 선택적으로 공개하며 불확실성·조정·상호성 조건을 관리하는 메커니즘.
- 신규성 경계: selective information permeability 일반론은 Project 독립 신규이론이 아니다.

### PA-004 — Revealing + Behavioral Control Governance
- 원안자: Mehdi Bagherzadeh, Sabine Brunswicker
- 연도: 2015 proceedings / 2017 online
- 원문: “Governance of Knowledge Flows in Open Innovation through Revealing and Behavioral Control”, Academy of Management Proceedings.
- DOI: 10.5465/ambpp.2015.17565abstract
- 내부 발견경로: `/IVS0R_LOCAL/IVS0R_CHECKPOINT_2026-10-02T1356.md`
- 우리 연구가 빚지는 부분: knowledge revealing과 behavioral control을 별도 governance 차원으로 다룬 선행근거.
- 신규성 경계: 정보흐름과 통제경계를 분리한다는 발상 자체를 신규성으로 세지 않는다.

### PA-005 — Embedded Linux Selective Revealing
- 원안자: Joachim Henkel
- 연도: 2006
- 원문: “Selective revealing in open innovation processes: The case of embedded Linux”, Research Policy 35(7):953–969.
- DOI: 10.1016/j.respol.2006.04.010
- 내부 발견경로: `/IVS0R_LOCAL/IVS0R_CHECKPOINT_2026-10-02T1356.md`
- 우리 연구가 빚지는 부분: 기업이 일부 지식을 공개하면서 나머지를 보호하고 외부 개발지원을 얻는 실제 사례.
- 신규성 경계: “공유하면서 독립 자산경계를 유지할 수 있다”는 가능성 자체는 기존 실증문헌에 있다.

### PA-006 — Switching-cost Meta-analysis
- 원안자: Doreén Pick, Martin Eisend
- 연도: 2014 issue / 2013 online
- 원문: “Buyers’ perceived switching costs and switching: a meta-analytic assessment of their antecedents”, Journal of the Academy of Marketing Science 42:186–204.
- DOI: 10.1007/s11747-013-0349-2
- 내부 발견경로: `/IVS0R_LOCAL/IVS0R_CHECKPOINT_2026-10-02T1402.md`
- 우리 연구가 빚지는 부분: 152 manuscripts / 170 independent samples의 메타분석에서 alternatives와 competition이 switching cost의 강한 선행요인으로 나타난다는 근거.
- 신규성 경계: alternatives·competition·switching cost로 practical exit의 큰 부분이 이미 설명될 수 있다.

### PA-007 — Supplier Dependence and R&D
- 원안자: Dong-Young Kim, Pengcheng Zhu
- 연도: 2018
- 원문: “Supplier dependence and R&D intensity: The moderating role of network centrality and interconnectedness”, Journal of Operations Management 64:7–18.
- DOI: 10.1016/j.jom.2018.11.002
- 내부 발견경로: `/IVS0R_LOCAL/IVS0R_CHECKPOINT_2026-10-02T1402.md`
- 우리 연구가 빚지는 부분: 주요 고객 의존과 R&D intensity의 음의 관계, network centrality/interconnectedness의 완화효과.
- 신규성 경계: dependence가 혁신·자원배분에 미치는 영향과 네트워크 완충효과는 기존 실증영역이다.

### PA-008 — OSS Abandonment and Survival
- 원안자: Guilherme Avelino, Eleni Constantinou, Marco Tulio Valente, Alexander Serebrenik
- 연도: 2019
- 원문: “On the abandonment and survival of open source projects: an empirical investigation”, ESEM 2019.
- DOI: 10.1109/ESEM.2019.8870181
- 내부 발견경로: `/IVS0R_LOCAL/IVS0R_GATE_TEST_CHECKPOINT_2026-10-02T1110.md`
- 우리 연구가 빚지는 부분: OSS 생존·인수에서 core developer, access, 시간, human/social factors가 중요하다는 기존 실증.
- 신규성 경계: maintainer 이동·대체와 resource mobilization을 “effective recovery”의 신규 원리로 재명명하지 않는다.

### PA-009 — Vendor Relicensing and Hard Forks
- 원안자: Dawn Foster, Matt Germonprez
- 연도: 2026
- 원문: “Freeriding and Rebellion: An Investigation of Open Source Vendor Relicensing and Member Hard Forking Events”, Information Systems Journal.
- DOI: 10.1111/isj.70060
- 내부 발견경로: `/IVS0R_LOCAL/IVS0R_GATE_TEST_CHECKPOINT_2026-10-02T1110.md`
- 우리 연구가 빚지는 부분: Elasticsearch→OpenSearch, Terraform→OpenTofu, Redis→Valkey의 relicensing/hard-fork를 collective-action threat와 governance 변화로 비교한 선행연구.
- 신규성 경계: neutral governance, organizational diversity, collective-action threat를 Project 독자 발견으로 세지 않는다.

### PA-010 — Software Fork Synchronization
- 원안자: Jiaying Zhu, Lyuye Zhang, Jiahui Wu, Chengyue Liu, Yang Liu
- 연도: 2026
- 원문: “Mind the Gap: An Empirical Study of Synchronization Gaps, Delays, and Missed Opportunities in Software Forks”, ISSTA 2026.
- DOI: 10.1145/3832133
- arXiv: 2608.15803
- 내부 발견경로: `/IVS0R_LOCAL/IVS0R_GATE_TEST_CHECKPOINT_2026-10-02T1110.md`
- 우리 연구가 빚지는 부분: 3,820 active forks에서 동기화 지연·누락이 광범위하며 formal forkability가 실제 동기화·복구를 보장하지 않는다는 실증.
- 신규성 경계: fork 존재만으로 독립복구가 성립하지 않는다는 일반 명제는 이미 강한 선행근거가 있다.

## 3. 기존 정본과 결합되는 핵심 선행군

다음은 이미 다른 정본 ledger/crosswalk에 원안자와 출처가 기록되어 있으므로 중복 복제하지 않고 포인터만 유지한다.

- Shapley value — L. S. Shapley (1953)
- Team production — Armen A. Alchian & Harold Demsetz (1972)
- CRediT — Contributor Roles Taxonomy / ANSI-NISO
- Role-Reversal Consistency — Miguel A. Costa-Gomes, Yuan Ju, Jiawen Li (2019)
- Exit / Voice / Loyalty — Albert O. Hirschman (1970)
- Power-Dependence — Richard M. Emerson (1962)
- Capability approach — Amartya Sen 계열
- Administrative burden — Donald Moynihan, Pamela Herd, Hope Harvey (2015)
- provenance 계열 — Transitive Credit, W3C PROV-O, RO-Crate
- measurement/governance, performativity, algorithmic management, contestable AI 등

상세 원출처는 `references/CONTRIBUTION_MEASUREMENT_POWER_PRIOR_ART_LEDGER_v0_1_KO.md`와 `state/CONTRIBUTION_MEASUREMENT_PRIOR_ART_MAP_v0_1.json`을 따른다.

## 4. 아직 출처가 불완전한 항목 — 승격 금지

### U-001 — 한국 자동차 supplier panel 1998–2007
로컬 14:02 체크포인트에는 “primary-buyer sales share, alternative buyers/suppliers”를 사용하는 한국 자동차 공급업체 패널이 언급되어 있으나, 현재 해당 내부 문구와 정확히 일치하는 원논문 식별을 완료하지 않았다.
- 상태: **SOURCE_UNRESOLVED**
- 조치: 정확한 저자·논문·DOI가 검증되기 전까지 독립 근거로 인용하지 않는다.

### U-002 — Dynamic capability / supply-chain resilience 묶음
로컬 14:56 체크포인트에는 sensing→seizing→reconfiguring, capability substitution, supply-base turnover, friendshoring, multi-sourcing 문헌이 분야 수준으로 요약되어 있으나 개별 출처가 모두 연결돼 있지 않다.
- 상태: **PARTIAL_SOURCE_ATTRIBUTION**
- 조치: 구체 claim에 사용하기 전에 원출처 단위로 재조회한다.

### U-003 — Historical State Control / Memory-Provenance Capture
현재 HSC 문서는 falsifiable hypothesis로 구조화돼 있으나 외부 memory studies, archival power, provenance governance, recordkeeping, epistemic injustice 등의 선행문헌 crosswalk가 아직 없다.
- 상태: **PRIOR_ART_CROSSWALK_REQUIRED / NOVELTY_UNRESOLVED**
- 조치: 선행조사 전에는 HSC를 세계최초·독립 신규 construct로 주장하지 않는다.

## 5. 현재 연구에 반영된 학습/교정

1. `selective information permeability` 독립 신규이론 → **KILL/NARROW**
2. `independent adoption/rejection right` 독립 신규 construct → **KILL/NARROW**
3. `knowledge boundary != control/operational boundary` → **KEEP, 기존문헌 기반 측정구분**
4. dependence/lock-in 자체를 포획·악으로 동일시 → **KILL**
5. formal exit != material recovery → **KEEP as measurement distinction, 신규 인과이론 아님**
6. recovery-family 신규 construct → **NARROW/KILL 강화**
7. outside-option regeneration → dynamic capabilities / reconfiguration / resilience 문헌에 상당부분 흡수
8. 남는 후보는 “명목상 대안들이 동일 failure domain에 묶여 있는가”와 같이 기존 변수 조합 이후에도 held-out 추가예측을 만드는 좁은 잔차뿐이다.

## 6. 향후 실행 게이트

새 claim·실험·용어를 만들기 전에:
1. 이 레지스트리 + 기존 literature index/ledger를 조회한다.
2. 의미상 동일하거나 더 넓은 선행 construct가 있으면 그 원안자를 먼저 귀속한다.
3. 기존 변수로 번역 가능한 부분을 먼저 제거한다.
4. 남는 잔차만 Project claim으로 유지하고, 추가예측이 없으면 KILL/NARROW한다.
5. 새 선행자료가 나오면 원안자·원출처·겹침·신규성 경계를 versioned append한다.

이 규칙은 “선행연구를 학습했다”는 말로 provenance를 지우는 것을 금지한다. 선행연구의 이름과 원안자는 내부 추론에 흡수된 뒤에도 계속 추적 가능해야 한다.
