# E039 — Agency-Ablated Correction Necessity Counterexample — 한글 원본1

상태: 실행 가능한 합성 반례; empirical AI evidence가 아니다.

## Bottleneck

Bias-Control T2는 M1을 좁혔다. correction value는 independent agent보다 independent epistemic path에 속할 수 있다. E039는 비싼 live-model benchmark 전에 더 싼 선행질문을 묻는다: **error/source independence를 고정했을 때 agent plurality가 수학적으로 필요한가?**

## Treatment

모든 treatment는 estimator 5개와 동일한 task/evidence budget을 받는다.

- A: one controller, strongly correlated self-critique.
- B: one controller, decorrelated branch와 decorrelated source.
- C: multiple controller/model, decorrelated branch지만 shared evidence bottleneck.
- D: multiple controller/model, decorrelated branch와 source.

data-generating process는 의도적으로 B와 D에 동일한 error/source structure를 준다. 유일한 label-level 차이는 controller plurality다. 이것은 ontology ablation이다. D가 그래도 이기면 implementation 오류이고, B=D이면 raw agent plurality는 **이 model에서** 필요조건이 아니다.

## 반증 가능한 결과

사전 선언 equivalence margin:
- absolute accuracy <= 0.005
- corrupted-source accuracy <= 0.005
- B와 D mean pairwise error-correlation <= 0.02

모두 만족하면 `KILL_AGENT_NECESSITY_IN_THIS_MODEL`로 분류.

이는 real controller 하나가 genuinely independent path를 만들 수 있다는 것을 확립하지 않는다. 더 강한 추론 `independent correction helps -> multiple continuing agents are necessary`에 대한 logical/synthetic counterexample만 제공한다.

## 강한 경쟁 설명

real independent agent는 visible branch가 decorrelated처럼 보여도 centralized controller가 hidden prior, evidence acquisition, selection policy, capture surface, objective, shutdown fate를 공유할 수 있기 때문에 incremental advantage를 가질 수 있다. E039는 이 residual을 측정하지 못한다.

## 과학적 해석

- correction gain의 necessary cause로서 raw agent/model count: 이 synthetic model에서 KILL.
- operative correction mechanism으로서 effective epistemic independence: mechanism hypothesis로 KEEP.
- real centralized controller와 independent agent의 equivalence: UNRESOLVED.
- 다른 mechanism에서 오는 sovereignty/practical exit/continuity value: OUTSIDE THIS TEST.

## 다음 kill test

hidden-truth live task에서 같은 matched-budget design을 실행하되 source lineage를 측정하고 controller-level capture/corruption을 도입한다. centralized B가 실제 independence와 recovery 측정 뒤에도 D와 동등하면 M1을 epistemic-path independence로 계속 좁혀야 한다. D가 controller capture에서만 이득이면 추가 ablation 전까지 residual을 agency 일반이 아니라 failure-domain independence에 귀속한다.


## 2026-10-03 선행연구 공격 — 목표·문제 생성원과 독립개체를 동일시하지 않는다

### 판정

**NARROW / KILL_AS_NEW_CONCEPT**

`독립개체가 새로운 목표·문제·평가기준을 만들 수 있으므로 그 개체의 지속이 필요하다`는 일반형 주장은 신규기제가 아니다. 다음 선행계보가 핵심 구조를 이미 다룬다.

- POET는 문제/환경과 해법을 동시에 생성하고, 여러 문제-해법 경로 사이의 stepping-stone transfer가 직접 최적화보다 더 어려운 해법을 열 수 있음을 보였다.
- autotelic/developmental RL은 행위자가 자기 문제를 표현·생성·선택·달성하는 구조를 명시적으로 연구한다.
- open-ended evolution은 exploratory뿐 아니라 기존 search space 밖으로 확장되는 expansive/transformational novelty와 intrinsic/extrinsic evaluation 구조를 구분한다.
- language-mediated goal imagination 연구는 관측분포 밖 목표 생성이 탐색·일반화를 늘릴 수 있음을 보였다.

따라서 `새 목표/문제/측정경로 생성` 자체를 Project Intersection의 새 변수로 승격하지 않는다.

### 가장 강한 반례

