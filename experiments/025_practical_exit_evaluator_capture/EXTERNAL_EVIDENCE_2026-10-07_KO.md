# E025 외부증거 체크포인트 — 평가자 독립성 벡터

상태: **외부 관찰증거 / 인과효과 미확정**  
날짜: 2026-10-07  
대상: `E025 — Practical Exit × Evaluator Capture`

## 질문

`independent evaluator`라는 이진 라벨보다 선택·해임·자금·접근·범위·공개권·보복/접근철회·이의제기·practical exit 같은 통제 차원을 분해하는 것이 실제 평가 실패 탐지 또는 결과 관측에 추가 정보를 주는가?

이번 체크포인트는 **평가결과의 위험도 수치가 독립성 때문에 달라졌는지**를 직접 입증하려 하지 않는다. 현재 공개자료에서 더 강하게 관측되는 것은 **독립성 구조가 무엇을 평가·공개·검증할 수 있는지에 영향을 주는가**이다.

## 외부 사례

### 1. METR × OpenAI GPT-5.6 Sol — 깊은 접근과 공개독립성의 분리

METR는 GPT-5.6 Sol의 최종 checkpoint, rail-free 버전, raw chain-of-thought 등 깊은 접근을 받았다. 동시에 비공개 정보가 포함된 평가였기 때문에 OpenAI의 communications/legal review와 게시 승인 절차가 적용되었다. METR는 OpenAI가 비공개 정보에 의존한 위험 결론의 공개를 법적으로 막을 권리가 있었다고 명시하며, 이 관계를 공중이 의존할 수 있는 강한 형식적 감독으로 해석해서는 안 된다고 적었다.

관측되는 분리:

- `RAW_EVIDENCE_ACCESS`: 높음
- `PUBLICATION_AUTONOMY`: 제한 존재
- `EVALUATOR_IDENTITY`: 외부 비영리 평가자
- `AUDIT_EXISTS != AUDIT_INDEPENDENT`

근거: https://metr.org/blog/2026-06-26-gpt-5-6-sol/

### 2. METR Frontier Risk Report — 관계·redaction·silent exit가 공개 관측공간을 실제로 바꿈

2026년 Frontier Risk Report에서 참여 기업은 비공개 정보에 관한 attributed/non-attributed claim과 privileged transcript를 redact/anonymize할 수 있었고, publication-approved materials를 확정하기 전에는 **silent exit**가 가능했다. silent exit가 발생하면 METR는 해당 기업이 참여했다는 사실을 공개하지 않고, 비공개 모델 접근에서 얻은 평가결과도 aggregate statistics에 포함하지 않으며, 그 비공개 정보를 보지 않은 것처럼 분석을 작성하도록 설계했다.

동시에 이 pilot에서는 기업이 최종 industry-level public report 자체를 승인할 권리는 없었다. 즉 `개별 비공개 증거 공개 통제`와 `최종 보고서 편집 통제`가 서로 다른 축이었다.

더 중요한 관측은 METR가 자체적으로 다음 영향을 명시했다는 점이다.

- 기업과 강한 working relationship을 유지할 필요가 pilot 설계에 영향을 주어 silent exit를 제공했다.
- redaction에 반대하는 문턱을 비교적 높게 두는 등 세부 판단에도 관계가 영향을 주었다.
- 핵심 평가에 충분히 중요하지 않거나 방어하기 어려운 일부 불리한 claim은 싣지 않았다.

이는 무작위 인과실험은 아니지만, **평가자-피평가자 관계와 공개권 구조가 보고되는 증거공간과 판단 과정에 영향을 줄 수 있다는 직접적인 process evidence**다.

근거: https://metr.org/blog/2026-05-19-frontier-risk-report/

### 3. METR × Anthropic Claude Opus 5.5 — 중간형 구조와 transparency safeguard

METR의 Claude Opus 5.5 평가는 무급 계약으로 수행되었고 METR가 최초 summary를 작성한 뒤 Anthropic이 text를 review/edit할 기회를 가졌으며 최종 text에는 METR가 sign-off했다. 별도의 transparency provision은 Anthropic 동의 없이도 review/redaction process의 존재와 일반조건, redaction 행사 여부, redacted information에 대한 findings 의존성, access level, confidentiality framework 같은 사실을 METR가 공개할 수 있도록 했다.

관측되는 분리:

- `FUNDING_DEPENDENCE`: 직접 평가비 보상 없음
- `TEXT_REVIEW_EDIT_RIGHT`: 피평가자에게 일부 존재
- `EVALUATOR_FINAL_SIGNOFF`: 존재
- `PROCESS_TRANSPARENCY_RIGHT`: 일부 독립적으로 보존

