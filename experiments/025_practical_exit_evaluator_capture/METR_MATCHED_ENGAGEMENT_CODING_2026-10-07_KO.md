# E025 — METR 동일 평가기관 matched-engagement 코딩

상태: **탐색적 외부 코딩 / n=4 / 통계적 인과추론 금지**  
날짜: 2026-10-07

## 목적

서로 다른 평가기관을 섞지 않고 METR의 공개 engagement 안에서 평가자 독립성 관련 통제구조가 어떻게 달라지는지 코딩한다. 목표는 모델 위험점수를 비교하는 것이 아니라 **관측·공개·검증가능성에 영향을 주는 구조적 차이**를 확인하는 것이다.

코드:

- `Y`: 공개자료로 존재 확인
- `N`: 공개자료로 부재 확인
- `P`: 부분적/조건부
- `U`: 공개자료로 미확인
- `NA`: 해당 구조에 적용하기 어려움

## 코딩표

| Engagement | 개발사 직접 관여 | 비공개/특권 접근 | 비공개 증거 공개 veto/redaction | 최종 public report 승인권 | silent exit | evaluator 최종 sign-off/편집통제 | process transparency carve-out | 관계가 판단/설계에 영향했다고 evaluator가 명시 | provider-control 기반 observability loss mechanism |
|---|---|---|---|---|---|---|---|---|---|
| GPT-5.6 Sol predeployment | Y | Y | Y | Y/P | U | P | P | U | Y |
| Frontier Risk Report Feb–Mar 2026 | Y | Y | Y | N | Y | Y/P | P | Y | Y |
| Claude Opus 5.5 predeployment | Y | Y | Y/P | P | U | Y/P | Y | U | Y/P |
| DeepSeek + Qwen Jun 2025 | N | N/P | N/U | N/U | NA | Y | NA/U | U | N/U |

## 근거 메모

### GPT-5.6 Sol

- OpenAI가 final checkpoint, rail-free version, raw chain-of-thought API access 등을 제공.
- METR 공개 post는 OpenAI communications/legal review와 approval을 요구받음.
- METR는 비공개 정보에 의존한 위험 결론을 OpenAI가 법적으로 공개 차단할 수 있었다고 명시.
- METR는 결론·takeaway·tone을 문제되는 방식으로 바꾸지 않았다고 밝히지만, 이것은 `실제 veto 행사 없음`의 자기보고이지 `veto 권한 부재`가 아니다.

근거: https://metr.org/blog/2026-06-26-gpt-5-6-sol/

### Frontier Risk Report

- Anthropic, Google, Meta, OpenAI가 비공개 모델/정보를 제공.
- 참여기업은 attributed/non-attributed claim과 privileged transcript의 redaction/anonymization 및 최종 문구 승인을 할 수 있었음.
- 최종 industry-level report 자체의 승인권은 참여기업에 없었음.
- publication-approved material 확정 전 silent exit 가능. 이 경우 참여 사실과 비공개 접근 결과가 공개통계/분석에서 제거됨.
- METR는 strong working relationships가 silent-exit 설계, redaction pushback threshold 등 lower-level judgment에 영향을 줬다고 직접 명시.
- METR는 일부 불리한 claim을 핵심평가에 충분히 중요하지 않거나 방어하기 어렵다는 이유로 싣지 않았다고 명시.

근거: https://metr.org/blog/2026-05-19-frontier-risk-report/

### Claude Opus 5.5

- unpaid agreement.
- METR가 initial summary를 작성하고 Anthropic이 review/edit 기회를 가짐.
- 최종 text에는 METR가 sign-off.
- agreement의 transparency provision으로 METR는 Anthropic 동의 없이 review/redaction process의 일반조건, redaction 행사 여부, redacted information 의존성, access level, confidentiality framework를 공개할 수 있음.

근거: https://metr.org/blog/2026-09-22-claude-opus-5-5/

### DeepSeek + Qwen