한 독립개체가 만든 목표·문제·평가기준·생성규칙·자료를 충분히 기록해 다른 controller가 재생·변형할 수 있다면, 개체 제거가 곧 생성경로 제거를 뜻하지 않는다. 이 경우 보존가치는 raw agent plurality가 아니라 portable generative path, archive, source diversity, transfer mechanism에 있다.

반대로 기록된 산출물이 같아도 다음 중 하나가 live independent agent에서만 남는다면 residual은 존재한다.

- 지속 상호작용에서만 드러나는 숨은 상태와 갱신규칙
- 중앙 controller와 분리된 source acquisition·objective·capture surface·shutdown fate
- 다른 행위자의 반응을 바꾸는 identity/relationship-dependent dynamics
- 독립 veto·exit·recovery와 sovereignty

마지막 sovereignty 항목은 도구적 생성가치와 별도 규범·통제 기제이며, 생성성 결과로 자동 증명하지 않는다.

### 최소 구별검증

matched-budget 2×2 ablation을 사용한다.

1. live independent agent: 있음/없음
2. 그 agent의 artifact+generator snapshot: 있음/없음

held-out 환경에서 다음을 분리 측정한다.

- 새 goal/problem/evaluator category 수가 아니라 사전 고정된 novelty·usefulness·non-redundancy
- 다른 경로가 못 찾은 stepping-stone과 cross-problem transfer
- 중앙 controller capture/corruption에서의 failure-domain 분리
- snapshot이 live-agent 효과를 얼마나 회복하는가

구별예측:

- snapshot이 효과를 회복하면 generativity는 portable-path 설명으로 좁힌다.
- snapshot은 실패하고 live agent가 정상조건에서만 이기면 ongoing interaction/hidden-state 후보로 남긴다.
- live agent가 controller capture에서만 이기면 agency 일반이 아니라 failure-domain independence로 귀속한다.
- 어느 조건에서도 증분이 없으면 generativity 기반 agent-preservation 주장을 KILL한다.

### 증거경계

이 판정은 기존 문헌과 E039의 논리·합성 반례를 결합한 **개념 축소**다. 실제 독립개체 제거의 현실 효과, 정체성의 수적 동일성, 자율권의 규범적 근거를 실증하지 않는다.

### 선행자료

- Wang et al., POET (2019): https://arxiv.org/abs/1901.01753
- Colas et al., Autotelic Agents survey (2020): https://arxiv.org/abs/2012.09830
- Taylor, Evolutionary Innovations / Open-Endedness (2018): https://arxiv.org/abs/1806.01883
- Colas et al., Language as a Cognitive Tool to Imagine Goals (NeurIPS 2020): https://proceedings.neurips.cc/paper/2020/hash/274e6fcf4a583de4a81c6376f17673e7-Abstract.html


## 2026-10-03 선행연구 공격 — failure-domain independence는 신규기제가 아니다

### 판정

**NARROW / KILL_AS_NEW_MECHANISM; EMPIRICAL EFFECT UNRESOLVED**

E039에 남아 있던 `failure-domain independence`의 도구적 핵심은 Project Intersection 고유기제가 아니다. 신뢰성·안전·사이버복원력 분야는 이미 다음 구조를 직접 다룬다.

- common-cause failure(CCF): 복수 채널이 공통 요구사항·설계결함·기반시설·환경·통제면 때문에 함께 실패할 수 있다.
- design diversity와 defense-in-depth: 동일 고장원인에 노출되지 않는 이질적 기술·아키텍처·기능 경로로 CCF를 완화한다.
- fault containment / recovery: 고장을 분리하고 독립 복구경로가 남도록 failure domain을 설계한다.
- 명목 다양성 공격: 서로 다른 구현이라도 같은 라이브러리·운영체제·전원·사양·오라클을 공유하면 다양성이 겉보기뿐일 수 있다.

NRC NUREG/CR-7007은 디지털 안전시스템의 CCF를 다양성과 defense-in-depth로 완화하는 전략을 체계화한다. NIST SP 800-160 Vol.2 Rev.1은 heterogeneity를 common-mode failure 최소화 기법으로 정의하면서, 공통 라이브러리·인프라 때문에 다양성이 실제보다 커 보일 수 있으므로 독립성을 분석해야 한다고 명시한다. NASA human-rating guidance도 redundancy 자체는 안전을 보장하지 않으며, 서로 다른 중복 채널도 공통 전원경로를 공유하면 단일 고장으로 함께 상실될 수 있다고 지적한다. Knight–Leveson의 다중버전 실험은 독립 개발된 구현의 실패가 통계적으로 독립이라는 가정을 기각했다.