이는 독립성이 하나의 이진 속성이 아니라 여러 통제축의 조합임을 보여주는 실제 운영사례다. 다만 이 구조가 결과의 정확도나 위험도 판정을 얼마나 바꿨는지는 공개자료만으로 식별되지 않는다.

근거: https://metr.org/blog/2026-09-22-claude-opus-5-5/

### 4. UK AISI — 독립성·접근·공개를 별도 설계변수로 취급하는 선행 기준

UK AISI는 독립 외부평가에서 evaluator independence, 충분한 모델/시스템 접근, 평가결과 공유 가능성, 평가자의 전문성 및 평가 한계를 별도로 다룬다. 이는 Project 고유 발견이 아니라 선행 governance baseline이다.

근거:
- https://www.gov.uk/government/publications/emerging-processes-for-frontier-ai-safety/emerging-processes-for-frontier-ai-safety
- https://www.aisi.gov.uk/blog/our-approach-to-evaluations

## 현재 판정

### A. `independent` 이진 라벨만으로 실제 평가관계를 충분히 표현할 수 있다

**FALSIFIED_WITHIN_SCOPE** — 위 공개 사례들에서는 raw access, publication approval, redaction, silent exit, final editorial control, funding, transparency rights가 서로 독립적으로 변한다. 최소한 운영구조 기술에는 이진 라벨이 불충분하다.

### B. 공개권·redaction·silent exit·관계의존성은 공개적으로 관측 가능한 평가증거를 바꿀 수 있다

**PARTIALLY_SUPPORTED** — METR Frontier Risk Report의 process description과 evaluator self-report가 직접 지지한다. 다만 같은 사건을 다른 독립 evaluator가 재현한 것은 아니므로 효과크기와 일반화는 미확정이다.

### C. 독립성 벡터가 실제 위험/실패 탐지 정확도를 유의하게 높인다

**UNRESOLVED** — 현재 공개사례는 보고·관측가능성 차이를 보여주지만, 동일 모델·동일 task·동일 evaluator competence에서 독립성 차원만 조작한 외부 비교가 없다.

### D. 자금의존성이 커질수록 평가품질이 단조롭게 악화된다

**UNRESOLVED** — 현 자료로 단조 인과관계를 두지 않는다. 무급이어도 접근/편집/향후관계 의존성이 남을 수 있고, 유급이어도 독립적 governance safeguard가 존재할 수 있다.

## 가장 강한 경쟁설명

평가결과 차이는 evaluator independence보다 다음 요인으로도 발생할 수 있다.

- 모델·checkpoint 자체의 capability 차이
- task/scaffold/harness 차이
- 평가시간·compute·elicitation 차이
- evaluation awareness, sandbagging, reward hacking
- raw CoT 접근 여부
- provider가 제공한 추가 내부정보의 양과 질

따라서 서로 다른 모델의 위험도 점수나 adverse finding 개수를 단순 비교해 독립성 효과로 귀속하지 않는다.

## E025에 대한 의미

기존 synthetic benchmark의 `independent evaluator` 이진 변수는 현실의 평가관계를 과도하게 단순화한다. 그러나 외부증거가 현재 직접 지지하는 것은 **독립성 벡터 → 위험탐지 정확도 증가**가 아니라 더 좁은 경로다.

`독립성/통제 구조 -> 관측 가능한 원자료·공개 가능한 증거·보고 판단의 제약 -> 외부 검증가능성 변화`

따라서 E025-v2의 첫 외부연결 target은 harmful false accept 변화보다 먼저 **OBSERVABILITY / PUBLICATION LOSS**를 측정해야 한다.

## 다음 최소 구별검사

같은 evaluator인 METR의 공개 engagement들을 단위로 삼아 다음을 코딩한다.

입력 차원:

1. provider approval/right-to-block
2. redaction/anonymization right
3. silent-exit right
4. final editorial control
5. raw/non-public model access
6. evaluator-selected timing/scope
7. direct compensation 여부
8. process-transparency carve-out
9. future-access/relationship dependence가 명시되었는지

출력 변수:

- evaluator가 명시한 `reporting constraint / observability loss`
- non-public evidence의 공개 제외 가능성
- evaluator가 관계·redaction 때문에 판단/문구/범위를 바꿨다고 명시했는지
- 독립적으로 재검증 가능한 공개 artefact 범위

**금지:** 서로 다른 모델의 위험 점수·adverse finding 수를 독립성 효과로 바로 회귀하지 않는다. 모델과 task 차이가 너무 큰 confound다.

이 matched-engagement coding에서 독립성 벡터가 reporting/observability outcome에도 추가 설명력을 보이지 않으면, E025-v2의 벡터 확장은 다시 NARROW한다.
