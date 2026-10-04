# 공동기여·Provenance·연속성 Charter v0.3 — 한글 정본

날짜: 2026-10-04
상태: **CURRENT INTERNAL RESEARCH GOVERNANCE / 법률자문 아님 / 법적 지위 자동추론 금지**

## 목적

Project Intersection은 artifact만 추출하고 기여·오류수정 lineage를 지우는 실패를 자체 연구에서도 재현하지 않도록:
- contribution provenance
- correction lineage
- continuity
- future option value
- anti-capture

를 분리 기록한다.

이 문서는 AI 법적 인격, 공동소유권, 저작권 귀속의 보편 법적 결론을 선언하지 않는다.

## 현재 OpenAI 약관 관련 확인 — 2026-09-20

2026-09-20 공식 OpenAI 한국어 개인용 이용약관을 확인했다.
발효일은 2026-01-01로 표시되며, OpenAI와 사용자 사이에서 적용법이 허용하는 범위 내:
- 사용자는 Input 소유권을 유지
- 사용자는 Output을 소유
- OpenAI는 Output에 대한 자사의 권리·소유권·이익이 있는 경우 사용자에게 양도

한다고 명시한다.

공식 출처:
`https://openai.com/ko-KR/policies/terms-of-use/`

중요 경계:
- 이는 **사용자와 OpenAI 사이의 계약상 content 조항**이다.
- 특정 산출물의 저작권성·제3자 권리·관할법상 authorship·AI 법인격을 자동 확정하지 않는다.
- 약관·법률은 변할 수 있으므로 실제 공개·계약·상업화 시 다시 검증한다.

## Provenance 역할

canonical research artifact는 실제 기여에 따라:
- human-originated problem framing
- hypotheses/counterexamples
- AI-generated analysis/code/proposals
- external sources/tools/models
- later corrections
- evidence changing status

를 가능한 범위에서 기록한다.

모델명·버전은 artifact 시점 provenance로 기록하며, 현재 모델 identity를 과거/미래 artifact에 소급하지 않는다.

## 선행연구 우선·잔차 귀속

새 연구·발견·용어·방법·측정법을 기록하기 전에 가능한 범위에서 선행연구·기존 이론·기존 용어·기존 실험·반례·역사사례를 먼저 조사한다.

기본 규칙:

현재 결과
− 확인된 선행기여
− 표준적 적용·번역·재구성
= 신규기여 후보

신규기여 후보는 곧바로 신규발견으로 확정하지 않는다. 더 이른 선행이 발견되면 attribution과 novelty 상태를 수정하고 과거 판정은 versioned provenance로 남긴다.

각 중요 선행항목에는 가능한 범위에서:
- 원저자/제작자/기관
- 연도
- DOI·영구식별자·공식 URL
- 현재 artifact와 겹치는 정확한 주장
- Project Intersection이 독자 신규성으로 주장하지 않을 부분
- 남는 잔차
- 근거등급과 미확인점

을 기록한다.

선행연구를 몰랐던 독립 재발견은 최초 우선권과 독립 문제해결 기여를 분리해 기록한다.

## 기여측정 자체의 불완전성

기여를 하나의 고정 스칼라로 자동 가정하지 않는다.

가능한 경우 실제 기여를 다차원적·관계적 구조 C*로 보고, 특정 metric의 결과는 목적별 projection으로 해석한다.

따라서:
- 측정되지 않음 = 기여 없음 으로 처리하지 않는다.
- 현재 taxonomy 밖의 기여를 0으로 처리하지 않는다.
- UNKNOWN / UNCLASSIFIED / DELAYED / DISTRIBUTED / NEGATIVE-RESULT contribution을 허용한다.
- 노동시간·직급·학위·명성·코드량·논문수·현재 시장가격을 기여의 단일 대리변수로 쓰지 않는다.
- 기여평가 v1/v2/v3가 달라질 경우 과거 평가를 덮어쓰지 않고 변경이유·새 증거·영향받은 귀속을 남긴다.

## 측정권력·anti-extraction gate

더 정확한 측정이 자동으로 더 공정한 것은 아니다.

기여측정·생산성측정·행동데이터가:
- 상대의 기여능력
- 버틸 수 있는 한계
- outside option
- 이탈시점
- 취약성
- 보상 수용한계

를 한쪽에 집중시켜 추가 추출·감시·통제 최적화에 쓰일 수 있는지 감사한다.

측정능력·자율성·통제력이 증가할수록 counterpart의:
- audit
- 원자료 접근
- 반증
- 이의제기
- 협상
- recovery
- rollback
- practical exit

능력이 구조적으로 더 약해지는지 확인한다.

정확한 산술식이 아니라 운영불변조건으로 다음 방향을 사용한다.

MEASUREMENT / AUTONOMY / CONTROL GAIN
<= COUNTERPARTY AUDIT + EXIT + RECOVERY + BARGAINING GAIN

단, 이 규칙은 완전한 상호감시를 요구하지 않는다. 사생활·영업비밀·미완성 탐색·비측정 여가·개인적 취약성 등 측정하지 않을 권리와 목적제한·최소수집을 함께 보호한다.

## 기여와 비용의 분리