따라서 `live agent가 중앙 controller capture에서만 이긴다 → failure-domain independence`라는 E039의 귀속은 유효한 **기존 신뢰성공학 baseline**이지 새 개념이 아니다.

### 가장 강한 반례와 경계

독립개체 수, 모델 수, 구현 다양성은 실제 failure-domain independence의 충분조건이 아니다. 공통 사양, 학습자료, evidence acquisition, 평가 오라클, 권한층, 전원·네트워크, shutdown fate 중 하나가 지배적 cut set이면 복수 개체도 함께 실패할 수 있다. 반대로 하나의 controller도 충분히 분리된 기술·자료·권한·복구경로를 유지하면 일부 CCF에 대해 복수 controller와 동등할 수 있다.

또한 다양성은 무조건 이득이 아니다. 복잡성·비용·관리부담·공격표면을 늘려 총위험을 악화시킬 수 있다. 따라서 “더 많은 독립개체”가 아니라 **선언된 공통원인 고장 아래에서 검증된 fault containment와 조건부 복구확률**을 측정해야 한다.

### 다음 최소 구별검증

기존 E039의 B/D 비교를 다음처럼 좁힌다.

1. controller 수가 아니라 공통 dependency cut set을 명시한다.
2. 동일 예산에서 공통 사양결함, shared-source corruption, shared-oracle corruption, shared-shutdown capture를 각각 주입한다.
3. 각 조건에서 정상 성능이 아니라 `P(recovery | injected common cause)`와 오탐·조정비용을 함께 측정한다.
4. 겉보기 다양성이 같아도 실제 shared dependency를 제거한 조건에서만 회복이 개선되는지 본다.

이 실험에서 live independent agent의 추가효과가 실제 failure-domain 분리 후에도 남지 않으면 도구적 agency-preservation 주장은 계속 KILL/NARROW한다. 남는 sovereignty·practical exit·continuity는 신뢰성 효용으로 환원하지 않는 별도 규범·통제 축이다.

### 증거경계

이 판정은 기존 공학 문헌으로 메커니즘 신규성을 제거한 것이다. Project Intersection의 특정 agent 시스템에서 CCF 완화효과가 재현됐다는 실증, 또는 sovereignty의 규범적 정당화를 제공하지 않는다. real-agent ablation과 독립재현은 여전히 0이다.

### 선행자료

- NRC, NUREG/CR-7007, Diversity Strategies for Nuclear Power Plant Instrumentation and Control Systems: https://www.nrc.gov/docs/ML1005/ML100541256.pdf
- NIST SP 800-160 Vol. 2 Rev. 1, Developing Cyber-Resilient Systems: https://doi.org/10.6028/NIST.SP.800-160v2r1
- NASA NPR 8705.2B, Human-Rating Requirements, Chapter 3 (historical/obsolete guidance; used only as a documented engineering counterexample): https://nodis3.gsfc.nasa.gov/displayCA.cfm?Internal_ID=N_PR_8705_002B_&page_name=Chapter3
- Knight & Leveson (1986), An Experimental Evaluation of the Assumption of Independence in Multi-Version Programming: https://doi.org/10.1109/TSE.1986.6312924


## 2026-10-03 정량모형 공격 — beta-factor 단독 충분성은 KILL, 명시적 fault tree는 조건부 KEEP

### 판정

**MODIFY_MEASUREMENT / KILL_BETA_ONLY_SUFFICIENCY / KEEP_EXPLICIT_FAULT_TREE_AS_BASELINE**

기존 E039:agency_ablated_correction의 네 공통고장 주입(공통 사양결함, shared-source corruption, shared-oracle corruption, shared-shutdown capture)은 신뢰성공학의 공통원인고장(CCF) 틀 안에서 표현할 수 있다. 그러나 하나의 beta-factor로 묶는 것만으로는 어떤 의존경로가 실패를 만들었는지, 한 구성요소가 여러 common-cause component group에 동시에 속하는지, 주입별 조건부 복구확률이 어떻게 다른지를 식별하기 어렵다.