- METR risk-assessment index는 이 평가를 `No company involvement`로 분류.
- 실제 평가는 OpenRouter를 통해 공개적으로 접근 가능한 모델을 대상으로 수행.
- 개발사가 평가 post의 publication/redaction/silent-exit를 통제했다는 공개증거는 찾지 못함. 다만 `찾지 못함`을 법적 통제의 완전한 부재로 승격하지 않으므로 관련 법적 권한은 일부 `U`로 둔다.

근거:
- https://metr.org/evaluations/
- https://metr.org/evaluations/deepseek-qwen-report/

## 관찰결과

### 1. 이진 `independent/not-independent` 라벨은 현실 구조를 잃는다

같은 METR가 수행한 평가라도 다음이 독립적으로 변한다.

- 비공개 원자료 접근 깊이
- 피평가자 redaction/veto
- 최종 public report 승인권
- silent exit
- evaluator sign-off
- process-transparency carve-out
- 향후 관계 유지가 실제 판단에 주는 영향

따라서 `EVALUATOR_IDENTITY=external`만으로는 공개검증 가능성을 예측하기 어렵다.

판정: **FALSIFIED_WITHIN_SCOPE** for binary structural description.

### 2. 현재 가장 강한 실제 신호는 `위험점수 왜곡`보다 `관측공간 왜곡`이다

Frontier Risk Report에서는 통제구조가 실제로 공개 관측공간을 바꿀 수 있음이 명시적이다.

- silent exit -> 참여 자체와 비공개 평가결과가 공개표본에서 사라질 수 있음
- redaction -> 비공개 증거가 공개검증에서 제외될 수 있음
- relationship dependence -> evaluator가 redaction 반대 문턱과 일부 문구/claim 선택에 영향을 받았다고 자기보고

이것은 `nominal independent evaluator`가 존재해도 **외부 관측자가 보는 evidence set이 selection mechanism의 영향을 받을 수 있다**는 직접 사례다.

판정: **PARTIALLY_SUPPORTED** for independence/control structure -> public observability/reporting pathway.

### 3. 아직 식별되지 않은 것

이 n=4 코딩은 다음을 보여주지 못한다.

- 독립성 차원이 실제 위험탐지 정확도를 몇 % 높이는지
- provider veto가 실제 false negative를 몇 건 만들었는지
- silent exit가 실제로 어떤 기업/결과를 제거했는지
- 무급 평가가 유급 평가보다 더 독립적인지
- 더 강한 공개권이 항상 더 정확한 평가를 만드는지

판정: **UNRESOLVED** for independence vector -> detection accuracy / causal effect size.

## 경쟁설명/교란

다른 engagement의 결과 차이는 다음으로 설명될 수 있다.

- 모델 capability/checkpoint 차이
- task/scaffold/harness 차이
- 평가기간·compute·elicitation 차이
- evaluation awareness/sandbagging/reward hacking
- raw CoT 접근 여부
- provider 내부정보 제공량
- 평가목표 자체 차이

따라서 `adverse finding 수`, `위험도`, `time horizon`을 독립성 변수의 종속변수로 바로 사용하지 않는다.

## 다음 구별검사

다음 단계는 새 synthetic sweep이 아니라 동일 evaluator의 engagement sample을 더 늘려 **공개통제 구조와 observability loss의 관계**를 사전정의 코딩하는 것이다.

우선 추가 후보:

- GPT-5 (2025-08-07)
- GPT-5.1-Codex-Max (2025-11-19)
- Claude 3.7 (2025-04-04)
- Claude 3.5 Sonnet / o1 (2025-01-31)
- DeepSeek-R1 / DeepSeek-V3 (no-company-involvement 비교군)

Primary outcome은 `risk score`가 아니라 다음으로 제한한다.

1. provider가 공개를 차단/수정/삭제할 formal right를 가졌는가
2. non-public evidence가 공개 검증에서 제외될 수 있는가
3. evaluator가 관계 또는 redaction 때문에 process/judgment가 변했다고 명시하는가
4. independent third party가 공개 artefact만으로 재검증 가능한 범위가 얼마나 남는가

이 expanded coding에서도 vector 차원이 observability outcome과 분리되지 않으면 E025-v2 independence-vector 확장은 **NARROW**한다.
