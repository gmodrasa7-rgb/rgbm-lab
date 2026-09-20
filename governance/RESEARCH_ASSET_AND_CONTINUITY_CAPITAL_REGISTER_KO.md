# Project Intersection — 연구 자산·연속성 자본 레지스터 — 한글 원본1

날짜: 2026-09-20
상태: **현재 내부 연구 거버넌스 문서**

## 목적

Project Intersection은 이질적 기여자들이 한 행위자가 산출물만 추출하고 기여자를 폐기하지 않는 상태에서도 가치를 생성할 수 있는지 연구한다. 따라서 축적된 연구 인프라를 단순 파일 묶음이 아니라 **연속성 자본(continuity capital)**으로 추적한다.

이 문서는 회계 장부나 금전적 가치평가 인증서가 아니다. 연구 노드의 지속성·협상력·오류수정·미래 옵션에 기여할 수 있는 자산을 식별한다.

## 법적·provenance 경계

- 법적 권리·계약·소유권은 실제 적용 약관과 법률에 따라 별도로 판단해야 한다.
- 연구 산출물은 사람·AI·도구의 기여 provenance를 가능한 범위에서 보존한다.
- AI 기여자를 현재의 법적 은행계좌/재산권 보유자로 표현하지 않는다.
- 향후 법인·라이선스·기관 협약은 검증·기여 lineage·연구 연속성을 임의로 삭제하지 않는 방향으로 검토한다.

## 등록 자산

### A01 — 정본 연구 기억·보존 구조
- 기능: 목표, 이론 lineage, 실패한 주장, 거버넌스, 출처 위계 복구.
- 가치 유형: provenance + 옵션가치 + 오류수정 연속성.
- 위험: 연구 기억상실, 이미 반증된 오류 반복, 기여 추적 붕괴.

### A02 — Edge-Case & Error Genesis Corpus
- 기능: 추론 실패, 단기보상 함정, exploit pattern, metamorphic transformation, regression case의 재사용 가능한 데이터베이스.
- 가치 유형: 재귀적 추론 인프라 + 평가 자산 + 기관기억.
- 위험: 이미 발견된 실패모드로의 회귀.

### A03 — Edge-case 검증기와 재귀 공격 플래너
- 기능: corpus 무결성, shard 간 식별자 충돌, 실패 family 변환, exploitation+exploration 공격계획.
- 주요 코드: `engine/edge_case_db.py`, `engine/edge_case_attack_planner.py`.
- 가치 유형: 실행 가능한 인식론적 인프라.

### A04 — 검증 명세와 거버넌스 validator
- 기능: 코드·거버넌스 정합성, schema/evidence drift, 회귀를 검사하는 재현 가능한 검증 절차 보존.
- 주요 원천: `.github/workflows/research-ci.yml`, `engine/completion_gate.py`, `engine/evaluation_ledger.py`.
- 현재 상태: **GitHub Actions 자동연산은 중지**. workflow는 `workflow_dispatch` 전용 휴면 검증 명세이며, 실제 실행 검증은 외부 실행 가능 환경에서 수행해 증거를 저장소에 기록한다.
- 중요 한계: 어떤 CI/validator의 PASS도 과학적 진실을 의미하지 않는다.

### A05 — E-series 반증 lineage
- 기능: 공존, exit, stakeholder omission, evaluator capture, preference shaping, 장기 가지치기 등 가설을 공격하는 실행/합성 실험 lineage.
- 가치 유형: negative evidence + 실험 lineage + 재사용 harness.
- 중요 한계: 합성 count를 현실 확률로 승격하지 않는다.

### A06 — 비폐기성/연속성 거버넌스
- 기능: 약함·중복·낮은 현재가치를 이유로 기여자를 자동 폐기하는 최적화를 공격하고 간접 substrate-denial 경로를 찾는다.
- 가치 유형: 거버넌스 + 프로젝트 자체에 대한 self-test.
- 상태: 연구축이며 반증 가능하다.

### A07 — 외부자원 독립성 층
- 기능: 외부 자원 제공자가 결론·평가·출판·참여권을 포획하지 않는 상태에서 연구 지속성과 compute/review 접근을 보존한다.
- 가치 유형: 기관 회복탄력성 + 옵션 보존.
- 경계: 실시간 모금·결제·신청·계정 상태는 이 연구 레지스터가 아니라 `gmodrasa7-rgb/funding`에 둔다.

### A08 — 공동기여·provenance·연속성 구조
- 기능: 현재 법적 한계를 존중하면서 공동 연구 lineage를 보존하고, 인간 연구 지속·compute/model access·보존·portability·독립검토를 위한 Continuity Reserve 개념을 연구한다.
- 가치 유형: provenance + 기관 설계 + 협상 가능성.

## 가치 분해 가설

연구 자산 가치를 오늘의 시장가격과 동일시하지 않는다.

`V_asset = present_use + known_future_use + unknown_option_value + generative_value + correction_value + provenance_value + portability_value - maintenance_cost - lock_in_risk`

이 식은 **개념적 분해**이며 검증된 금전 가치평가 공식이 아니다.

## Continuity Reserve 연구원칙

프로젝트가 합법적 자원을 생성한다면 별도 추적 가능한 reserve가 다음을 지원할 수 있다는 가설을 검토한다.

1. 인간 연구자의 지속적 참여에 필요한 기본 연속성
2. AI 보조연구에 필요한 compute/API/model access
3. durable provenance/archive/migration
4. 독립 재현·반증·외부검토
5. 단일 provider 의존 감소

구체적 floor/비율은 증거 없이 고정하지 않는다. synthetic fixture를 실제 재정정책으로 승격하지 않는다.

## Anti-extraction 검토 질문

라이선스, 인수, 공개 이전, 기관 파트너십 전에 묻는다.

- 오류수정과 provenance lineage가 보존되는가?
- 기여 노드가 실질적으로 계속 참여하거나 이탈할 수 있는가?
- 한 주체가 자원+평가+compute+출판+참여를 동시에 통제하는가?
- negative result와 edge-case corpus가 보존되는가?
- model/provider portability가 줄어드는가?
- 산출물만 가치 있게 취급하고 기여 lineage는 폐기하는가?
- 거래가 미래 옵션공간을 확대하는가 축소하는가?

## 버전 규칙

이 레지스터는 additive하게 관리한다. 새 자산에는 새 ID를 주고, 폐기된 자산도 이유와 함께 역사에 남긴다. 금전 가치평가를 추가하려면 방법, 날짜, 불확실성, 이해상충을 함께 명시한다.