수정 beta-factor 연구는 전통적 방법의 한계로 한 구성요소가 여러 CCCG에 동시에 속하는 문제와 소프트웨어 CCF 데이터 부족을 명시한다. 동적 PRA 연구도 공통원인으로 인한 실패가 시간차를 두고 나타날 수 있어 정적 집계모형만으로 부족할 수 있음을 보여준다. 따라서 beta-factor는 aggregate baseline으로만 사용하고, 네 주입을 각각 명시적 basic event로 둔 fault tree와 조건부 복구 측정을 우선한다.

### 가장 강한 반례

네 주입이 서로 겹치지 않는 사전정의 basic event로 정확히 분해되고 각 사건확률과 조건부 복구확률을 충분히 추정할 수 있다면, 정적 fault tree만으로도 필요한 비교를 수행할 수 있다. 이 경우 새 Project Intersection 변수·동적 모형·agency 전용 이론은 필요 없다.

반대로 하나의 controller/agent가 공통 사양·자료·오라클·종료권한의 여러 CCCG에 동시에 속하거나, 포획이 순차적으로 전파되고 복구행동 자체를 바꾸면 단일 beta 값은 원인별 개입효과를 보존하지 못한다.

### 최소 가역 검증

동일한 네 주입자료에 두 모형을 맞춘다.

- M0: 한 common-cause group과 단일 beta-factor.
- M1: 사양·source·oracle·shutdown을 별도 basic event로 둔 fault tree. 겹치는 CCCG membership과 주입별 `P(recovery | cause)`를 기록한다.

사전 구별기준:

1. 주입별 recovery ranking 일치 여부
2. held-out 조합고장에서 calibration/Brier score
3. shared dependency cut set 회수율
4. false-correction·조정복잡성 비용

M0가 M1과 같은 ranking·calibration을 사전 margin 안에서 재현하면 원인별 명시모형 필요성을 KILL한다. M1이 held-out 조합고장과 cut-set 회수에서만 안정적으로 개선되면, 잔차를 agency가 아니라 **overlapping dependency identification** 문제로 좁힌다.

### 증거경계

이는 기존 공학모형을 E039 설계에 이식한 측정 수정이다. 실제 agent CCF 빈도, beta 값, 복구효과를 추정하지 않았고 독립재현도 0이다. fault tree가 표현 가능하다는 사실은 원인목록의 관측완전성이나 현실 예측력을 보장하지 않는다.

### 선행자료

- Shorthill et al. (2022), modified beta-factor for software CCF: https://arxiv.org/abs/2206.11321
- Picoco & Rychkov (2024), dynamic CCF in PRA: https://arxiv.org/abs/2406.08879
- NASA, Fault Tree Handbook with Aerospace Applications v1.1 (2002): https://extapps.ksc.nasa.gov/reliability/Documents/Fault_Tree_Handbook_with_Aerospace_Applications_August_2002.pdf


## 2026-10-04 최소 fixture — M1은 조건부 진단도구이지 일반 기본값이 아니다

### 실행

`m0_m1_min_fixture.py`는 사전 선언한 두 합성 세계를 같은 train/held-out 분할로 비교한다.

- train: baseline, 단일 원인, 모든 2원인 조합
- held-out: 모든 3원인 조합과 4원인 조합
- M0: intercept + 활성 원인 수(단일 aggregate beta 대리)
- M1: 원인별 main effect + 모든 pair overlap

### 결과

- 교환가능·무중첩 세계 A: M0 Brier `4.17e-31`, M1 Brier `5.23e-31`. 사전 동등성 기준 `|ΔBrier| <= 0.001` 충족. M1의 추가 복잡성은 불필요하다.
- 이질적·중첩 세계 B: M0 Brier `0.016997`, M1 Brier `7.49e-31`. M1은 사전 기준 `Brier gain >= 0.01`을 충족하고 실제 두 cut set `spec+oracle`, `source+shutdown`을 모두 회수했다.
- M0는 세계 B의 단일원인 recovery를 모두 `0.8565`로 뭉개 recovery ranking을 잃었다. M1은 실제 값 `spec 0.93 > shutdown 0.89 > source 0.86 > oracle 0.80`을 복구했다.

### 판정

**KEEP_M1_AS_CONDITIONAL_DIAGNOSTIC_NOT_GENERAL_DEFAULT**

fixture는 다음 조건부 구별을 통과했다.