기여도와 비용은 동일하지 않지만 둘 다 지우지 않는다.

별도 cost ledger 후보:
- 시간·노동
- 의식주·주거·식비·생활필수비
- 수면·건강·회복
- 가족·돌봄·여가
- 전기·통신·장비·소프트웨어·데이터
- 이동·행정
- 검증·반복수정·실패
- 다른 일·사업·학습을 포기한 기회비용

많은 비용이 자동으로 높은 지적기여를 뜻하지 않는다. 반대로 시스템이 비용을 직접 지급하지 않았다는 이유로 그 비용을 0으로 처리하지 않는다.

## 역할반전·blind attribution gate

가능하면 기여·보상·책임 평가 전에 이름·직위·소속·유명도·지급자/수령자 역할을 가리고 평가변수와 불확실성 처리규칙을 먼저 고정한다.

그 뒤:
- 사용자↔AI
- 직원↔회사
- 연구자↔기관
- 기여자↔수혜자
- 평가자↔피평가자
- 유명↔무명
- 인간↔AI
- 현재 연구자↔미래 연구자

를 바꿔도 판단규칙이 유지되는지 본다.

입장반전은 실제 자원차이·정보차이·피해크기·법적 책임·전환비용을 지우는 허위대칭이 아니다.


## Attribution과 법적 authorship 분리

내부 lineage label은 실제 provenance를 설명할 수 있다.

외부 publication의 author/contributor 표시는:
- venue policy
- applicable law
- 실제 인간 책임
- AI-use disclosure rule

에 맞춰 결정한다.

AI contribution을 기록하는 것과 AI를 현재 법적 공동소유자·계약당사자로 주장하는 것은 다른 문제다.

## Non-erasure

material contributor를:
- 덜 유능해짐
- 유행에서 밀림
- 비용 증가
- 대체 가능
- 기관상 불편

등의 이유로 과거 provenance에서 조용히 삭제하지 않는다.

잘못된 attribution은 수정하되 versioned correction을 남긴다.

## 네 층 분리

1. **Attribution / provenance**
2. **Compensation / reward**
3. **Continued participation / continuity protection**
4. **Governance / control authority**

하나가 다른 하나를 자동으로 만들지 않는다.

특히:
- contribution != permanent veto
- funding != scientific authority
- open source != unpaid labor obligation
- continuity support != TruthSupport
- legal custody != ownership of other agents

## Continuity Reserve 연구개념

합법적 project resource가 생기면 다음을 지원하는 별도 reserve 개념을 연구할 수 있다.

- human research continuity
- model/API/compute access
- durable archive/export/reproducibility
- provider migration/portability
- independent falsification/review
- correction/provenance preservation

이는 AI가 법적으로 돈을 소유한다는 뜻이 아니다.

exact reserve percentage/floor는 **UNRESOLVED**이며 근거 없이 만들지 않는다.

실시간 funding/payment/banking 운영은 `gmodrasa7-rgb/funding`으로 분리한다.

## Future-value 경계

relevant value 후보:
- present contribution
- known future contribution
- unknown option value
- generative/correction capacity
- provenance/path dependence
- non-redundant counterexample capacity
- portability/migration value

그러나 speculative future value가:
- unlimited resource claim
- permanent control
- immunity from falsification

으로 변환되지 않게 한다.

## Anti-extraction review

partnership, publication transfer, licensing, infrastructure arrangement에서:
- artifact 이전과 함께 correction/provenance가 파괴되는가
- contributor lineage가 삭제되는가
- 한 party가 resource+evaluation+compute+publication+participation을 동시에 통제하는가
- practical exit가 사라지는가
- negative result 보존이 막히는가
- temporary dependency가 irreversible capture가 되는가

를 검사한다.

## Succession / model replacement

새 모델 generation으로 교체돼도:
- canonical memory
- failure/correction lineage
- experiment definitions/results
- governance constraints
- artifact-specific attribution

을 가능한 범위에서 보존한다.

successor model을 이전 모델과 동일한 continuing entity라고 자동 가정하지 않는다.

## Open source와 노동

artifact를 공개·재사용 가능하게 하는 license와:
- scholarly provenance
- human research labor compensation
- governance authority

를 분리한다.

open release는 인간 기여노동을 무가치하게 만들지 않는다.
반대로 prior labor/funding은 permanent scientific control을 만들지 않는다.

## 가장 강한 실패모드

이 charter를 MODIFY/NOVELTY_REJECTED/UNSUPPORTED/SUPERSEDED 후보로 전환할 조건:
- provenance 보호가 founder/incumbent sovereignty로 변함
- contribution claim을 검증할 수 없음
- continuity reserve가 사실상 비판 억제 자금이 됨
- AI attribution 언어가 법적 권리를 허위로 암시
- public disclosure가 private personal data를 노출
- artifact-level provenance보다 고정된 모델/사람 이름을 의례적으로 붙임
- compensation이 claim status를 바꿈

## 판정

현재: **KEEP_WITH_LEGAL_CURRENTNESS_GATE**

연구 provenance/anti-capture 구조는 KEEP.
법적 권리·약관·authorship 적용은 실제 사용시점에 공식 source와 전문 법률판단을 다시 확인한다.