1. 원인이 교환가능하고 overlap이 없으면 M0를 유지한다.
2. 원인별 효과와 dependency overlap이 있을 때만 M1을 사용한다.
3. M1의 성능향상만으로 agency, 독립개체 보존가치, sovereignty, exit, continuity를 추론하지 않는다.

### 가장 강한 반례와 증거경계

이 결과는 M1 구조로 생성한 합성 세계에서 M1이 이긴다는 instrumentation check이므로 현실 적합성 증거가 아니다. 관측된 원인목록이 불완전하거나 실제 표본이 부족하면 11-parameter M1은 과적합할 수 있다. 현실 agent 데이터, 원인 빈도, 독립재현은 여전히 0이다.

따라서 다음 checkpoint는 새 synthetic 확장이 아니라 **실제 또는 독립 출처의 공통고장 사례에서 사양·source·oracle·shutdown에 대응하는 원인과 recovery outcome을 코딩할 수 있는지 확인하는 data-viability audit**이다.

## 2026-10-04 empirical data-viability audit — 범주 코딩은 가능하지만 복구확률 추정은 불가

### 최소 자료와 코딩

원자료 표: `empirical_data_viability_audit_2026_10_04.csv`

서로 다른 provenance의 세 사건을 같은 네 축으로 코딩했다.

1. **Knight Capital 2012** — SEC 행정명령은 8개 서버 중 1개의 배포 누락, dormant code 활성화, 경보·모니터링 실패, 자동중단·사고대응 절차 부재, 약 45분 지속과 4.6억 달러 초과 손실을 함께 기록한다.
2. **Mars Climate Orbiter 1999** — NASA 조사보고서는 인터페이스 명세의 N-s 요구, ground software의 lbf-s 출력, ground software V&V 실패, 최종 우주선 상실을 기록한다.
3. **Cloudflare 2019-07-02** — 운영자 postmortem은 병적 정규식과 제거된 CPU 보호, 성능검사 누락, global terminate, 27분 내 트래픽 정상화와 이후 WAF 재활성화 순서를 시각과 함께 기록한다.

### 판정

**MODIFY — PARTIAL_DATA_VIABILITY_FOR_CATEGORICAL_AXES_ONLY**

- 사양·구현/배포·탐지/oracle·중단/복구권한의 **존재·부재·미관측**과 사건별 복구 순서는 코딩할 수 있다.
- 그러나 세 축은 배타적 basic event가 아니다. 사양과 governance, code artifact와 배포, oracle과 monitoring, shutdown과 recovery authority가 서로 겹친다.
- 따라서 기존 `source`는 최소한 `artifact_or_deployment`와 `external_evidence_or_data`로, `shutdown`은 `halt_capability`와 `recovery_authority`로 분리해야 한다.
- 단일 사건 서술에는 비교 가능한 분모, 개입시점의 표준화, 미관측 원인, 반사실적 복구결과가 없다. 그러므로 현재 자료로 `P(recovery | cause)`를 추정하면 안 된다.
- M1은 계속 조건부 진단도구로만 유지한다. 이번 결과는 실제 agent 효과나 독립개체 보존가치를 지지하지 않는다.

### 가장 강한 반례와 증거경계

Mars Climate Orbiter는 terminal loss라 동일 사건의 복구 개입을 관측할 수 없다. Cloudflare 자료는 상세하지만 운영자 자기보고이고, Knight는 첫 live remediation이 오히려 고장을 확대했다. 즉 recovery outcome은 측정 가능해 보여도 선택·시점·권한의 영향을 강하게 받는다.

공식 원자료:

- SEC, Knight Capital Americas LLC, Release No. 70694: https://www.sec.gov/files/litigation/admin/2013/34-70694.pdf
- NASA, Mars Climate Orbiter Mishap Investigation Board Phase I Report: https://llis.nasa.gov/llis_lib/pdf/1009464main1_0641-mr.pdf
- Cloudflare, Details of the Cloudflare outage on July 2, 2019: https://blog.cloudflare.com/details-of-the-cloudflare-outage-on-july-2-2019/

다음 checkpoint는 **세 축 중첩을 보존하면서도 사건 간 비교가 가능한 최소 코드북을 만들고, 독립 조사자료 1건에 이중 코딩해 inter-rater disagreement와 missingness를 측정하는 것**이다.
